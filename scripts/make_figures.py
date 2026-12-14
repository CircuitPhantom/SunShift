"""Sunum ve rapor grafiklerini üretir: python -m scripts.make_figures"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sunshift.battery import size_battery
from sunshift.grid import (EVENING_HOURS, MIDDAY_HOURS, fossil_gap_by_year, hourly_profile,
                           load_grid, window_intensity, window_mix)
from sunshift.impact import GROUP_ORDER, compare

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures"
INK, MUTED, RULE, PAPER = "#172033", "#5A6478", "#D9DEE6", "#FFFFFF"
DUSK, DUSK_LIGHT, SUN = "#3B3A8F", "#B9B8E3", "#F2A600"
GROUP_COLORS = dict(zip(GROUP_ORDER, ["#257DE0", "#F47230", "#6A4CE2", "#EE7FAC", "#008A17", SUN]))
# app.py ile aynı ÖRNEK / SENTETİK okul profili (gerçek ölçüm değildir).
SAMPLE = [8, 8, 8, 8, 8, 9, 14, 30, 62, 70, 72, 70, 60, 68, 70, 62, 48, 36, 30, 26, 22, 14, 9, 8]

plt.rcParams.update({
    "font.size": 11, "text.color": INK, "axes.labelcolor": MUTED, "axes.edgecolor": RULE,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.grid": True, "grid.color": RULE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
    "axes.titleweight": "bold", "axes.axisbelow": True, "axes.titlesize": 13, "legend.frameon": False,
})
df = load_grid()
ALL = list(range(1, 13))


def save(name):
    plt.tight_layout()
    plt.savefig(OUT / name, dpi=150, facecolor=PAPER)
    plt.close()


plt.figure(figsize=(9, 4.5))
for year, color in ((2018, "#A7ADB8"), (2021, "#7B83A6"), (2025, DUSK)):
    p = hourly_profile(df, year, ALL)
    plt.plot(p.index, p.fossil_MWh / 1000, label=year, color=color, lw=2)
plt.axvspan(17, 21, color=DUSK, alpha=0.12)
plt.text(17.2, plt.ylim()[1], "akşam 17–21", va="top", color=DUSK)
plt.title("Saatlik ortalama fosil üretim (GW)")
plt.xlabel("Saat"), plt.legend()
save("fosil_profil.png")

gap = fossil_gap_by_year(df[df.year <= 2025])  # 2026 yarım yıl
plt.figure(figsize=(8, 4.5))
bars = plt.bar(gap.index.astype(str), gap.values,
               color=[DUSK if y == gap.index.max() else DUSK_LIGHT for y in gap.index])
plt.bar_label(bars, labels=[f"{v:.1f}".replace(".", ",") for v in gap.values], color=INK)
plt.title("Akşam (17–21) ile öğle (11–15) fosil üretim farkı (GW)")
plt.grid(axis="x", visible=False)
save("aksam_farki.png")

eve, mid = [], []
for m in ALL:
    p = hourly_profile(df, 2025, [m])
    eve.append(window_intensity(p, EVENING_HOURS))
    mid.append(window_intensity(p, MIDDAY_HOURS))
plt.figure(figsize=(9, 4.5))
plt.plot(ALL, eve, marker="o", label="Akşam 17–21", color=DUSK, lw=2)
plt.plot(ALL, mid, marker="o", label="Öğle 11–15", color=SUN, lw=2)
plt.title("2025 karbon yoğunluğu, ortalama karışım, lisanssız güneş dahil (gCO₂e/kWh)")
plt.xlabel("Ay"), plt.xticks(ALL), plt.legend()
save("karbon_yogunlugu.png")

# Bataryasız ve bataryalı: örnek okul, 2023, açığı fosil santraller kapatır, çatı GES fazlasıyla şarj.
p = hourly_profile(df, 2023, ALL)
evening = sum(SAMPLE[h] for h in EVENING_HOURS)
b = size_battery(evening, max(SAMPLE[h] for h in EVENING_HOURS))
scen = compare(b, window_mix(p, EVENING_HOURS, fossil_only=True), None, days=250)
names = list(scen)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.4))
for ax in (ax1, ax2):
    ax.grid(axis="y", visible=False)
left = [0.0, 0.0]
for g in GROUP_ORDER:
    vals = [scen[n].co2_by_group[g] / 1000 for n in names]
    if max(vals) > 0:
        ax1.barh(names, vals, left=left, color=GROUP_COLORS[g], label=g, edgecolor=PAPER, lw=2)
        left = [a + v for a, v in zip(left, vals)]
for i, n in enumerate(names):
    ax1.text(left[i] + 0.3, i, f"{scen[n].co2_kg / 1000:.1f} ton".replace(".", ","),
             va="center", fontweight="bold")
ax1.invert_yaxis(), ax1.set_title("Yıllık CO₂e, kaynağa göre (ton)")
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3)
loss = {"Santralde ısı olarak kaybolan": ("heat_loss_kwh", "#F47230"),
        "Batarya kaybı": ("battery_loss_kwh", "#6A4CE2"),
        "Boşa giden güneş fazlası": ("wasted_solar_kwh", SUN)}
left = [0.0, 0.0]
for k, (attr, color) in loss.items():
    vals = [getattr(scen[n], attr) / 1000 for n in names]
    if max(vals) > 0:
        ax2.barh(names, vals, left=left, color=color, label=k, edgecolor=PAPER, lw=2)
        left = [a + v for a, v in zip(left, vals)]
for i, n in enumerate(names):
    ax2.text(left[i] + 1, i, f"{scen[n].lost_kwh / 1000:.1f} MWh".replace(".", ","),
             va="center", fontweight="bold")
ax2.invert_yaxis(), ax2.set_title("Yıllık kaybolan enerji (MWh)")
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1)
fig.text(0.01, 0.005, "Örnek (sentetik) okul profili, 2023 şebekesi, 250 gün. Santral verimleri "
         "varsayımdır.", color=MUTED, fontsize=9)
save("bataryasiz_karsilastirma.png")

print(gap.round(2).to_string())
print("2025 akşam/öğle:", [(m, round(e), round(d)) for m, e, d in zip(ALL, eve, mid)])
for n, s in scen.items():
    print(f"{n}: {s.co2_kg / 1000:.1f} t CO2e, fosil {s.fossil_kwh / 1000:.1f} MWh, "
          f"yakıt {s.fuel_kwh / 1000:.1f} MWh, kayıp {s.lost_kwh / 1000:.1f} MWh")
