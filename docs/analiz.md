<img src="../assets/logo.png" alt="SunShift" width="220">

# Veri analizi

## Veri kalitesi
- Birleşik veri: 77.055 saat (01.01.2018–16.10.2026), eksik veya tekrar eden saat yok, boş değer yok.
- İkinci veri (2020–2022): 26.304 ortak saatte tüketim, güneş, doğal gaz ve rüzgâr ana veriyle birebir aynı. Bağımsız kaynak değil; ikisi de EPİAŞ. Yalnızca doğrulama için kullanıldı (`python -m scripts.cross_check`).
- Güneşte çok küçük negatif değerler var (en düşük -1,7 MWh); düzeltilmedi.
- Üçüncü veri (Zenodo, 16.11.2022–16.10.2026, 34.335 saat): boşluk ve tekrar yok. Kaggle ile 9.864 ortak saatte tüketim ve dış ticaret birebir aynı; kaynak bazında üretimde küçük farklar var (doğal gaz ortalama 20 MWh). Uygulama 16.11.2022'den itibaren Zenodo verisini kullanır.

## Bulgu 1: Öğle → akşam fosil farkı büyüyor
| Yıl | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|
| Fark (GW) | 0,22 | 0,48 | 0,71 | 1,04 | 1,23 | 2,48 | 3,30 | 5,98 |

![](figures/aksam_farki.png)

## Bulgu 2: Lisanssız çatı güneşi veride gizli
Verideki "güneş" sütunu yalnızca lisanslı santralleri içeriyor (2023'te üretimin %1,2'si). Ama 2021'den beri **tüketim − lisanslı üretim** farkı gece sıfıra yakın, öğlen en yüksek: bu, lisanssız (çoğu çatı) güneş üretimi. Öğlen 12.00 ortalaması: 2023'te 5,6 GW, 2024'te 8,0 GW, 2025'te 11,1 GW. 2025'te 11.00–15.00 üretiminin %24'ü. 2018–2020'de tüketim serisi bu üretimi içermediği için fark görünmüyor.

## Bulgu 3: Şebekeden öğle şarjı ancak 2025'te salım azaltmaya başladı
**Düzeltme:** İlk analizde lisanssız güneş hesaba katılmamıştı ve "2023'ün her ayında öğle akşamdan kirli" sonucu çıkmıştı. Lisanssız güneş eklenince durum tersine dönüyor: 2021'den beri her ay öğle daha temiz.

| Yıl | Akşam / öğle (ortalama karışım) | Şebekeden şarj, örnek okul | Akşam / öğle (yalnız fosil) | Şebekeden şarj |
|---|---|---|---|---|
| 2023 | 414 / 384 | +0,35 ton/yıl (artış) | 685 / 700 | +2,6 ton/yıl |
| 2024 | 389 / 355 | +0,14 ton/yıl (artış) | 692 / 712 | +2,8 ton/yıl |
| 2025 | 402 / 344 | −0,57 ton/yıl (azalma) | 672 / 705 | +3,2 ton/yıl |

Öğle daha temiz olsa da %10 batarya kaybı 2023 ve 2024'te farkı siliyor; 2025'te fark kaybı aşıyor. Açığı yalnız fosil santrallerin kapattığı varsayımında öğlenin fosil karışımı (kömür payı yüksek) hâlâ daha kirli.

![](figures/karbon_yogunlugu.png)

*Grafik ortalama karışımla, lisanssız güneş dahil.*

**Sonuç:** Batarya, aksi halde kullanılmayacak güneş fazlasıyla şarj edildiğinde salım azaltır. Fazla elektrik şebekeye verilebiliyorsa bu kazanç geçerli değildir; uygulamadaki "boşa gidecek GES fazlası" seçeneği yalnızca o durum içindir.

**Belirsizlik:** Ortalama faktör, talep değişince hangi santralin devreye gireceğini (marjinal etki) göstermez.

## Bulgu 4: Batarya kurulmazsa akşam açığı fosil yakıtla kapanıyor
2023'te 17.00–21.00 üretiminin %59'u fosil. Bu saatlerde fosil üretimin karışımı: doğal gaz %41, ithal kömür %36, linyit %20, diğer %3; ortalama 685 gCO₂e/kWh.

Örnek (sentetik) okul profiliyle (akşam 114 kWh/gün, 250 gün, çatı GES fazlasıyla şarj, açığı fosil santraller kapatır):

