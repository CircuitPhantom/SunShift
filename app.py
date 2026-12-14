import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from sunshift.battery import (ROOFTOP_PV_EF, average_use, daily_co2_saving_kg, daily_evening_load,
                              payback_years, read_load, size_battery)
from sunshift.forecast import backtest, extend, train
from sunshift.grid import (EVENING_HOURS, MIDDAY_HOURS, fossil_gap_by_year, hourly_profile,
                           load_grid, mix_intensity, window_intensity, window_mix)
from sunshift.impact import GROUP_ORDER, compare

MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos",
          "Eylül", "Ekim", "Kasım", "Aralık"]
# ÖRNEK / SENTETİK profil (kWh), gerçek ölçüm değildir.
SAMPLE = [8, 8, 8, 8, 8, 9, 14, 30, 62, 70, 72, 70, 60, 68, 70, 62, 48, 36, 30, 26, 22, 14, 9, 8]

# Renkler: .streamlit/config.toml ile aynı. Grafik paletleri renk körlüğü için doğrulandı.
INK, MUTED, PAPER, RULE = "#172033", "#5A6478", "#F1F3F6", "#D9DEE6"
DUSK, DUSK_LIGHT, SUN, IDLE = "#3B3A8F", "#B9B8E3", "#F2A600", "#B9C0CC"
GROUP_COLORS = dict(zip(GROUP_ORDER, ["#257DE0", "#F47230", "#6A4CE2", "#EE7FAC", "#008A17", SUN]))
LOSS_COLORS = {"Santralde ısı olarak kaybolan": "#F47230", "Batarya kaybı": "#6A4CE2",
               "Boşa giden güneş fazlası": SUN}

st.set_page_config(page_title="SunShift", page_icon="🌅", layout="wide")

st.html("""<style>
h1, h2, h3, .ss-wordmark { font-stretch: 118%; letter-spacing: -0.01em; }
h2 { font-size: clamp(1.6rem, 3.4vw, 2.3rem) !important; }
[data-testid="stSidebar"] h2 { font-size: 1.2rem !important; }
[data-testid="stMetricValue"], .ss-num { font-variant-numeric: tabular-nums; }
.ss-wordmark { font-size: clamp(2.6rem, 6vw, 4.4rem); font-weight: 850; font-stretch: 125%;
  line-height: .95; margin: 0; color: #172033; }
.ss-lede { max-width: 62ch; color: #5A6478; font-size: 1.05rem; margin: .6rem 0 0; }
.ss-headline { max-width: 34ch; font-size: clamp(1.35rem, 2.6vw, 1.9rem); font-weight: 650;
  font-stretch: 105%; line-height: 1.25; margin: 2.2rem 0 1.1rem; color: #172033; }
.ss-strip { overflow-x: auto; padding-bottom: .4rem; }
.ss-grid { display: grid; grid-template-columns: repeat(24, minmax(1.7rem, 1fr)); gap: 3px;
  min-width: 42rem; }
.ss-band { grid-row: 1; font-size: .82rem; color: #5A6478; padding: 0 0 .35rem .1rem;
  border-bottom: 2px solid; margin-bottom: .35rem; }
.ss-band.charge { grid-column: 12 / span 4; border-color: #F2A600; }
.ss-band.dusk { grid-column: 18 / span 4; border-color: #3B3A8F; color: #3B3A8F; font-weight: 650; }
.ss-cell { grid-row: 2; height: 4.6rem; border-radius: 3px; display: flex; align-items: flex-end;
  justify-content: center; padding-bottom: .35rem; font-size: .72rem; font-weight: 600; }
.ss-hour { grid-row: 3; text-align: center; font-size: .72rem; color: #5A6478; padding-top: .3rem; }
.ss-scale { display: flex; align-items: center; gap: .6rem; font-size: .8rem; color: #5A6478;
  margin-top: .6rem; }
.ss-ramp { width: 9rem; height: .55rem; border-radius: 2px;
  background: linear-gradient(90deg, #E2E5F1, #23225C); }
[data-testid="stMetric"] { border-top: 3px solid #3B3A8F; padding-top: .6rem; }
.ss-verdict { max-width: 68ch; font-size: 1.08rem; line-height: 1.55; }
</style>""")


