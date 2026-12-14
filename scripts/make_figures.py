"""Sunum ve rapor grafiklerini üretir: python -m scripts.make_figures"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sunshift.grid import (EVENING_HOURS, MIDDAY_HOURS, fossil_gap_by_year, hourly_profile,
                           load_grid, window_intensity)

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures"
df = load_grid()
ALL = list(range(1, 13))


def save(name):
    plt.tight_layout()
    plt.savefig(OUT / name, dpi=150)
    plt.close()


plt.figure(figsize=(9, 4.5))
for year in (2018, 2020, 2023):
    p = hourly_profile(df, year, ALL)
    plt.plot(p.index, p.fossil_MWh / 1000, label=year)
plt.axvspan(17, 21, color="orange", alpha=0.2)
plt.title("Saatlik ortalama fosil üretim")
plt.xlabel("Saat"), plt.ylabel("GW"), plt.legend()
save("fosil_profil.png")

gap = fossil_gap_by_year(df)
plt.figure(figsize=(8, 4.5))
bars = plt.bar(gap.index.astype(str), gap.values, color="#c2410c")
plt.bar_label(bars, fmt="%.1f")
plt.title("Akşam (17–21) ile öğle (11–15) fosil üretim farkı")
plt.ylabel("GW")
save("aksam_farki.png")

eve, mid = [], []
for m in ALL:
    p = hourly_profile(df, 2023, [m])
    eve.append(window_intensity(p, EVENING_HOURS))
    mid.append(window_intensity(p, MIDDAY_HOURS))
plt.figure(figsize=(9, 4.5))
plt.plot(ALL, eve, marker="o", label="Akşam 17–21")
plt.plot(ALL, mid, marker="o", label="Öğle 11–15")
plt.title("2023 karbon yoğunluğu (ortalama faktörlerle)")
plt.xlabel("Ay"), plt.ylabel("gCO2e/kWh"), plt.xticks(ALL), plt.legend()
save("karbon_yogunlugu.png")

print(gap.round(2).to_string())
print("2023 akşam/öğle:", [(m, round(e), round(d)) for m, e, d in zip(ALL, eve, mid)])
