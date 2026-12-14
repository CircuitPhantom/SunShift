"""Gerçek ölçümlü deneme profillerini üretir: python -m scripts.make_test_profiles

Kaynak: Building Data Genome Project 2 (BDG2), CC BY-SA 4.0
https://github.com/buds-lab/building-data-genome-project-2
2017 yılının saatlik elektrik sayacı verisi (kWh), ABD binaları, yerel saat.

- okul_gercek_bdg2.csv            : Rat_education_Elisa (K-12 okul, 3.995 m², Washington DC)
- teknoloji_ofisi_gercek_bdg2.csv : Panther_office_Lois (ofis, 1.186 m², Orlando; gece-gündüz
                                     sabit yük, sunucu odası olan bir teknoloji ofisine benzer)
- mahalle_gercek_bdg2.csv         : Eagle sitesindeki 8 konut binasının ("Housing") toplamı
"""
from pathlib import Path

import pandas as pd

BASE = "https://media.githubusercontent.com/media/buds-lab/building-data-genome-project-2/master/data"
OUT = Path(__file__).resolve().parents[1] / "data" / "ornek"
YEAR = 2017


def main():
    meta = pd.read_csv(f"{BASE}/metadata/metadata.csv").set_index("building_id")
    housing = meta[(meta.site_id == "Eagle") & (meta.sub_primaryspaceusage == "Housing")].index
    cols = ["timestamp", "Rat_education_Elisa", "Panther_office_Lois", *housing]
    elec = pd.read_csv(f"{BASE}/meters/cleaned/electricity_cleaned.csv",  # ~175 MB
                       usecols=lambda c: c in cols, parse_dates=["timestamp"]).set_index("timestamp")
    elec = elec[elec.index.year == YEAR]
    homes = [c for c in housing if c in elec]
    profiles = {
        "okul_gercek_bdg2.csv": elec["Rat_education_Elisa"],
        "teknoloji_ofisi_gercek_bdg2.csv": elec["Panther_office_Lois"],
        # Eksik saati olan saat atlanır (toplam eksik kalmasın diye).
        "mahalle_gercek_bdg2.csv": elec[homes].sum(axis=1, min_count=len(homes)),
    }
    for name, s in profiles.items():
        s = s.dropna().round(2)
        pd.DataFrame({"timestamp": s.index.strftime("%Y-%m-%d %H:%M"), "kwh": s.values}).to_csv(
            OUT / name, index=False)
        print(name, len(s), "saat")


if __name__ == "__main__":
    main()
