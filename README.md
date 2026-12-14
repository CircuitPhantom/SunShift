<p align="center"><img src="assets/logo.png" alt="SunShift" width="420"></p>

# SunShift

**Canlı uygulama (kurulumsuz):** https://circuitphantom.github.io/SunShift/ · **Kod:** https://github.com/CircuitPhantom/SunShift

Okul, kampüs ve belediyeler için, güneş battıktan sonraki fosil pik saatlerine (17.00–21.00) göre batarya boyutlandıran karar destek aracı.

**Takım:** ATAK-1 · **Okul:** Ahmet Keleşoğlu Fen Lisesi · **Tematik alan:** TA-1 Temiz Enerji Dönüşümü

## Problem
Türkiye'de akşam saatlerinde fosil yakıtlı üretim öğleye göre artıyor. Ortalama fark 2018'de 0,2 GW iken 2025'te 6,0 GW oldu. Kurumlar kendi tüketimlerine uygun batarya boyutunu bilmiyor.

![Saatlik fosil üretim](docs/figures/fosil_profil.png)

## Çözüm
1. Kurum saatlik tüketimini CSV olarak yükler (veya örnek profili düzenler).
2. SunShift 17.00–21.00 enerjisinden batarya kapasitesi (kWh) ve gücü (kW) hesaplar.
3. Gerçek şebeke verisiyle CO₂e etkisini ve girilen fiyatlarla geri ödeme süresini gösterir.
4. **Batarya kurulmazsa ne olur?** Akşam açığını kapatan fosil santrallerin (doğal gaz, ithal kömür, linyit…) yıllık CO₂e salımını, yakılan yakıtın santralde ısı olarak kaybolan kısmını ve boşa giden güneş fazlasını bataryalı senaryoyla grafikte karşılaştırır.
5. **Maliyet ve kazanç:** Yatırım, ilk yıl kazancı, batarya ömrü ve yıllık kapasite kaybıyla birikimli kazanç, geri ödeme yılı ve ton CO₂e azaltmanın maliyeti. Sonuç özeti CSV olarak indirilebilir.
6. **Yapay zekâ tahmini:** Gerçek veri 16.10.2026'da bitiyor. Uygulama açılırken eğitilen bir makine öğrenmesi modeli (scikit-learn Ridge regresyon) 2026'nın kalanını ve 2027–2035'i saatlik olarak tahmin eder. Seçilebilen senaryolar: güneş ve rüzgâr büyümesi (bugünkü eğilim / resmî 2035 hedefi: 120 GW) ve yağış (kurak / normal / yağışlı). Kurumun bataryasız ve bataryalı yıllık CO₂e'si 2035'e kadar karşılaştırılır.
7. **Batarya modeli önerisi:** Hesaplanan kapasite ve güce uyan ticari ürünü ve adedini önerir (ör. "2 × Huawei LUNA2000-215-2S10"), fazla kapasiteyi ve o modelle gerçek yatırımı gösterir. Katalogda yalnızca teknik verisi üreticinin sayfasından doğrulanan ürünler var; örnektir, tavsiye değildir.
8. Batarya salımı artıracaksa bunu açıkça söyler.

Yazılımın nasıl çalıştığı tek sayfada: [docs/mimari.pdf](docs/mimari.pdf)

![SunShift nasıl çalışır](docs/figures/mimari.png)

Formül: `Kapasite = akşam enerjisi × karşılama oranı / (DoD × √verim)`

Deneme dosyaları (`data/ornek/`, ayrıntı: [data/ornek/README.md](data/ornek/README.md)):
- **Gerçek ölçüm** (Building Data Genome Project 2, ABD, 2017, CC BY-SA 4.0): `okul_gercek_bdg2.csv`, `teknoloji_ofisi_gercek_bdg2.csv`, `mahalle_gercek_bdg2.csv`
- **Sentetik** (gerçek ölçüm değildir): `ornek_okul_sentetik.csv`

CSV biçimi (saatlik):

```
timestamp,kwh
2026-03-02 17:00,42.5
```

Örnek (sentetik) okul, 2023 şebekesi, açığı fosil santraller kapatır, çatı GES fazlasıyla şarj:

