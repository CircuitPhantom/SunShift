"""İki veri setini ortak dönemde karşılaştırır: python -m scripts.cross_check"""
from pathlib import Path

import pandas as pd

from sunshift.grid import load_grid

files = list((Path(__file__).resolve().parents[1] / "data" / "external").glob("*.csv"))
if not files:
    raise SystemExit("Önce: python scripts/download_data.py")
b = pd.read_csv(files[0])
b["time"] = pd.to_datetime(b["Date_Time"], format="%d.%m.%Y %H:%M")
m = load_grid().merge(b, on="time")
print("Ortak saat:", len(m))
for a_col, b_col in [("consumption_MWh", "Consumption (MWh)"), ("solar", "Solar"),
                     ("natural_gas", "Natural Gas"), ("wind", "Wind")]:
    print(f"{a_col}: en büyük fark = {(m[a_col] - m[b_col]).abs().max():.2f} MWh")