FORECAST_TO = 2030
# Barajlı hidro, yağışa bağlıdır ve tahmin edilemez: kullanıcı senaryo seçer.
HYDRO = {"Normal yıl": 1.0, "Kurak yıl (2025 gibi)": 0.8, "Yağışlı yıl (2026 gibi)": 1.5}


@st.cache_data
def real_grid():
    return load_grid()


@st.cache_resource
def grid_model():
    return train(real_grid())


@st.cache_data
def grid(hydro: float):
    return extend(real_grid(), grid_model(), FORECAST_TO, hydro)


@st.cache_data
def profile_for(year: int, months: tuple[int, ...], hydro: float):
    return hourly_profile(grid(hydro), year, list(months))


@st.cache_data
def model_check():
    return backtest(real_grid())


@st.cache_data
def yearly_windows(hydro: float) -> pd.DataFrame:
    rows = []
    for y in range(2018, FORECAST_TO + 1):
        p = profile_for(y, tuple(range(1, 13)), hydro)
        rows.append({"year": y, "eve": window_intensity(p, EVENING_HOURS),
                     "mid": window_intensity(p, MIDDAY_HOURS)})
    return pd.DataFrame(rows).set_index("year")


def tr(x: float, digits: int = 0) -> str:
    """Türkçe sayı biçimi: 12.345,6"""
    s = f"{x:,.{digits}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def plot_layout(fig: go.Figure, title: str, height: int = 340, **kw) -> go.Figure:
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color=INK), x=0, xanchor="left"),
        font=dict(family="Archivo, sans-serif", color=INK, size=13),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        separators=",.", height=height, margin=dict(l=8, r=8, t=56, b=8),
        hoverlabel=dict(bgcolor="white", font=dict(family="Archivo, sans-serif", color=INK)),
        **kw)
    axis = dict(gridcolor=RULE, zeroline=False, linecolor=RULE, automargin=True,
                tickfont=dict(color=MUTED), title_font=dict(color=MUTED, size=12))
    fig.update_xaxes(**axis)
    fig.update_yaxes(**axis)
    return fig


def show(fig: go.Figure, where=st):
    where.plotly_chart(fig, theme=None, config={"displayModeBar": False})


def ramp(t: float) -> str:
    """0 → açık gökyüzü, 1 → koyu alacakaranlık (tek renk tonu, açıktan koyuya)."""
    a, b = (0xE2, 0xE5, 0xF1), (0x23, 0x22, 0x5C)
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def day_strip(profile: pd.DataFrame) -> str:
    gw = profile["fossil_MWh"] / 1000
    lo, hi = gw.min(), gw.max()
    cells, hours = [], []
    for h, v in gw.items():
        t = (v - lo) / (hi - lo) if hi > lo else 0.5
        fg = "#FFFFFF" if t > 0.5 else INK
        cells.append(f'<div class="ss-cell ss-num" style="background:{ramp(t)};color:{fg}" '
                     f'title="{h:02d}.00: {tr(v, 1)} GW fosil üretim">{tr(v, 1)}</div>')
        hours.append(f'<div class="ss-hour ss-num">{h:02d}</div>')
    return (f'<div class="ss-strip" role="img" aria-label="Saatlik ortalama fosil üretim, '
            f'en düşük {tr(lo, 1)} GW, en yüksek {tr(hi, 1)} GW"><div class="ss-grid">'
            '<div class="ss-band charge">şarj penceresi 11–15</div>'
            '<div class="ss-band dusk">akşam kör noktası 17–21</div>'
            + "".join(cells) + "".join(hours) +
            '</div></div><div class="ss-scale">Saatlik ortalama fosil üretim, GW '
            f'<span class="ss-num">{tr(lo, 1)}</span><span class="ss-ramp"></span>'
            f'<span class="ss-num">{tr(hi, 1)}</span></div>')


last_real = real_grid().time.max()


def year_label(y: int) -> str:
    if y > last_real.year:
        return f"{y} (tahmin)"
    if y == last_real.year:
        return f"{y} (gerçek + tahmin)"
    return str(y)