![Bataryasız ve bataryalı karşılaştırma](docs/figures/bataryasiz_karsilastirma.png)

## Temel bulgular
1. **Akşam–öğle fosil farkı hızla büyüyor:** 2018'de 0,2 GW, 2023'te 2,5 GW, 2025'te 6,0 GW.
2. **Lisanssız çatı güneşi veride gizli:** Tüketim ile lisanslı üretim arasındaki fark, 2025'te öğlen 11,1 GW'a ulaşan bir güneş eğrisi. Bu hesaba katılınca 2021'den beri her ay öğle elektriği akşamdan temiz.
3. **Şebekeden şarj ancak 2025'te işe yaramaya başladı:** Ortalama karışımla 2023'te batarya kayıpları kazancı siliyordu (örnek okulda yılda +0,35 ton); 2025'te yılda 0,57 ton azaltıyor. Akşam açığını fosil santrallerin kapattığı varsayımında ise şebekeden şarj hâlâ salımı artırıyor. En güvenli kazanç, boşa gidecek güneş fazlasıyla şarjda.
4. **Model kör noktanın derinleşeceğini öngörüyor (projeksiyon, kesin sonuç değil):** Normal yağışlı bir yılda 2035'te öğle 103 (resmî hedefle 51), akşam 403 (resmî hedefle 331) gCO₂e/kWh. Bu bir tahmindir; yağış ve politika değişirse sonuç değişir.
5. **Maliyet:** Örnek okulda (134 kWh, 15.000 TL/kWh, 5 TL/kWh puant, 250 gün) yatırım 2,0 milyon TL, ilk yıl kazancı 142.500 TL. %2 yıllık kapasite kaybıyla 15 yılda kendini tam ödemiyor (−0,14 milyon TL); bu, ton CO₂e başına yaklaşık 600 TL maliyet demek.

Ayrıntı: [veri analizi](docs/analiz.md).

