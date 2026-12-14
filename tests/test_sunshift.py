import pandas as pd
import pytest

from sunshift.battery import average_use, daily_co2_saving_kg, daily_evening_load, payback_years, size_battery
from sunshift.grid import fossil_gap_by_year, load_grid


def test_grid_is_complete():
    df = load_grid()
    assert len(df) == 52584
    assert not df.time.duplicated().any()
    gap = fossil_gap_by_year(df)
    assert gap[2023] > gap[2018] > 0


def test_size_battery():
    b = size_battery(100, 30, coverage=1.0, dod=0.9, round_trip=0.81)
    assert b.nominal_kwh == pytest.approx(100 / (0.9 * 0.9))
    assert b.charge_kwh == pytest.approx(100 / 0.81)
    assert b.power_kw == 30


def test_grid_charging_can_increase_emissions():
    b = size_battery(100, 30)
    assert daily_co2_saving_kg(b, evening_intensity=400, charge_intensity=420) < 0
    assert daily_co2_saving_kg(b, evening_intensity=400, charge_intensity=41) > 0


def test_payback_none_when_no_saving():
    b = size_battery(100, 30)
    assert payback_years(b, 3.0, 3.0, 15000, 250) is None


def test_evening_load_skips_incomplete_days():
    ts = pd.date_range("2026-01-01", periods=24, freq="h").append(
        pd.DatetimeIndex(["2026-01-02 17:00"]))
    daily = daily_evening_load(pd.DataFrame({"timestamp": ts, "kwh": 10.0}))
    assert len(daily) == 1
    assert daily.energy_kwh.iloc[0] == 40


def test_invalid_input():
    with pytest.raises(ValueError):
        size_battery(-1, 0)


def test_oversized_battery_pays_back_later():
    days = pd.Series([50.0, 100.0, 200.0])
    small = average_use(size_battery(100, 30), days)
    big = average_use(size_battery(200, 60), days)
    assert small.delivered_kwh == pytest.approx((50 + 100 + 100) / 3)
    assert payback_years(big, 5, 0, 15000, 250) > payback_years(small, 5, 0, 15000, 250)