with st.sidebar:
    st.header("Şebeke verisi")
    year = st.selectbox("Yıl", list(range(FORECAST_TO, 2017, -1)), format_func=year_label,
                        index=FORECAST_TO - last_real.year + 1)
    month_name = st.selectbox("Ay", ["Tüm yıl"] + MONTHS)
    months = tuple(range(1, 13)) if month_name == "Tüm yıl" else (MONTHS.index(month_name) + 1,)
    hydro = 1.0
    if year >= last_real.year:
        hydro = HYDRO[st.radio(
            "Tahmin edilen aylar için yağış senaryosu", list(HYDRO),
            help="Barajlı hidro üretimi yağışa bağlıdır ve önceden bilinemez. Yağışlı yılda "
                 "hidro artar, fosil üretim azalır.")]
    gap_method = st.radio(
        "Akşam açığını hangi santraller kapatıyor?",
        ["Yalnız fosil santraller", "Şebekenin ortalama karışımı"],
        help="Talep artınca devreye giren santral çoğunlukla fosildir; bu bir VARSAYIMDIR. "
             "Ortalama karışım rüzgâr ve hidroyu da içerir, daha iyimser sonuç verir. "
             "Seçim öğle şarjına da aynı şekilde uygulanır.")
    fossil_only = gap_method.startswith("Yalnız")

    st.header("Batarya")
    coverage = st.slider("Akşam tüketiminin bataryadan karşılanan payı (%)", 10, 100, 100, 5) / 100
    dod = st.slider("Kullanılabilir derinlik, DoD (%)", 50, 100, 90) / 100
    rte = st.slider("Gidiş-dönüş verimi (%)", 70, 98, 90) / 100
    source = st.radio("Batarya neyle şarj olacak?",
                      ["Çatı GES'in boşa gidecek fazlası", "Şebeke (öğle saatleri)"])
    from_grid = source.startswith("Şebeke")

    st.header("Maliyet")
    st.caption("Varsayılan değerler örnektir. Kendi faturanızdaki ve aldığınız teklifteki "
               "değerleri girin.")
    peak_price = st.number_input("Puant tarife (TL/kWh)", 0.0, value=5.0, step=0.1)
    day_price = st.number_input("Gündüz tarife (TL/kWh)", 0.0, value=3.5, step=0.1)
    cost = st.number_input("Kurulu batarya maliyeti (TL/kWh)", 0.0, value=15000.0, step=500.0)
    days = int(st.number_input("Yılda kullanım günü", 1, 365, 250))

df = grid(hydro)
profile = profile_for(year, months, hydro)
period = f"{year}" if month_name == "Tüm yıl" else f"{month_name} {year}"
sel = df[(df.year == year) & df.month.isin(months)]
forecast_share = float(sel.is_forecast.mean())

# Giriş: şebekenin günlük döngüsü
st.html('<p class="ss-wordmark">SunShift</p><p class="ss-lede">Güneş battıktan sonra şebeke '
        'fosil yakıta döner. SunShift, okulunuzun ya da kampüsünüzün akşam 17.00–21.00 '
        'tüketimini bataryadan karşılamak için gereken kapasiteyi hesaplar ve bataryasız '
        'kalırsanız ne kadar fosil yakıt yakıldığını gösterir.</p>')
gap_gw = (profile.loc[EVENING_HOURS, "fossil_MWh"].mean()
          - profile.loc[MIDDAY_HOURS, "fossil_MWh"].mean()) / 1000
if gap_gw > 0:
    headline = (f"{period}: güneş battıktan sonra şebeke her saat ortalama "
                f"{tr(gap_gw, 1)} GW daha fazla fosil elektrik üretiyor.")
else:
    headline = (f"{period}: akşam fosil üretimi öğleden {tr(-gap_gw, 1)} GW düşük. "
                "Bu dönemde kör nokta belirgin değil.")
st.html(f'<p class="ss-headline">{headline}</p>' + day_strip(profile))
if forecast_share > 0:
    real_until = f"{last_real.day} {MONTHS[last_real.month - 1]} {last_real.year}"
    kind = ("tamamen" if forecast_share == 1 else f"%{tr(forecast_share * 100)}'i")
    st.info(f"**Bu dönemin {kind} yapay zekâ tahminidir.** Gerçek veri {real_until} tarihinde "
            "bitiyor; sonrası 2021–2026 verisiyle eğitilen modelden geliyor. Modelin geçmişte "
            "ne kadar tuttuğu sayfanın sonunda.", icon=":material/insights:")

