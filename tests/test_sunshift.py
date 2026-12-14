import pandas as pd
import pytest

from sunshift.battery import (ROOFTOP_PV_EF, average_use, daily_co2_saving_kg, daily_evening_load,
                              annual_saving_tl, cash_flow, payback_years, read_load, size_battery)
from sunshift.grid import (EVENING_HOURS, FOSSIL, MIDDAY_HOURS, fossil_gap_by_year, hourly_profile,
                           load_grid, mix_intensity, window_intensity, window_mix)
from sunshift.forecast import backtest, extend, train
from sunshift.impact import compare


def test_grid_is_complete():
    df = load_grid()
    assert df.time.min() == pd.Timestamp("2018-01-01 00:00")
    assert df.time.max() == pd.Timestamp("2026-10-16 14:00")
    assert (df.time.diff().dropna() == pd.Timedelta(hours=1)).all()  # boşluk ve tekrar yok
    assert df[df.year < 2021].solar_unlicensed.eq(0).all()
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


def test_read_load_hourly_and_duplicates():
    raw = pd.DataFrame({"timestamp": ["2026-01-01 17:00", "2026-01-01 17:15", "2026-01-01 17:15",
                                      "2026-01-01 18:00"], "kwh": [1, 2, 99, 4]})
    load = read_load(raw)
    assert load.kwh.tolist() == [3, 4]
    with pytest.raises(ValueError):
        read_load(pd.DataFrame({"time": [], "kwh": []}))
    with pytest.raises(ValueError):
        read_load(pd.DataFrame({"timestamp": ["2026-01-01 17:00"], "kwh": ["abc"]}))


def test_fossil_only_mix_sums_to_one_and_is_dirtier():
    p = hourly_profile(load_grid(), 2023, list(range(1, 13)))
    mix = window_mix(p, EVENING_HOURS, fossil_only=True)
    assert mix.sum() == pytest.approx(1)
    assert set(mix.index) == set(FOSSIL)
    assert window_intensity(p, EVENING_HOURS, True) > window_intensity(p, EVENING_HOURS)


def test_compare_matches_daily_saving():
    p = hourly_profile(load_grid(), 2023, list(range(1, 13)))
    eve, mid = window_mix(p, EVENING_HOURS), window_mix(p, MIDDAY_HOURS)
    b = size_battery(100, 30)
    for charge_mix, charge_int in [(mid, mix_intensity(mid)), (None, ROOFTOP_PV_EF)]:
        s = compare(b, eve, charge_mix, days=250)
        saving = daily_co2_saving_kg(b, mix_intensity(eve), charge_int) * 250
        assert s["Bataryasız"].co2_kg - s["SunShift bataryasıyla"].co2_kg == pytest.approx(saving)
    solar = compare(b, eve, None, days=250)
    assert solar["Bataryasız"].wasted_solar_kwh == pytest.approx(b.charge_kwh * 250)
    assert solar["SunShift bataryasıyla"].fossil_kwh == 0
    assert solar["Bataryasız"].heat_loss_kwh > 0


def test_forecast_extends_and_balances():
    df = load_grid()
    e = extend(df, train(df), 2027)
    fut = e[e.is_forecast]
    assert fut.time.min() == df.time.max() + pd.Timedelta(hours=1)
    assert fut.time.max() == pd.Timestamp("2027-12-31 23:00")
    assert (fut[FOSSIL] >= 0).all().all()
    # Arz = talep: lisanslı üretim + dış ticaret + lisanssız güneş ≈ tüketim (fosil kırpılmadıysa)
    supply = fut.gen_MWh + fut.international
    assert (supply - fut.consumption_MWh).clip(upper=0).abs().max() < 1
    wet = extend(df, train(df), 2027, hydro_factor=1.4)
    assert wet[wet.is_forecast].fossil_MWh.sum() < fut.fossil_MWh.sum()


def test_model_beats_naive_on_fossil():
    hourly, windows = backtest(load_grid())
    assert hourly.loc["Fosil üretim", "Model hatası (%)"] < hourly.loc["Fosil üretim", "Naif hata (%)"]


def test_cash_flow():
    b = size_battery(100, 30)
    cf = cash_flow(b, 5, 0, 15000, 250, life_years=10, fade=0.0)
    assert cf.cash.iloc[0] == pytest.approx(-b.nominal_kwh * 15000)
    assert cf.cash.iloc[1] == pytest.approx(annual_saving_tl(b, 5, 0, 250))
    assert cf.cumulative.iloc[-1] == pytest.approx(cf.cash.sum())
    faded = cash_flow(b, 5, 0, 15000, 250, life_years=10, fade=0.02)
    assert faded.cumulative.iloc[-1] < cf.cumulative.iloc[-1]


def test_target_growth_scenario_has_more_renewables():
    df = load_grid()
    m = train(df)
    trend = extend(df, m, 2035)
    target = extend(df, m, 2035, growth="target")
    t35, g35 = trend[trend.year == 2035], target[target.year == 2035]
    assert g35.wind.mean() > t35.wind.mean()
    assert g35.fossil_MWh.sum() < t35.fossil_MWh.sum()


def test_recommend_meets_capacity_and_power():
    from sunshift.catalog import recommend
    for kwh, kw in [(15, 5), (134, 36), (248, 65), (807, 173), (3080, 689)]:
        r = recommend(kwh, kw)
        assert not r.empty
        assert (r["Toplam kWh"] >= kwh).all() and (r["Toplam kW"] >= kw).all()
    assert recommend(15, 5).iloc[0]["Adet"] == 1
