"""Ham veriyi indirir: python scripts/download_data.py

1. Kaggle: Hourly energy data, Türkiye 2018-2023 (CC BY-SA 4.0) -> data/raw/full_data.csv
2. Kaggle: Electrical Power Demand In Turkey (lisans "Unknown", yalnızca doğrulama) -> data/external/
3. Zenodo 10.5281/zenodo.25017402 (CC BY 4.0), EPİAŞ saatlik veri 16.11.2022–16.10.2026
   -> data/raw/epias_2022_2026.csv  (paketten yalnızca data/data.xlsx okunur; betikleri çalıştırılmaz)
"""
import hashlib
import io
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
KAGGLE = {
    "ahmetzamanis/energy-consumption-and-pricing-trkiye-2018-2023": ROOT / "data" / "raw",
    # Lisansı "Unknown": yalnızca doğrulama için, depoya eklenmez.
    "dharanikra/electrical-power-demand-in-turkey": ROOT / "data" / "external",
}
ZENODO_URL = "https://zenodo.org/records/25017402/files/PHF_replication_package.zip?download=1"
ZENODO_MD5 = "393e8361fe06b185254617b2f8c50207"
ZENODO_OUT = ROOT / "data" / "raw" / "epias_2022_2026.csv"
# Zenodo sütun adı -> Kaggle (full_data.csv) sütun adı
ZENODO_COLUMNS = {
    "Date": "time", "Electricity Consumption (MWh)": "consumption_MWh",
    "Total": "total_generation_MWh", "Natural Gas": "natural_gas",
    "Dam-type (Hydroelectric)": "hydro_dam", "Lignite": "lignite",
    "Run-of-river (Hydroelectric)": "hydro_river", "Imported Coal": "coal_imported",
    "Wind": "wind", "Solar": "solar", "Fuel Oil": "fuel_oil", "Geothermal": "geothermal",
    "Asphaltite Coal": "asphaltite_coal", "Bituminous Coal": "hard_coal", "Biomass": "biomass",
    "International (Interconnections)": "international", "Waste Heat": "waste_heat",
}


def fetch(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=180) as r:
        return r.read()


def kaggle():
    for slug, target in KAGGLE.items():
        archive = zipfile.ZipFile(io.BytesIO(fetch(f"https://www.kaggle.com/api/v1/datasets/download/{slug}")))
        target.mkdir(parents=True, exist_ok=True)
        archive.extractall(target)
        print(slug, "->", target)


def zenodo():
    raw = fetch(ZENODO_URL)
    if hashlib.md5(raw).hexdigest() != ZENODO_MD5:
        raise SystemExit("Zenodo dosyasının MD5 değeri beklenenden farklı; indirme durduruldu.")
    archive = zipfile.ZipFile(io.BytesIO(raw))
    name = next(n for n in archive.namelist() if n.endswith("data/data.xlsx"))
    df = pd.read_excel(io.BytesIO(archive.read(name)), header=1)  # 1. satır grup başlığı
    df = df[list(ZENODO_COLUMNS)].rename(columns=ZENODO_COLUMNS)
    df["time"] = pd.to_datetime(df["time"]).dt.strftime("%Y-%m-%d %H:%M")
    ZENODO_OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ZENODO_OUT, index=False)
    print("zenodo.25017402 ->", ZENODO_OUT, len(df), "satır")


if __name__ == "__main__":
    kaggle()
    zenodo()