# 1) Kurum profili
st.header("Kurumunuzun tüketimi", divider="gray")
upload = st.file_uploader("Saatlik tüketim CSV'si yükleyin (sütunlar: timestamp, kwh)",
                          type="csv")
daily = None
if upload:
    try:
        load = read_load(pd.read_csv(upload))
        daily = daily_evening_load(load)
        if daily.empty:
            raise ValueError("17.00–21.00 saatlerinin dördü de dolu olan hiç gün yok.")
    except (KeyError, ValueError, pd.errors.ParserError) as e:
        st.error(f"Dosya okunamadı: {e} Biçim örneği: `2026-03-02 17:00,42.5`")
        st.stop()
    pct = st.slider("Günlerin yüzde kaçında akşam tüketimi tam karşılansın?", 50, 100, 90,
                    help="En yoğun güne göre boyutlandırmak, çoğu gün yarı boş kalan pahalı "
                         "bir batarya demektir.")
    evening_kwh = float(daily.energy_kwh.quantile(pct / 100))
    peak_kw = float(daily.peak_kw.quantile(pct / 100))
    hourly = load.groupby(load.timestamp.dt.hour)["kwh"].mean().reindex(range(24), fill_value=0)
    st.caption(f"{len(daily)} tam gün okundu. Akşam tüketimi en yüksek gün: "
               f"{tr(daily.energy_kwh.max())} kWh.")
else:
    st.info("Dosya yüklemediniz. Aşağıdaki **örnek (sentetik)** okul profili kullanılıyor; "
            "gerçek ölçüm değildir. Hücrelere tıklayıp değiştirebilirsiniz.")
    edited = st.data_editor(pd.DataFrame([SAMPLE], columns=[f"{h:02d}" for h in range(24)],
                                         index=["kWh"]))
    values = edited.iloc[0].fillna(0).clip(lower=0).astype(float).tolist()
    evening_kwh = sum(values[h] for h in EVENING_HOURS)
    peak_kw = max(values[h] for h in EVENING_HOURS)
    hourly = pd.Series(values, index=range(24))

fig = go.Figure(go.Bar(
    x=hourly.index, y=hourly.values,
    marker=dict(color=[DUSK if h in EVENING_HOURS else IDLE for h in hourly.index],
                cornerradius=4),
    hovertemplate="%{x:02d}.00: %{y:,.1f} kWh<extra></extra>"))
show(plot_layout(fig, "Ortalama günlük tüketim (koyu: bataryadan)",
                 height=260, xaxis=dict(dtick=1, title=None), yaxis=dict(title="kWh"),
                 bargap=0.25))

# 2) Hesap
eve_mix = window_mix(profile, EVENING_HOURS, fossil_only)
mid_mix = window_mix(profile, MIDDAY_HOURS, fossil_only)
i_eve, i_mid = mix_intensity(eve_mix), mix_intensity(mid_mix)
bat = size_battery(evening_kwh, peak_kw, coverage, dod, rte)
# Yüklenen dosyada etki, her günün gerçek tüketimine göre hesaplanır.
used = average_use(bat, daily.energy_kwh, coverage) if daily is not None else bat
co2 = daily_co2_saving_kg(used, i_eve, i_mid if from_grid else ROOFTOP_PV_EF)
payback = payback_years(used, peak_price, day_price if from_grid else 0.0, cost, days)
scen = compare(used, eve_mix, mid_mix if from_grid else None, days)
without, with_b = scen["Bataryasız"], scen["SunShift bataryasıyla"]

st.header("Önerilen batarya", divider="gray")
c = st.columns(4)
c[0].metric("Kapasite", f"{tr(bat.nominal_kwh)} kWh",
            help="Satın alınacak nominal kapasite = akşam enerjisi × pay / (DoD × √verim)")
c[1].metric("Güç", f"{tr(bat.power_kw)} kW")
c[2].metric("Yıllık CO₂e azalması" if co2 >= 0 else "Yıllık CO₂e artışı",
            f"{tr(abs(co2) * days / 1000, 1)} ton",
            help="Bataryalı senaryonun bataryasız senaryoya göre farkı.")
c[3].metric("Geri ödeme", f"{tr(payback, 1)} yıl" if payback is not None else "Geri ödemiyor",
            help="Batarya yaşlanması ve PV yatırımı dahil değildir.")
