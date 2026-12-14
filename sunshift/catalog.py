"""Batarya modeli önerisi: hesaplanan kapasite ve güce uyan ticari ürün kombinasyonları.

Katalogda yalnızca teknik verisi üreticinin sayfasından doğrulanabilen ürünler var
(14.12.2026). Örnek ürünlerdir, tavsiye veya reklam değildir; fiyat, stok ve uygunluk
için tedarikçiden teklif alınmalıdır.
"""
import math
from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class Product:
    name: str
    kwh: float          # birim başına anma kapasitesi
    kw: float           # birim başına şarj/deşarj gücü
    scale: str          # kullanım ölçeği
    source: str
    max_units: int      # pratik üst sınır (takım varsayımı, üretici sınırı değil)


CATALOG = [
    Product("Huawei LUNA2000-21-S1 (3 modül × 7 kWh, bir dizi)", 21.0, 10.5,
            "Küçük bina, ev, küçük işletme",
            "https://solar.huawei.com/tr/products/LUNA2000-7-14-21-S1/", 4),
    Product("Huawei LUNA2000-215-2S10 (dış ortam kabini)", 215.0, 108.0,
            "Okul, kampüs, ticari bina",
            "https://solar.huawei.com/za/products/LUNA2000-215-Series/specs/", 20),
    Product("Huawei LUNA2000-241-2S1 (dış ortam kabini)", 241.0, 108.0,
            "Okul, kampüs, ticari bina, mahalle",
            "https://solar.huawei.com/ae-en/products/LUNA2000-215-Series/specs/", 20),
]


def recommend(need_kwh: float, need_kw: float, catalog=CATALOG) -> pd.DataFrame:
    """Her ürün için gereken adet ve fazla kapasite. İlk satır önerilendir.

    Adet hem kapasiteyi hem gücü karşılamalıdır. Sıralama: en az fazla kapasite,
    eşitlikte en az adet.
    """
    rows = []
    for p in catalog:
        n = max(1, math.ceil(need_kwh / p.kwh - 1e-9), math.ceil(need_kw / p.kw - 1e-9))
        if n > p.max_units:
            continue
        rows.append({"Model": p.name, "Adet": n, "Toplam kWh": n * p.kwh, "Toplam kW": n * p.kw,
                     "Fazla kapasite (%)": 100 * (n * p.kwh / need_kwh - 1) if need_kwh else 0.0,
                     "Ölçek": p.scale, "Kaynak": p.source})
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    return out.sort_values(["Fazla kapasite (%)", "Adet"]).reset_index(drop=True)