## Veri
[Veri Kaynakları Listesi](docs/veri_kaynaklari.md). Saatlik EPİAŞ verisi iki açık kaynaktan birleştirilir:
- 01.01.2018 – 15.11.2022: *Hourly energy data, Türkiye 2018-2023* (Ahmet Zamanis, Kaggle, CC BY-SA 4.0; adında 2023 geçse de saatlik veri 15.11.2022'de bitiyor)
- 16.11.2022 – 16.10.2026: Zenodo [10.5281/zenodo.25017402](https://zenodo.org/records/25017402) (CC BY 4.0)

Ortak dönemde (9.864 saat) iki kaynağın tüketim ve dış ticaret değerleri birebir aynı.

## Teknolojiler
Python, pandas, scikit-learn, Streamlit, Plotly, Matplotlib, pytest. Arayüz yazı tipi: Archivo (Google Fonts, SIL OFL).

## Kurulum
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Veri `data/raw/` klasöründe hazırdır. Sıfırdan indirmek için: `python scripts/download_data.py`

Test ve grafikler: `python -m pytest` · `python -m scripts.make_figures`

## Kurulumsuz kullanım (GitHub Pages)
Uygulama, [stlite](https://github.com/whitphx/stlite) sayesinde Python sunucusu olmadan, tamamen tarayıcıda çalışabilir. Depo kökündeki `index.html` bunu yapar.

1. Depoyu GitHub'a gönderin (depo herkese açık olmalı).
2. GitHub'da **Settings → Pages → Build and deployment → Source: Deploy from a branch**, dal: `main`, klasör: `/ (root)` seçip kaydedin.
3. Birkaç dakika sonra uygulama `https://<kullanıcı-adı>.github.io/<depo-adı>/` adresinde açılır.

İlk açılış, Python ve veri tarayıcıya indiği için 1–2 dakika sürebilir; bu sırada ekranda geçen süre ve hangi aşamada olunduğu gösterilir. `.nojekyll` dosyası silinmemeli; yoksa GitHub `sunshift/__init__.py` dosyasını yayınlamaz. Yeni bir `.py` veya veri dosyası eklenirse `index.html` içindeki `files` listesine de eklenmelidir.

Daha hızlı açılan alternatif: [Streamlit Community Cloud](https://share.streamlit.io) (ücretsiz). GitHub hesabıyla giriş yapıp depoyu ve `app.py` dosyasını seçmek yeterli.

## Ekran görüntüsü
Sentetik deneme dosyasıyla:

![SunShift ekranı](docs/figures/uygulama.png)

## Yapay zekâ kullanımı
- Google Gemini: proje fikri, problem cümlesi ve veri seti araştırması.
- Claude Code (Claude Sonnet 5.5): veri analizi, ilk sürümün kodu, testler ve belge taslakları.
- ChatGPT: logo tasarımı ve yarışma sunumu (PowerPoint/PDF).
- Claude Code (Claude Opus 5.5): kod incelemesi ve düzeltmeler, "batarya kurulmazsa" senaryosu, arayüz tasarımı, güncel veri araştırması, tahmin modeli, belgelerin güncellenmesi.
- Uygulamanın içindeki tahmin modeli bir dil modeli değildir: takımın verisiyle eğitilen scikit-learn Ridge regresyondur.

Ayrıntı: [YZ Kullanım Beyanı](docs/yz_kullanim_beyani.md), [Prompt Book](docs/prompt_book.md).

## Sınırlılıklar ve varsayımlar
- Lisanssız güneş doğrudan ölçülmez; tüketim ile lisanslı üretim farkından tahmin edilir. 2018–2020 tüketim serisi lisanssız üretimi içermediği için o yıllarda görünmez.
- Emisyon hesabı ortalama faktörlerle yapılır. "Yalnız fosil santraller" seçeneği, akşam açığının o saatin fosil karışımıyla kapandığını varsayan basit bir yaklaşımdır; gerçek marjinal santral analizi değildir.
- Santral verimleri (doğal gaz %52, ithal kömür %39, linyit %33) tipik değerlerdir, ölçüm değildir.
- Gerçek veri 16.10.2026'da bitiyor; sonrası tahmindir. Resmî hedef senaryosu, 120 GW'ın güneş/rüzgâr dağılımının bugünkü oranla aynı kalacağını varsayar; Akkuyu nükleer santrali ve yeni depolama yatırımları modelde yoktur. Öğlen fazlası (kısıntı/ihracat) modellenmez. Model yağışı, bayramları, ekonomik şokları ve yeni santral kararlarını bilemez. 2026'nın çok yağışlı geçmesi yüzünden sınamada 2026 akşam–öğle farkını 4,2 yerine 8,4 GW tahmin etti.
- Tarife ve batarya fiyatları kullanıcının girdiği varsayımlardır; varsayılanlar yalnızca örnektir. PV yatırımı, bakım, finansman ve ekipman değişimi maliyeti ile paranın zaman değeri (iskonto) hesaba katılmaz. Batarya yaşlanması, tasarrufu her yıl sabit oranda azaltan basit bir kapasite kaybıyla gösterilir.
- Kapasite, seçilen yüzdelikteki günün akşam enerjisine göre boyutlandırılır; saatlik doluluk (SoC) simülasyonu, inverter ve şarj gücü sınırları ile ekonomik açıdan en uygun kapasite hesabı yapılmaz. Güç (kW), akşamın en yüksek saatlik tüketimine göre verilir.
- 17.00–21.00 bütün mevsimler için sabit akşam aralığı kabul edilir; gün batımı mevsime göre kayar.
- Kömür türlerinin hepsine IPCC AR5'in tek kömür değeri (820 gCO₂e/kWh) uygulanır; linyitin gerçek salımı daha yüksek olabilir. Batarya üretiminin karbon ayak izi hesaba katılmaz.
- Tahminler varsayımlara bağlı projeksiyonlardır, güven aralığı verilmez; model doğruluğu yalnızca geçmiş dönem sınamasıyla (uygulamadaki "Model ne kadar doğru?" tablosu) gösterilir.
- Önerilen batarya modelleri, teknik verisi doğrulanabilen örnek ürünlerdir; ticari tavsiye veya tanıtım değildir.
- Tüketimi gündüze kaydırma (talep yönetimi) gibi bataryasız seçenekler karşılaştırılmaz.
- Örnek tüketim profili sentetiktir, gerçek ölçüm değildir.

## Lisans
Kod: MIT · Veri: CC BY-SA 4.0 (Kaggle, BDG2), CC BY 4.0 (Zenodo)
