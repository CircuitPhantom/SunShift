"""Batarya kurulmazsa ne olur? Akşam açığını kapatan üretim, CO2e ve enerji kaybı.

İki senaryo aynı günlük enerjiyi karşılaştırır (bataryanın etkilediği kısım):
- "Bataryasız": akşam 17.00–21.00 enerjisi şebekeden gelir. Güneş fazlası varsa boşa gider.
- "Bataryalı": akşam enerjisi bataryadan gelir; batarya öğle şebekesinden veya güneş
  fazlasından şarj olur ve gidiş-dönüş kaybı oluşur.
"""
from dataclasses import dataclass

import pandas as pd

from .battery import ROOFTOP_PV_EF, Battery
from .grid import EMISSION_FACTORS, FOSSIL

# Fosil santral net elektrik verimi (elektrik / yakıt enerjisi).
# Tipik filo değerleri, takım VARSAYIMI; Türkiye santrallerinin ölçülmüş değeri değildir.
PLANT_EFFICIENCY = {
    "natural_gas": 0.52, "LNG": 0.52,
    "coal_imported": 0.39, "hard_coal": 0.36,
    "lignite": 0.33, "asphaltite_coal": 0.33,
    "fuel_oil": 0.36, "naphtha": 0.36,
}

# Grafikteki kaynak grupları; sıra grafikteki yığın sırasıdır.
GROUP_ORDER = ["Doğal gaz", "İthal kömür", "Linyit", "Diğer fosil", "Fosil dışı şebeke", "Çatı GES"]
_GROUP = {"natural_gas": "Doğal gaz", "LNG": "Doğal gaz", "coal_imported": "İthal kömür",
          "lignite": "Linyit", "hard_coal": "Diğer fosil", "asphaltite_coal": "Diğer fosil",
          "fuel_oil": "Diğer fosil", "naphtha": "Diğer fosil"}


def source_group(source: str) -> str:
    return _GROUP.get(source, "Fosil dışı şebeke")


@dataclass
class Scenario:
    """Yıllık değerler. Enerji kWh, CO2e kg."""
    co2_by_group: pd.Series   # kaynak grubuna göre
    fossil_kwh: float         # fosil santrallerde üretilen elektrik
    fuel_kwh: float           # bunun için yakılan yakıtın enerjisi
    wasted_solar_kwh: float   # kullanılmadan kaybolan güneş fazlası
    battery_loss_kwh: float   # batarya gidiş-dönüş kaybı

    @property
    def co2_kg(self) -> float:
        return float(self.co2_by_group.sum())

    @property
    def heat_loss_kwh(self) -> float:
        """Santralde elektriğe dönüşmeyip ısı olarak kaybolan yakıt enerjisi."""
        return self.fuel_kwh - self.fossil_kwh

    @property
    def lost_kwh(self) -> float:
        return self.heat_loss_kwh + self.wasted_solar_kwh + self.battery_loss_kwh


def _grid_supply(kwh: float, mix: pd.Series) -> tuple[pd.Series, float, float]:
    """`kwh` şebekeden `mix` karışımıyla gelirse: grup bazında CO2e, fosil elektrik, yakıt."""
    co2 = pd.Series(0.0, index=GROUP_ORDER)
    fossil = fuel = 0.0
    for src, share in mix.items():
        e = kwh * share
        co2[source_group(src)] += e * EMISSION_FACTORS[src] / 1000
        if src in FOSSIL:
            fossil += e
            fuel += e / PLANT_EFFICIENCY[src]
    return co2, fossil, fuel


def compare(b: Battery, evening_mix: pd.Series, charge_mix: pd.Series | None,
            days: int) -> dict[str, Scenario]:
    """Bataryasız ve bataryalı senaryolar. charge_mix=None: güneş fazlasıyla şarj."""
    co2, fossil, fuel = _grid_supply(b.delivered_kwh * days, evening_mix)
    from_solar = charge_mix is None
    without = Scenario(co2, fossil, fuel,
                       wasted_solar_kwh=b.charge_kwh * days if from_solar else 0.0,
                       battery_loss_kwh=0.0)

    charge = b.charge_kwh * days
    if from_solar:
        co2 = pd.Series(0.0, index=GROUP_ORDER)
        co2["Çatı GES"] = charge * ROOFTOP_PV_EF / 1000
        fossil = fuel = 0.0
    else:
        co2, fossil, fuel = _grid_supply(charge, charge_mix)
    with_battery = Scenario(co2, fossil, fuel, wasted_solar_kwh=0.0,
                            battery_loss_kwh=charge - b.delivered_kwh * days)
    return {"Bataryasız": without, "SunShift bataryasıyla": with_battery}
