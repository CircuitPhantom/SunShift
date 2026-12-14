import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from sunshift.battery import (ROOFTOP_PV_EF, average_use, daily_co2_saving_kg, daily_evening_load,
                              payback_years, size_battery)
from sunshift.grid import (EVENING_HOURS, MIDDAY_HOURS, fossil_gap_by_year, hourly_profile,
                           load_grid, window_intensity)

MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos",
          "Eylül", "Ekim", "Kasım", "Aralık"]
# ÖRNEK / SENTETİK profil (kWh), gerçek ölçüm değildir.
SAMPLE = [8, 8, 8, 8, 8, 9, 14, 30, 62, 70, 72, 70, 60, 68, 70, 62, 48, 36, 30, 26, 22, 14, 9, 8]

st.set_page_config(page_title="SunShift", page_icon="🌅", layout="wide")


@st.cache_data
def grid():
    return load_grid()


df = grid()
st.title("🌅 SunShift")
st.caption("Güneş battıktan sonraki fosil pik (17.00–21.00) için batarya boyutlandırma")

with st.sidebar:
    st.header("Şebeke verisi")
    year = st.selectbox("Yıl", sorted(df.year.unique(), reverse=True))
    month_name = st.selectbox("Ay", ["Tüm yıl"] + MONTHS)
    months = list(range(1, 13)) if month_name == "Tüm yıl" else [MONTHS.index(month_name) + 1]

    st.header("Batarya")
    coverage = st.slider("Akşam tüketiminin ne kadarı bataryadan?", 10, 100, 100, 5) / 100
    dod = st.slider("Kullanılabilir derinlik (DoD) %", 50, 100, 90) / 100
    rte = st.slider("Gidiş-dönüş verimi %", 70, 98, 90) / 100
    source = st.radio("Şarj kaynağı", ["Şebekeden (öğle)", "Boşa gidecek çatı GES fazlası"])

    st.header("Maliyet (VARSAYIM)")
    st.caption("Kendi faturanızdaki ve teklifinizdeki değerleri girin.")
    peak_price = st.number_input("Puant tarife (TL/kWh)", 0.0, value=5.0, step=0.1)
    day_price = st.number_input("Gündüz tarife (TL/kWh)", 0.0, value=3.5, step=0.1)
    cost = st.number_input("Kurulu batarya maliyeti (TL/kWh)", 0.0, value=15000.0, step=500.0)
    days = st.number_input("Yılda kullanım günü", 1, 365, 250)

# 1) Kurum profili
st.subheader("1. Kurumunuzun saatlik tüketimi")
upload = st.file_uploader("CSV yükleyin (sütunlar: timestamp, kwh)", type="csv")
if upload:
    try:
        load = pd.read_csv(upload)
        load["timestamp"] = pd.to_datetime(load["timestamp"], format="ISO8601")
        load["kwh"] = pd.to_numeric(load["kwh"])
        if load["kwh"].isna().any() or (load["kwh"] < 0).any():
            raise ValueError("kwh sütununda boş veya negatif değer var.")
        daily = daily_evening_load(load)
        if daily.empty:
            raise ValueError("17.00–21.00 saatleri tam olan hiç gün yok.")
    except (KeyError, ValueError) as e:
        st.error(f"Dosya okunamadı: {e}")
        st.stop()
    pct = st.slider("Günlerin yüzde kaçını tam karşılasın?", 50, 100, 90,
                    help="En yüksek güne göre boyutlandırmak gereksiz yatırıma yol açabilir.")
    evening_kwh = daily.energy_kwh.quantile(pct / 100)
    peak_kw = daily.peak_kw.quantile(pct / 100)
    st.caption(f"{len(daily)} tam gün okundu. En yüksek gün: {daily.energy_kwh.max():.0f} kWh.")
else:
    st.info("Dosya yüklenmedi: aşağıdaki **örnek/sentetik** profil kullanılıyor. Değerleri değiştirebilirsiniz.")
    edited = st.data_editor(pd.DataFrame([SAMPLE], columns=[f"{h:02d}" for h in range(24)],
                                         index=["kWh"]))
    values = edited.iloc[0].fillna(0).clip(lower=0).tolist()
    evening_kwh = sum(values[h] for h in EVENING_HOURS)
    peak_kw = max(values[h] for h in EVENING_HOURS)

# 2) Sonuç
profile = hourly_profile(df, year, months)
i_eve = window_intensity(profile, EVENING_HOURS)
i_mid = window_intensity(profile, MIDDAY_HOURS)
bat = size_battery(evening_kwh, peak_kw, coverage, dod, rte)
from_grid = source.startswith("Şebeke")
# Yüklenen dosyada etki, her günün gerçek tüketimine göre hesaplanır.
used = average_use(bat, daily.energy_kwh, coverage) if upload else bat
co2 = daily_co2_saving_kg(used, i_eve, i_mid if from_grid else ROOFTOP_PV_EF)
payback = payback_years(used, peak_price, day_price if from_grid else 0.0, cost, days)

st.subheader("2. Önerilen batarya")
c = st.columns(4)
c[0].metric("Kapasite", f"{bat.nominal_kwh:,.0f} kWh")
c[1].metric("Güç", f"{bat.power_kw:,.0f} kW")
c[2].metric("Yıllık CO₂e etkisi", f"{co2 * days / 1000:+,.1f} ton", help="+ tasarruf, − artış")
c[3].metric("Geri ödeme", f"{payback:.1f} yıl" if payback is not None else "Geri ödemiyor")
if co2 < 0:
    st.warning(f"Bu dönemde öğle elektriği ({i_mid:.0f} gCO₂e/kWh) akşamdan ({i_eve:.0f}) daha temiz "
               "değil: şebekeden şarj **salımı artırır**. Yatırımdan önce çatı güneş enerjisini değerlendirin.")

# 3) Grafikler
st.subheader("3. Şebekede ne oluyor?")
left, right = st.columns(2)
fig = go.Figure(go.Scatter(x=profile.index, y=profile.fossil_MWh / 1000, name="Fosil üretim"))
fig.add_vrect(x0=17, x1=21, fillcolor="orange", opacity=0.2, line_width=0, annotation_text="17–21")
fig.add_vrect(x0=11, x1=15, fillcolor="gold", opacity=0.12, line_width=0, annotation_text="şarj")
fig.update_layout(title=f"Saatlik ortalama fosil üretim, {month_name} {year}",
                  xaxis_title="Saat", yaxis_title="GW")
left.plotly_chart(fig)
gap = fossil_gap_by_year(df)
fig2 = go.Figure(go.Bar(x=gap.index, y=gap.values, text=gap.round(1), textposition="outside"))
fig2.update_layout(title="Öğle → akşam fosil farkı büyüyor", yaxis_title="GW")
right.plotly_chart(fig2)

st.caption("Veri: EPİAŞ Şeffaflık Platformu, Ahmet Zamanis (Kaggle), CC BY-SA 4.0. Emisyon: IPCC AR5 "
           "ortalama faktörleri (marjinal değil). Güneş verisi lisanssız çatı üretimini kapsamaz.")
