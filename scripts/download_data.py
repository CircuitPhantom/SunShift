"""Ham veriyi Kaggle'dan indirir: python scripts/download_data.py"""
import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETS = {
    "ahmetzamanis/energy-consumption-and-pricing-trkiye-2018-2023": ROOT / "data" / "raw",
    # Lisansı "Unknown": yalnızca doğrulama için, depoya eklenmez.
    "dharanikra/electrical-power-demand-in-turkey": ROOT / "data" / "external",
}

for slug, target in SETS.items():
    url = f"https://www.kaggle.com/api/v1/datasets/download/{slug}"
    with urllib.request.urlopen(url, timeout=120) as r:
        archive = zipfile.ZipFile(io.BytesIO(r.read()))
    target.mkdir(parents=True, exist_ok=True)
    archive.extractall(target)
    print(slug, "->", target)
