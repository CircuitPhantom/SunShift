<img src="../assets/logo.png" alt="SunShift" width="220">

# Veri Kaynakları Listesi (indirme tarihi: 14.12.2026)

| Kaynak | Bağlantı | Lisans | Kullanım |
|---|---|---|---|
| Hourly energy data, Türkiye 2018-2023 (Ahmet Zamanis; EPİAŞ) | https://www.kaggle.com/datasets/ahmetzamanis/energy-consumption-and-pricing-trkiye-2018-2023 | CC BY-SA 4.0 | 01.01.2018–15.11.2022 arası ana veri, `data/raw/full_data.csv` |
| Pre-Hour Extreme Low-Price Warning, replication package (Zenodo; EPİAŞ) | https://zenodo.org/records/25017402 (DOI 10.5281/zenodo.25017402) | CC BY 4.0 | 16.11.2022–16.10.2026 arası ana veri; paketten yalnızca `data/data.xlsx` alındı, `data/raw/epias_2022_2026.csv` |
| Electrical Power Demand In Turkey (Dharani K R A; EPİAŞ) | https://www.kaggle.com/datasets/dharanikra/electrical-power-demand-in-turkey | Belirtilmemiş ("Unknown") | Yalnızca doğrulama; depoya eklenmedi |
| Yaşam döngüsü emisyon faktörleri | IPCC AR5, Çalışma Grubu III, Ek III | IPCC kullanım koşulları | CO₂e hesabı |

| 2035 güneş + rüzgâr hedefi: 120 GW (Enerji ve Tabii Kaynaklar Bakanı A. Bayraktar) | https://www.dha.com.tr/politika/bakan-bayraktar-2035-yilina-kadar-ruzgar-ve-gunes-enerjisi-kapasitemizi-120-gwa-cikarmayi-hedefliyoruz-2862941 | Haber metni | "Resmî 2035 hedefi" senaryosu |
| Mart 2026 kurulu güç: güneş 26.339 MW, rüzgâr 15.066 MW (AA Enerji) | https://www.aa.com.tr/tr/enerjiterminali/genel/turkiyenin-120-gigavatlik-gunes-ve-ruzgar-enerjisi-hedefi-guvenlik-odakli-enerji-inovasyonunu-destekliyor/55524 | Haber metni | Senaryonun başlangıç noktası |
| Building Data Genome Project 2 (Miller ve ark.) | https://github.com/buds-lab/building-data-genome-project-2 | CC BY-SA 4.0 | Gerçek ölçümlü deneme profilleri (okul, ofis, 8 konut), 2017, `data/ornek/` |
| Huawei LUNA2000-215-2S10: 215 kWh, 108 kW, LFP | https://solar.huawei.com/za/products/LUNA2000-215-Series/specs/ | Üretici teknik verisi | Batarya modeli önerisi |
| Huawei LUNA2000-241-2S1: 241 kWh, 108 kW, LFP | https://solar.huawei.com/ae-en/products/LUNA2000-215-Series/specs/ | Üretici teknik verisi | Batarya modeli önerisi |
| Huawei LUNA2000-7/14/21-S1: dizi başına 10,5 kW, LFP | https://solar.huawei.com/tr/products/LUNA2000-7-14-21-S1/ | Üretici teknik verisi | Batarya modeli önerisi (küçük ölçek) |
| Archivo yazı tipi (Omnibus-Type) | https://fonts.google.com/specimen/Archivo | SIL Open Font License | Arayüz yazı tipi |

**Varsayımlar (ölçüm değildir):**
- Emisyon: fuel oil/nafta 650, atık ısı 0 gCO₂e/kWh (IPCC tablosunda yok).
- Fosil santral net verimi: doğal gaz/LNG %52, ithal kömür %39, taş kömürü %36, fuel oil/nafta %36, linyit ve asfaltit %33. Tipik değerlerdir; Türkiye santrallerinin ölçülmüş verimi değildir.
- "Yalnız fosil santraller" seçeneği: akşam açığı o saatlerin fosil karışımıyla kapanır (basit marjinal yaklaşım).
- Lisanssız güneş = tüketim − lisanslı üretim (dış ticaret dahil), 2021 sonrası. Ölçüm değil, tahmindir; emisyon faktörü 41 gCO₂e/kWh (çatı tipi PV).
- Tahmin modelinin yağış senaryoları: kurak yıl hidro ×0,8, yağışlı yıl hidro ×1,5 (2021–2026 gözlemlerinden yuvarlanmış).
- "Resmî 2035 hedefi" senaryosu: güneş + rüzgâr kurulu gücü 41,4 GW'tan (31.03.2026) 120 GW'a (31.12.2035) doğrusal artar; güneş/rüzgâr üretimi kurulu güçle orantılı ölçeklenir.
- Batarya: DoD %90, gidiş-dönüş verimi %90, ömür 15 yıl, yıllık kapasite kaybı %2 (kullanıcı değiştirebilir).
- Tarife ve batarya fiyatları.
- Örnek tüketim profili ve `data/ornek/ornek_okul_sentetik.csv` sentetiktir.
