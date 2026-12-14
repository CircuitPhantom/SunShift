"""Türkiye şebeke verisini okur, saatlik fosil üretim ve karbon yoğunluğunu hesaplar."""
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "full_data.csv"

# gCO2e/kWh, yaşam döngüsü medyanları: IPCC AR5 WG3 Ek III.
# fuel_oil, naphtha ve waste_heat için tabloda değer yok: takım VARSAYIMI.
EMISSION_FACTORS = {
    "natural_gas": 490, "LNG": 490,
    "lignite": 820, "coal_imported": 820, "hard_coal": 820, "asphaltite_coal": 820,
    "fuel_oil": 650, "naphtha": 650,
    "biomass": 230, "geothermal": 38,
    "hydro_dam": 24, "hydro_river": 24,
    "wind": 11, "solar": 48, "waste_heat": 0,
}
FOSSIL = ["natural_gas", "LNG", "lignite", "coal_imported", "hard_coal",
          "asphaltite_coal", "fuel_oil", "naphtha"]

EVENING_HOURS = [17, 18, 19, 20]  # 17.00–21.00
MIDDAY_HOURS = [11, 12, 13, 14]   # 11.00–15.00 (şarj penceresi)


def load_grid(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["time"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M")
    df["year"] = df["time"].dt.year
    df["month"] = df["time"].dt.month
    df["hour"] = df["time"].dt.hour
    df["fossil_MWh"] = df[FOSSIL].sum(axis=1)
    # İthalat/ihracat ("international") emisyon hesabının dışındadır.
    df["gen_MWh"] = df[list(EMISSION_FACTORS)].sum(axis=1)
    df["co2_kg"] = sum(df[src] * ef for src, ef in EMISSION_FACTORS.items())
    return df


def hourly_profile(df: pd.DataFrame, year: int, months: list[int]) -> pd.DataFrame:
    """Seçilen yıl ve aylar için 24 saatlik ortalama profil."""
    sel = df[(df["year"] == year) & df["month"].isin(months)]
    cols = ["consumption_MWh", "fossil_MWh", "gen_MWh", "co2_kg", "solar", "wind",
            "hydro_dam", "natural_gas"]
    out = sel.groupby("hour")[cols].mean()
    out["intensity"] = out["co2_kg"] / out["gen_MWh"]  # gCO2e/kWh
    return out


def window_intensity(profile: pd.DataFrame, hours: list[int]) -> float:
    """Saat penceresinin üretim ağırlıklı karbon yoğunluğu (gCO2e/kWh)."""
    w = profile.loc[hours]
    return float(w["co2_kg"].sum() / w["gen_MWh"].sum())


def fossil_gap_by_year(df: pd.DataFrame) -> pd.Series:
    """Akşam ile öğle arasındaki ortalama fosil üretim farkı (GW)."""
    by = df.groupby(["year", "hour"])["fossil_MWh"].mean().unstack()
    return (by[EVENING_HOURS].mean(axis=1) - by[MIDDAY_HOURS].mean(axis=1)) / 1000