if co2 < 0:
    st.warning(f"{period} döneminde öğle elektriği ({tr(i_mid)} gCO₂e/kWh) akşamdan "
               f"({tr(i_eve)} gCO₂e/kWh) temiz değil. Şebekeden şarj edilen batarya salımı "
               "**artırır**. Önce çatı güneş enerjisini değerlendirin.")

# 3) Bataryasız senaryo
st.header("Batarya kurulmazsa ne olur?", divider="gray")
diff_t = (without.co2_kg - with_b.co2_kg) / 1000
lead = (f"Bataryasız kalırsanız akşam {tr(without.fossil_kwh / 1000, 1)} MWh elektrik yılda fosil "
        f"santrallerden gelir. Bunun için {tr(without.fuel_kwh / 1000, 1)} MWh yakıt yakılır, "
        f"{tr(without.heat_loss_kwh / 1000, 1)} MWh'i santralde ısı olarak kaybolur ve "
        f"{tr(without.co2_kg / 1000, 1)} ton CO₂e salınır.")
if not from_grid:
    lead += (f" Aynı sırada çatıdaki {tr(without.wasted_solar_kwh / 1000, 1)} MWh güneş fazlası "
             "kullanılmadan boşa gider.")
lead += (f" SunShift bataryasıyla yıllık salım <strong>{tr(abs(diff_t), 1)} ton "
         f"{'azalır' if diff_t >= 0 else 'artar'}</strong>.")
st.markdown(f'<div class="ss-verdict">{lead}</div>', unsafe_allow_html=True)

names = list(scen)
left, right = st.columns(2, gap="large")
fig = go.Figure()
for g in GROUP_ORDER:
    vals = [scen[n].co2_by_group[g] / 1000 for n in names]
    if max(vals) <= 0:
        continue
    fig.add_bar(y=names, x=vals, name=g, orientation="h",
                marker=dict(color=GROUP_COLORS[g], line=dict(color=PAPER, width=2)),
                hovertemplate=f"{g}: %{{x:,.2f}} ton<extra>%{{y}}</extra>")
for n in names:
    fig.add_annotation(y=n, x=scen[n].co2_kg / 1000, text=f"<b>{tr(scen[n].co2_kg / 1000, 1)} ton</b>",
                       showarrow=False, xanchor="left", xshift=6, font=dict(color=INK))
show(plot_layout(fig, "Yıllık CO₂e, kaynağa göre (ton)", barmode="stack",
                 yaxis=dict(autorange="reversed"), xaxis=dict(title=None),
                 legend=dict(orientation="h", y=-0.15, x=0, traceorder="normal")), left)

loss = {"Santralde ısı olarak kaybolan": [scen[n].heat_loss_kwh for n in names],
        "Batarya kaybı": [scen[n].battery_loss_kwh for n in names],
        "Boşa giden güneş fazlası": [scen[n].wasted_solar_kwh for n in names]}
fig = go.Figure()
for k, vals in loss.items():
    if max(vals) <= 0:
        continue
    fig.add_bar(y=names, x=[v / 1000 for v in vals], name=k, orientation="h",
                marker=dict(color=LOSS_COLORS[k], line=dict(color=PAPER, width=2)),
                hovertemplate=f"{k}: %{{x:,.1f}} MWh<extra>%{{y}}</extra>")
for n in names:
    fig.add_annotation(y=n, x=scen[n].lost_kwh / 1000, text=f"<b>{tr(scen[n].lost_kwh / 1000, 1)} MWh</b>",
                       showarrow=False, xanchor="left", xshift=6, font=dict(color=INK))
show(plot_layout(fig, "Yıllık kaybolan enerji (MWh)", barmode="stack",
                 yaxis=dict(autorange="reversed"), xaxis=dict(title=None),
                 legend=dict(orientation="h", y=-0.15, x=0, traceorder="normal")), right)

