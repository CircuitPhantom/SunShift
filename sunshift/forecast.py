"""Şebeke tahmin modeli: gerçek verinin bittiği yerden ileriki yıllara saatlik tahmin.

Yöntem (makine öğrenmesi, scikit-learn Ridge regresyon):
- Tüketim, lisanslı güneş, lisanssız güneş ve rüzgâr: saat × mevsim × trend özellikleri.
  Trend, kurulu gücün ve talebin büyümesini taşır.
- Hidro, jeotermal, biyokütle, atık ısı, dış ticaret: yalnız saat × mevsim (trend yok;
  yağış yılı tahmin edilemez, son yılların ortalama davranışı kullanılır).
- Fosil üretim = tüketim − fosil dışı üretim − dış ticaret. Yani fosil, kalan açığı kapatır.
  Yakıt türlerine son 12 ayın (ay, saat) payları ile bölünür.
Eğitim 2021'den başlar: lisanssız güneş tüketim serisine o yıl girdi.
"""
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge

from .grid import EMISSION_FACTORS, FOSSIL, add_derived

TRAIN_FROM = pd.Timestamp("2021-01-01")
TREND_TARGETS = ["consumption_MWh", "solar", "solar_unlicensed", "wind"]
SEASONAL_TARGETS = ["hydro_dam", "hydro_river", "geothermal", "biomass", "waste_heat",
                    "international"]
NON_FOSSIL = [s for s in EMISSION_FACTORS if s not in FOSSIL]
_YEAR = pd.Timedelta(days=365.25)


def features(times: pd.Series, trend: bool) -> np.ndarray:
    t = pd.DatetimeIndex(times)
    hour = np.eye(24)[t.hour]                                    # saat (24 sütun)
    doy = 2 * np.pi * t.day_of_year.to_numpy() / 365.25
    season = np.column_stack([np.sin(doy), np.cos(doy), np.sin(2 * doy), np.cos(2 * doy)])
    weekend = (t.day_of_week >= 5).astype(float)[:, None]
    cols = [hour, season, weekend, hour * weekend]
    cols += [hour * season[:, [i]] for i in range(4)]            # gün içi şekil mevsime göre değişir
    if trend:
        years = ((t - TRAIN_FROM) / _YEAR).to_numpy()[:, None]
        cols += [years, hour * years, hour * years * season[:, [0]], hour * years * season[:, [1]]]
    return np.hstack(cols)


@dataclass
class GridModel:
    models: dict[str, Ridge]
    fuel_shares: pd.DataFrame   # index (ay, saat), sütunlar FOSSIL, satır toplamı 1
    trained_until: pd.Timestamp


def train(df: pd.DataFrame, until: pd.Timestamp | None = None) -> GridModel:
    d = df[(df["time"] >= TRAIN_FROM) & ~df["is_forecast"]]
    if until is not None:
        d = d[d["time"] < until]
    models = {}
    for trend, targets in ((True, TREND_TARGETS), (False, SEASONAL_TARGETS)):
        X = features(d["time"], trend)
        for col in targets:
            models[col] = Ridge(alpha=1.0).fit(X, d[col].to_numpy())
    last = d[d["time"] > d["time"].max() - pd.Timedelta(days=365)]
    fuel = last.groupby(["month", "hour"])[FOSSIL].sum()
    shares = fuel.div(fuel.sum(axis=1).replace(0, np.nan), axis=0).fillna(0)
    return GridModel(models, shares, d["time"].max())


HYDRO = ["hydro_dam", "hydro_river"]


