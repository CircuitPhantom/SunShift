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
    kind: str = "kabin"  # çizim türü: "kabin" (dış ortam) veya "modul" (istiflenen)


CATALOG = [
    Product("Huawei LUNA2000-21-S1 (3 modül × 7 kWh, bir dizi)", 21.0, 10.5,
            "Küçük bina, ev, küçük işletme",
            "https://solar.huawei.com/tr/products/LUNA2000-7-14-21-S1/", 4, "modul"),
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
                     "Ölçek": p.scale, "Kaynak": p.source, "Tür": p.kind})
    out = pd.DataFrame(rows)
    if out.empty:
        return out
    return out.sort_values(["Fazla kapasite (%)", "Adet"]).reset_index(drop=True)


def _cabinet(x: float) -> str:
    """Dış ortam batarya kabini (temsilî çizim, ürün fotoğrafı değil). Genişlik 56, yükseklik 100."""
    vents = "".join(f'<rect x="{x+12}" y="{y}" width="32" height="2.4" rx="1.2" fill="#3B4A66"/>'
                    for y in (20, 26, 32))
    return (f'<rect x="{x}" y="6" width="56" height="94" rx="5" fill="#22304A"/>'
            f'<rect x="{x+4}" y="10" width="48" height="86" rx="3" fill="#2C3B58"/>'
            f'<line x1="{x+28}" y1="44" x2="{x+28}" y2="94" stroke="#1B2640" stroke-width="1.5"/>'
            + vents +
            f'<rect x="{x+10}" y="50" width="12" height="36" rx="2" fill="#1B2640"/>'
            f'<rect x="{x+10}" y="62" width="12" height="24" rx="2" fill="#F2A600"/>'
            f'<circle cx="{x+44}" cy="54" r="2.6" fill="#7BD88F"/>'
            f'<rect x="{x-2}" y="98" width="60" height="4" rx="2" fill="#B9C0CC"/>')


def _module_stack(x: float) -> str:
    """İstiflenen ev/küçük işletme bataryası: güç modülü + 3 batarya modülü (temsilî)."""
    parts = [f'<rect x="{x+4}" y="22" width="48" height="16" rx="4" fill="#E3E7EE" stroke="#22304A" stroke-width="2"/>'
             f'<circle cx="{x+44}" cy="30" r="2.4" fill="#7BD88F"/>']
    for i in range(3):
        y = 40 + i * 19
        parts.append(f'<rect x="{x+4}" y="{y}" width="48" height="17" rx="4" fill="#F6F7FA" '
                     f'stroke="#22304A" stroke-width="2"/><rect x="{x+10}" y="{y+7}" width="20" '
                     f'height="3" rx="1.5" fill="#F2A600"/>')
    parts.append(f'<rect x="{x}" y="98" width="56" height="4" rx="2" fill="#B9C0CC"/>')
    return "".join(parts)


def illustration(kind: str, units: int, max_drawn: int = 12) -> str:
    """Önerilen adet kadar birimi yan yana çizen SVG. Fazlası "+n" ile gösterilir."""
    drawn = min(units, max_drawn)
    step = 66
    width = drawn * step + (60 if units > drawn else 0)
    draw = _cabinet if kind == "kabin" else _module_stack
    body = "".join(draw(6 + i * step) for i in range(drawn))
    if units > drawn:
        body += (f'<text x="{drawn * step + 12}" y="62" font-size="20" font-weight="700" '
                 f'fill="#172033">+{units - drawn}</text>')
    return (f'<svg viewBox="0 0 {width} 106" width="{min(width, 720)}" role="img" '
            f'aria-label="{units} adet batarya birimi (temsilî çizim)" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')