with st.expander("Tablo olarak göster"):
    rows = {
        "Fosil santralde üretilen elektrik (MWh)": [s.fossil_kwh / 1000 for s in scen.values()],
        "Yakılan yakıtın enerjisi (MWh)": [s.fuel_kwh / 1000 for s in scen.values()],
        "Santralde ısı olarak kaybolan (MWh)": [s.heat_loss_kwh / 1000 for s in scen.values()],
        "Boşa giden güneş fazlası (MWh)": [s.wasted_solar_kwh / 1000 for s in scen.values()],
        "Batarya kaybı (MWh)": [s.battery_loss_kwh / 1000 for s in scen.values()],
        **{f"CO₂e, {g} (ton)": [s.co2_by_group[g] / 1000 for s in scen.values()]
           for g in GROUP_ORDER},
        "CO₂e, toplam (ton)": [s.co2_kg / 1000 for s in scen.values()],
    }
    st.dataframe(pd.DataFrame(rows, index=names).T.round(2), width="stretch")
    st.caption("Santral verimleri (doğal gaz %52, ithal kömür %39, linyit %33, diğer %33–36) "
               "tipik değerlerdir, takım varsayımıdır.")

# 4) Şebeke
st.header("Şebekede ne oluyor?", divider="gray")
left, right = st.columns(2, gap="large")
fig = go.Figure(go.Scatter(x=profile.index, y=profile.fossil_MWh / 1000, mode="lines",
                           line=dict(color=INK, width=2), name="Fosil üretim",
                           hovertemplate="%{x:02d}.00: %{y:,.1f} GW<extra></extra>"))
fig.add_vrect(x0=17, x1=21, fillcolor=DUSK, opacity=0.14, line_width=0,
              annotation_text="akşam 17–21", annotation_position="top left",
              annotation_font_color=DUSK)
fig.add_vrect(x0=11, x1=15, fillcolor=SUN, opacity=0.16, line_width=0,
              annotation_text="şarj 11–15", annotation_position="top left",
              annotation_font_color=MUTED)
fossil_gw = profile.fossil_MWh / 1000
show(plot_layout(fig, f"Saatlik ortalama fosil üretim, {period} (GW)", hovermode="x",
                 xaxis=dict(dtick=2, title="Saat"),
                 yaxis=dict(range=[fossil_gw.min() * 0.95, fossil_gw.max() * 1.08])), left)

gap = fossil_gap_by_year(df)
is_fc = [y >= last_real.year for y in gap.index]
fig = go.Figure(go.Bar(
    x=gap.index, y=gap.values, text=[tr(v, 1) for v in gap.values], textposition="outside",
    textfont=dict(color=INK),
    marker=dict(color=[DUSK if y == year else DUSK_LIGHT for y in gap.index], cornerradius=4,
                pattern=dict(shape=["/" if f else "" for f in is_fc], fgcolor=PAPER, size=6, fillmode="overlay")),
    customdata=["tahmin" if f else "gerçek" for f in is_fc],
    hovertemplate="%{x}: %{y:,.2f} GW (%{customdata})<extra></extra>"))
fig.add_vrect(x0=last_real.year - 0.5, x1=FORECAST_TO + 0.5, fillcolor=RULE, opacity=0.35,
              line_width=0, layer="below", annotation_text="tahmin",
              annotation_position="top left", annotation_font_color=MUTED)
show(plot_layout(fig, "Akşam ile öğle arasındaki fosil üretim farkı (GW)",
                 xaxis=dict(dtick=1), yaxis=dict(rangemode="tozero")), right)

# 5) Tahmin modeli
st.header("Önümüzdeki yıllar: yapay zekâ tahmini", divider="gray")
yw = yearly_windows(hydro)
y_now = last_real.year - 1
st.markdown(
    f'<div class="ss-verdict">Çatılara kurulan güneş paneli arttıkça öğle elektriği temizleniyor: '
    f'{y_now} yılında öğle {tr(yw.loc[y_now, "mid"])}, akşam {tr(yw.loc[y_now, "eve"])} '
    f'gCO₂e/kWh. Model {FORECAST_TO} için öğleyi {tr(yw.loc[FORECAST_TO, "mid"])}, akşamı '
    f'{tr(yw.loc[FORECAST_TO, "eve"])} gCO₂e/kWh bekliyor. Fark büyüdükçe öğle fazlasını akşama '
    'taşıyan batarya daha çok salım azaltır.</div>', unsafe_allow_html=True)