| | Bataryasız | SunShift bataryasıyla |
|---|---|---|
| Fosil santralde üretilen elektrik | 28,5 MWh | 0 |
| Yakılan yakıtın enerjisi | 68,5 MWh | 0 |
| Santralde ısı olarak kaybolan | 40,0 MWh | 0 |
| Boşa giden güneş fazlası | 31,7 MWh | 0 |
| Batarya kaybı | 0 | 3,2 MWh |
| CO₂e | 19,5 ton | 1,3 ton (panellerin yaşam döngüsü) |

![](figures/bataryasiz_karsilastirma.png)

Fosil santral elektriğinin yarısından fazlası yakıtta kalır ve ısı olarak kaybolur; batarya ise yalnızca %10 kayıpla çalışır. Şebekeden şarjda bu tablo tersine döner (Bulgu 3).

**Varsayım:** Santral verimleri tipik değerlerdir. Ayrıntı: [veri_kaynaklari.md](veri_kaynaklari.md).

## Bulgu 5: Yapay zekâ tahmini (2026 sonu – 2030)
**Model:** scikit-learn Ridge regresyon, 2021–2026 arası yaklaşık 50.000 saatlik veriyle eğitilir (`sunshift/forecast.py`). Tüketim, güneş ve rüzgâr saat × mevsim × trend özellikleriyle; hidro, jeotermal ve dış ticaret trendsiz mevsimsel modelle tahmin edilir. Fosil üretim = tüketim − fosil dışı üretim − dış ticaret; yakıtlara son 12 ayın (ay, saat) paylarıyla bölünür.

**Sınama:** 2025 öncesiyle eğitilip 2025 ve 2026 (Ocak–16 Ekim) tahmin edildi. Naif yöntem: aynı saatin 52 hafta önceki değeri.

| Saatlik hata (ortalamaya göre %) | Model | Naif |
|---|---|---|
| Tüketim | 6,3 | 5,6 |
| Fosil üretim | 19,4 | 24,8 |
| Lisanssız güneş | 26,4 | 26,9 |
| Rüzgâr | 43,2 | 55,1 |

| Akşam−öğle fosil farkı (GW) | Gerçek | Model | Naif |
|---|---|---|---|
| 2025 | 6,0 | 6,6 | 3,3 |
| 2026 (Ocak–Ekim) | 4,2 | 8,4 | 6,1 |

Model fosil üretimde naif yöntemden iyi, tüketimde biraz kötü (bayramları bilmiyor). 2026'daki büyük sapmanın nedeni yağış: barajlı hidro 2026'nın ilk dokuz ayında ortalama 9,8 GW, önceki yıllarda 5–7 GW. Yağış önceden bilinemediği için uygulamada yağış senaryosu seçilir.

**Tahmin (normal yağış), 2035'e kadar iki büyüme senaryosu:**

| | 2030 fark (GW) | 2035 fark (GW) | 2035 öğle / akşam (gCO₂e/kWh) |
|---|---|---|---|
| Bugünkü eğilim sürerse | 17,4 | 26,3 | 103 / 403 |
| Resmî 2035 hedefi (120 GW güneş + rüzgâr) | 18,5 | 24,2 | 51 / 331 |

Resmî hedef senaryosunda rüzgâr da büyüdüğü için akşam da temizleniyor. Yani çatı güneşi büyüdükçe akşam kör noktası derinleşiyor ve öğle fazlasını akşama taşıyan bataryanın değeri artıyor.

**Sınır:** Doğrusal trend 9 yıl ileriye taşınıyor; "yalnız fosil" varsayımı öğlen fosil üretimi sıfıra yaklaşınca (2030 sonrası) karamsar kalır; yeni santral, depolama yatırımı ve politika değişikliklerini bilmez. Sonuçlar "eğilim sürerse" diye okunmalıdır.

## Bulgu 6: Maliyet
Örnek okulda (134 kWh, 15.000 TL/kWh kurulum dahil, 5 TL/kWh puant, yılda 250 gün, çatı güneşiyle şarj) yatırım 2,0 milyon TL, ilk yıl kazancı 142.500 TL. Basit geri ödeme 14 yıl; %2 yıllık kapasite kaybı eklenince 15 yıllık ömürde yatırımın 0,14 milyon TL'si geri dönmüyor. Bu, azaltılan her ton CO₂e için yaklaşık 600 TL demek. Batarya fiyatı düştükçe veya puant tarifesi yükseldikçe sonuç kazanca döner. Tüm fiyatlar örnektir.
