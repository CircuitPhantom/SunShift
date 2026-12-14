"""Batarya boyutlandırma ve etki hesabı. Basit, açıklanabilir kurallar."""
import math
from dataclasses import dataclass, replace

import pandas as pd

from .grid import EVENING_HOURS

ROOFTOP_PV_EF = 41  # gCO2e/kWh, IPCC AR5 WG3 Ek III, çatı tipi PV


@dataclass
class Battery:
    nominal_kwh: float       # satın alınacak kapasite
    power_kw: float          # gereken güç
    delivered_kwh: float     # akşam binaya verilen günlük enerji
    charge_kwh: float        # günlük şarj için çekilen enerji


def read_load(raw: pd.DataFrame) -> pd.DataFrame:
    """Yüklenen tüketimi doğrular ve saatlik `timestamp`, `kwh` tablosuna çevirir.

    Tekrarlanan zaman damgalarından ilki tutulur; 15 dakikalık gibi sık ölçümler
    saatlik toplama dönüştürülür.
    """
    missing = {"timestamp", "kwh"} - set(raw.columns)
    if missing:
        raise ValueError(f"Eksik sütun: {', '.join(sorted(missing))}. Beklenen: timestamp, kwh")
    load = pd.DataFrame({
        "timestamp": pd.to_datetime(raw["timestamp"], format="ISO8601"),
        "kwh": pd.to_numeric(raw["kwh"], errors="coerce"),
    })
    if load["kwh"].isna().any():
        raise ValueError("kwh sütununda boş veya sayı olmayan değer var.")
    if (load["kwh"] < 0).any():
        raise ValueError("kwh sütununda negatif değer var.")
    load = load.drop_duplicates("timestamp").set_index("timestamp").sort_index()
    hourly = load["kwh"].resample("h").sum(min_count=1).dropna()
    return hourly.rename("kwh").reset_index()


def daily_evening_load(load: pd.DataFrame, hours=EVENING_HOURS) -> pd.DataFrame:
    """`timestamp`, `kwh` sütunlu saatlik profilden günlük akşam enerjisi ve tepe güç."""
    sel = load[load["timestamp"].dt.hour.isin(hours)]
    if sel.empty:
        raise ValueError("Profilde 17.00–21.00 arasına ait hiç kayıt yok.")
    g = sel.groupby(sel["timestamp"].dt.date)["kwh"]
    daily = pd.DataFrame({"energy_kwh": g.sum(), "peak_kw": g.max(), "n": g.count()})
    return daily[daily["n"] == len(hours)]  # eksik günleri atla


def size_battery(evening_kwh: float, peak_kw: float, coverage: float = 1.0,
                 dod: float = 0.9, round_trip: float = 0.9) -> Battery:
    if evening_kwh < 0 or peak_kw < 0:
        raise ValueError("Tüketim negatif olamaz.")
    if not (0 <= coverage <= 1 and 0 < dod <= 1 and 0 < round_trip <= 1):
        raise ValueError("Oranlar 0–1 aralığında olmalı.")
    delivered = evening_kwh * coverage
    one_way = math.sqrt(round_trip)  # kayıp şarj ve deşarja eşit bölünür
    return Battery(
        nominal_kwh=delivered / (one_way * dod),
        power_kw=peak_kw * coverage,
        delivered_kwh=delivered,
        charge_kwh=delivered / round_trip,
    )


def average_use(b: Battery, daily_evening_kwh: pd.Series, coverage: float = 1.0) -> Battery:
    """Kapasite aynı kalır; günlük enerji, günlerin gerçek tüketimine göre ortalanır.

    Az tüketilen günde batarya tam boşalmaz, bu yüzden büyük batarya daha geç geri öder.
    """
    used = float((daily_evening_kwh * coverage).clip(upper=b.delivered_kwh).mean())
    share = used / b.delivered_kwh if b.delivered_kwh else 0.0
    return replace(b, delivered_kwh=used, charge_kwh=b.charge_kwh * share)


def daily_co2_saving_kg(b: Battery, evening_intensity: float, charge_intensity: float) -> float:
    """Pozitif = tasarruf, negatif = batarya salımı artırıyor."""
    return (b.delivered_kwh * evening_intensity - b.charge_kwh * charge_intensity) / 1000


def payback_years(b: Battery, peak_price: float, charge_price: float,
                  cost_per_kwh: float, days_per_year: int) -> float | None:
    annual = (b.delivered_kwh * peak_price - b.charge_kwh * charge_price) * days_per_year
    if annual <= 0:
        return None
    return b.nominal_kwh * cost_per_kwh / annual


def annual_saving_tl(b: Battery, peak_price: float, charge_price: float, days: int) -> float:
    """İlk yıl: akşam puant yerine bataryadan alınan enerji − şarj için ödenen."""
    return (b.delivered_kwh * peak_price - b.charge_kwh * charge_price) * days


def cash_flow(b: Battery, peak_price: float, charge_price: float, cost_per_kwh: float,
              days: int, life_years: int = 15, fade: float = 0.02) -> pd.DataFrame:
    """Yıl yıl nakit akışı. 0. yıl yatırım; her yıl kapasite `fade` oranında azalır.

    Sütunlar: year, cash (o yılın net akışı, TL), cumulative (birikimli, TL).
    """
    first = annual_saving_tl(b, peak_price, charge_price, days)
    years = list(range(life_years + 1))
    cash = [-b.nominal_kwh * cost_per_kwh] + [first * (1 - fade) ** (y - 1) for y in years[1:]]
    out = pd.DataFrame({"year": years, "cash": cash})
    out["cumulative"] = out["cash"].cumsum()
    return out
