"""Türkiye şebeke verisini okur, saatlik fosil üretim ve karbon yoğunluğunu hesaplar."""
from pathlib import Path

import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
DATA_PATH = RAW / "full_data.csv"          # Kaggle, 2018–2023, CC BY-SA 4.0
RECENT_PATH = RAW / "epias_2022_2026.csv"  # Zenodo 25017402, 16.11.2022–16.10.2026, CC BY 4.0

# gCO2e/kWh, yaşam döngüsü medyanları: IPCC AR5 WG3 Ek III.
# fuel_oil, naphtha ve waste_heat için tabloda değer yok: takım VARSAYIMI.
EMISSION_FACTORS = {
    "natural_gas": 490, "LNG": 490,
    "lignite": 820, "coal_imported": 820, "hard_coal": 820, "asphaltite_coal": 820,
    "fuel_oil": 650, "naphtha": 650,
    "biomass": 230, "geothermal": 38,
    "hydro_dam": 24, "hydro_river": 24,
    "wind": 11, "solar": 48, "waste_heat": 0,
    "solar_unlicensed": 41,  # tahmini lisanssız (çatı) güneş, IPCC çatı tipi PV
}
FOSSIL = ["natural_gas", "LNG", "lignite", "coal_imported", "hard_coal",
          "asphaltite_coal", "fuel_oil", "naphtha"]
# Lisanssız güneş tüketim serisine 2021'de girdi; öncesinde tüketim = lisanslı üretim.
UNLICENSED_FROM = 2021

EVENING_HOURS = [17, 18, 19, 20]  # 17.00–21.00
MIDDAY_HOURS = [11, 12, 13, 14]   # 11.00–15.00 (şarj penceresi)


def _read_raw() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["time"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M")
    if RECENT_PATH.exists():
        recent = pd.read_csv(RECENT_PATH, parse_dates=["time"])
        recent[["LNG", "naphtha"]] = 0.0  # bu kaynakta yok; 2023'te Kaggle'da da 0
        # Ortak dönemde tüketim ve dış ticaret birebir aynı; yeni kaynak tercih edilir.
        df = pd.concat([df[df["time"] < recent["time"].min()], recent], ignore_index=True)
    return df


def add_derived(df: pd.DataFrame) -> pd.DataFrame:
    """Kaynak sütunlarından yıl/saat, fosil üretim, toplam üretim ve CO2e sütunlarını üretir."""
    df["year"] = df["time"].dt.year
    df["month"] = df["time"].dt.month
    df["hour"] = df["time"].dt.hour
    df["fossil_MWh"] = df[FOSSIL].sum(axis=1)
    # İthalat/ihracat ("international") emisyon hesabının dışındadır.
    df["gen_MWh"] = df[list(EMISSION_FACTORS)].sum(axis=1)
    df["co2_kg"] = sum(df[src] * ef for src, ef in EMISSION_FACTORS.items())
    return df


def load_grid() -> pd.DataFrame:
    df = _read_raw()
    # Tüketim - lisanslı üretim (dış ticaret dahil) = veride görünmeyen lisanssız üretim.
    # Gece ~0, öğlen en yüksek: neredeyse tamamı çatı güneşi. TAHMİNİ bir değerdir.
    gap = (df["consumption_MWh"] - df["total_generation_MWh"]).clip(lower=0)
    df["solar_unlicensed"] = gap.where(df["time"].dt.year >= UNLICENSED_FROM, 0.0)
    df["is_forecast"] = False
    return add_derived(df)


def hourly_profile(df: pd.DataFrame, year: int, months: list[int]) -> pd.DataFrame:
    """Seçilen yıl ve aylar için 24 saatlik ortalama profil."""
    sel = df[(df["year"] == year) & df["month"].isin(months)]
    if sel.empty:
        raise ValueError(f"{year} yılı için seçilen aylarda veri yok.")
    cols = ["consumption_MWh", "fossil_MWh", "gen_MWh", "co2_kg", *EMISSION_FACTORS]
    out = sel.groupby("hour")[cols].mean()
    out["intensity"] = out["co2_kg"] / out["gen_MWh"]  # gCO2e/kWh
    return out


def window_mix(profile: pd.DataFrame, hours: list[int], fossil_only: bool = False) -> pd.Series:
    """Saat penceresinde her kaynağın üretimdeki payı (toplam 1).

    fossil_only=True: açığı yalnızca fosil santrallerin kapattığı varsayımı (marjinal
    yaklaşım). Paylar o pencerenin kendi fosil karışımından gelir.
    """
    sources = FOSSIL if fossil_only else list(EMISSION_FACTORS)
    total = profile.loc[hours, sources].sum().clip(lower=0)
    if total.sum() <= 0:
        raise ValueError("Seçilen saatlerde üretim yok.")
    return total / total.sum()


def mix_intensity(mix: pd.Series) -> float:
    """Karışımın karbon yoğunluğu (gCO2e/kWh)."""
    return float(sum(share * EMISSION_FACTORS[src] for src, share in mix.items()))


def window_intensity(profile: pd.DataFrame, hours: list[int], fossil_only: bool = False) -> float:
    """Saat penceresinin üretim ağırlıklı karbon yoğunluğu (gCO2e/kWh)."""
    return mix_intensity(window_mix(profile, hours, fossil_only))


def fossil_gap_by_year(df: pd.DataFrame) -> pd.Series:
    """Akşam ile öğle arasındaki ortalama fosil üretim farkı (GW)."""
    by = df.groupby(["year", "hour"])["fossil_MWh"].mean().unstack()
    return (by[EVENING_HOURS].mean(axis=1) - by[MIDDAY_HOURS].mean(axis=1)) / 1000