def predict(m: GridModel, times: pd.Series, hydro_factor: float = 1.0) -> pd.DataFrame:
    """hydro_factor: yağış senaryosu (ör. 0,75 kurak, 1 normal, 1,4 yağışlı yıl)."""
    times = pd.Series(pd.DatetimeIndex(times), name="time")
    out = pd.DataFrame({"time": times})
    for trend, targets in ((True, TREND_TARGETS), (False, SEASONAL_TARGETS)):
        X = features(times, trend)
        for col in targets:
            out[col] = m.models[col].predict(X)
    nonneg = [c for c in TREND_TARGETS + SEASONAL_TARGETS if c != "international"]
    out[nonneg] = out[nonneg].clip(lower=0)
    out[HYDRO] = out[HYDRO] * hydro_factor
    out["solar"] = out["solar"].where(out["time"].dt.hour.between(5, 20), 0.0)
    out["solar_unlicensed"] = out["solar_unlicensed"].where(out["time"].dt.hour.between(5, 20), 0.0)

    other = [s for s in NON_FOSSIL if s not in out]   # tahmin edilmeyen küçük kaynaklar
    out[other] = 0.0
    fossil = (out["consumption_MWh"] - out[NON_FOSSIL].sum(axis=1) - out["international"]).clip(lower=0)
    key = pd.MultiIndex.from_arrays([out["time"].dt.month, out["time"].dt.hour])
    shares = m.fuel_shares.reindex(key).fillna(0).to_numpy()
    out[FOSSIL] = shares * fossil.to_numpy()[:, None]
    out["total_generation_MWh"] = out["consumption_MWh"] - out["solar_unlicensed"]
    out["is_forecast"] = True
    return add_derived(out)


def extend(df: pd.DataFrame, m: GridModel, until_year: int, hydro_factor: float = 1.0) -> pd.DataFrame:
    """Gerçek veriyi `until_year` sonuna kadar tahminle tamamlar (`is_forecast` = True)."""
    start = df["time"].max() + pd.Timedelta(hours=1)
    end = pd.Timestamp(f"{until_year}-12-31 23:00")
    if start > end:
        return df
    future = predict(m, pd.date_range(start, end, freq="h"), hydro_factor)
    return pd.concat([df, future[df.columns.intersection(future.columns)]], ignore_index=True)


def backtest(df: pd.DataFrame, split: str = "2025-01-01") -> tuple[pd.DataFrame, pd.DataFrame]:
    """`split` öncesiyle eğitir, sonrasını tahmin eder; mevsimsel naif tahminle karşılaştırır.

    Naif tahmin: aynı saatin 52 hafta (364 gün) önceki değeri.
    Döner: (saatlik hata tablosu, yıl bazında pencere karşılaştırması).
    """
    split = pd.Timestamp(split)
    real = df[~df["is_forecast"]].set_index("time")
    test = real[real.index >= split]
    pred = predict(train(df, until=split), test.index.to_series()).set_index("time")
    naive = real.reindex(test.index - pd.Timedelta(days=364))
    naive.index = test.index

    rows = {}
    for col, name in [("consumption_MWh", "Tüketim"), ("fossil_MWh", "Fosil üretim"),
                      ("solar_unlicensed", "Lisanssız güneş"), ("wind", "Rüzgâr")]:
        scale = test[col].mean()
        rows[name] = {
            "Model hatası (%)": 100 * (pred[col] - test[col]).abs().mean() / scale,
            "Naif hata (%)": 100 * (naive[col] - test[col]).abs().mean() / scale,
        }
    hourly = pd.DataFrame(rows).T

    from .grid import EVENING_HOURS, MIDDAY_HOURS, window_intensity

    def summary(frame: pd.DataFrame) -> dict:
        p = frame.groupby(frame.index.hour)[["fossil_MWh", "co2_kg", "gen_MWh",
                                             *EMISSION_FACTORS]].mean()
        return {"Akşam−öğle fosil farkı (GW)":
                (p.loc[EVENING_HOURS, "fossil_MWh"].mean() - p.loc[MIDDAY_HOURS, "fossil_MWh"].mean()) / 1000,
                "Akşam yoğunluğu (gCO₂e/kWh)": window_intensity(p, EVENING_HOURS),
                "Öğle yoğunluğu (gCO₂e/kWh)": window_intensity(p, MIDDAY_HOURS)}

    windows = []
    for year in sorted(test.index.year.unique()):
        sel = test.index.year == year
        windows.append(pd.DataFrame({"Gerçek": summary(test[sel]), "Model": summary(pred[sel]),
                                     "Naif": summary(naive[sel])}).assign(Yıl=year))
    return hourly, pd.concat(windows)