left, right = st.columns(2, gap="large")
fig = go.Figure()
for col, name, color in (("eve", "Akşam 17–21", DUSK), ("mid", "Öğle 11–15", SUN)):
    real = yw.loc[: last_real.year - 1, col]
    fut = yw.loc[last_real.year - 1:, col]
    fig.add_scatter(x=real.index, y=real.values, name=name, mode="lines+markers",
                    line=dict(color=color, width=2), marker=dict(size=8, line=dict(color=PAPER, width=2)),
                    hovertemplate=f"{name}, %{{x}}: %{{y:,.0f}} gCO₂e/kWh<extra></extra>")
    fig.add_scatter(x=fut.index, y=fut.values, name=f"{name} (tahmin)", mode="lines+markers",
                    line=dict(color=color, width=2, dash="dot"), showlegend=False,
                    marker=dict(size=8, symbol="circle-open", color=color),
                    hovertemplate=f"{name}, %{{x}} tahmin: %{{y:,.0f}} gCO₂e/kWh<extra></extra>")
fig.add_vrect(x0=2017.5, x1=2020.5, fillcolor=RULE, opacity=0.35, line_width=0, layer="below",
              annotation_text="lisanssız güneş yok", annotation_position="bottom left",
              annotation_font_color=MUTED)
show(plot_layout(fig, "Şebekenin karbon yoğunluğu, ortalama karışım (gCO₂e/kWh)",
                 xaxis=dict(dtick=1), hovermode="x unified",
                 legend=dict(orientation="h", y=-0.15, x=0)), left)

fc = df[df.is_forecast | (df.time >= "2021-01-01")]
solar_y = fc.groupby("year")[["solar", "solar_unlicensed"]].mean() / 1000
fig = go.Figure()
for col, name, color in (("solar_unlicensed", "Lisanssız (çatı) güneş, tahmini", SUN),
                         ("solar", "Lisanslı güneş", "#F47230")):
    fig.add_bar(x=solar_y.index, y=solar_y[col], name=name,
                marker=dict(color=color, line=dict(color=PAPER, width=2),
                            pattern=dict(shape=["/" if y >= last_real.year else "" for y in solar_y.index],
                                         fgcolor=PAPER, size=6, fillmode="overlay")),
                hovertemplate=f"{name}, %{{x}}: %{{y:,.1f}} GW<extra></extra>")
show(plot_layout(fig, "Ortalama güneş üretimi (GW); taralı çubuklar tahmin", barmode="stack",
                 xaxis=dict(dtick=1), legend=dict(orientation="h", y=-0.15, x=0)), right)

with st.expander("Model nasıl çalışıyor, ne kadar doğru?"):
    hourly_err, windows = model_check()
    st.markdown(
        "**Yöntem.** scikit-learn Ridge regresyon. Tüketim, güneş ve rüzgâr için saat, mevsim, "
        "hafta sonu ve büyüme trendi özellikleri; hidro, jeotermal ve dış ticaret için trendsiz "
        "mevsimsel model kullanılır. Fosil üretim, tüketimden fosil dışı üretim çıkarılarak "
        "bulunur ve yakıtlara son 12 ayın saatlik paylarıyla bölünür. Model 2021'den bu yana "
        "yaklaşık 50.000 saatlik gerçek veriyle uygulama açılırken eğitilir.\n\n"
        "**Sınama.** Model 2025 öncesiyle eğitildi, 2025 ve 2026'yı hiç görmeden tahmin etti. "
        "Karşılaştırma için naif yöntem: aynı saatin 52 hafta önceki değeri.")
    st.dataframe(hourly_err.round(1), width="stretch")
    st.dataframe(windows.reset_index(names="Ölçüt").set_index(["Yıl", "Ölçüt"]).round(1),
                 width="stretch")
    st.caption("2026 sapması yağıştan: 2026'nın ilk dokuz ayında barajlı hidro ortalaması "
               "9,8 GW, önceki yıllarda 5–7 GW. Yağış önceden bilinemediği için yağış senaryosu "
               "kenar çubuğundan seçilir. Bayramlar ve ekonomik şoklar modelde yoktur.")

st.caption("Veri: EPİAŞ Şeffaflık Platformu; 2018–2022 Ahmet Zamanis (Kaggle, CC BY-SA 4.0), "
           "2022–2026 Zenodo 10.5281/zenodo.25017402 (CC BY 4.0). Emisyon: IPCC AR5 yaşam döngüsü "
           "medyanları. Lisanssız güneş, tüketim ile lisanslı üretim farkından tahmin edilir "
           "(2021 sonrası). Tarife, batarya fiyatı ve santral verimleri varsayımdır.")
