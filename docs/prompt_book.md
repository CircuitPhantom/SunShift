<img src="../assets/logo.png" alt="SunShift" width="220">

# Prompt Book

Projede kullanılan önemli promptlar, kullanıldıkları sırayla. Promptlar yazım hataları düzeltilerek, anlamı değiştirilmeden aktarılmıştır. Her kayıtta araç, amaç, prompt, çıktı özeti ve çıktının nasıl doğrulandığı ya da neden değiştirildiği yazılıdır.

| # | Araç | Konu |
|---|---|---|
| 1 | Google Gemini | Fikir araştırması |
| 2 | Google Gemini | Problem cümlesi ve veri kaynakları |
| 3 | Claude Code (Sonnet 5.5) | Veri analizi ve ilk sürüm |
| 4 | Claude Code (Sonnet 5.5) | Yapılanların özeti |
| 5 | Claude Code (Sonnet 5.5) | Türkçe açıklama |
| 6 | Claude Code (Sonnet 5.5) | Deneme CSV'si ve kullanım kılavuzu |
| 7 | Claude Code (Sonnet 5.5) | Prompt Book ve commit öncesi kontrol |
| 8 | Claude Code (Opus 5.5) | İnceleme, "batarya kurulmazsa" senaryosu, tasarım |
| 9 | Claude Code (Opus 5.5) | Güncel veri ve yapay zekâ tahmin modeli |
| 10 | Claude Code (Opus 5.5) | Maliyet, yeni menü, 2035'e uzatma |
| 11 | Claude Code (Opus 5.5) | Deneme için gerçek tüketim verisi |
| 12 | Claude Code (Opus 5.5) | GitHub Pages ve batarya modeli önerisi |
| 13 | Claude Code (Opus 5.5) | Tahmin yönteminin açıklaması, logo |
| 14 | Claude Code (Opus 5.5) | Başka bir YZ incelemesinin kontrolü ve teslim hazırlığı |
| 15 | ChatGPT (görsel üretimi) | Logo tasarımı |
| 16 | ChatGPT | Yarışma sunumunun hazırlanması ve güncellenmesi |
| 17 | Claude Code (Opus 5.5) | Yükleme ekranı ve batarya çizimleri |
| 18 | Claude Code (Opus 5.5) | Yazılımın nasıl çalıştığını gösteren tek sayfa (PDF) |

## 1. Fikir araştırması
- **Araç:** Google Gemini (ek olarak şartname PDF'i ve hackathon MCP dosyası verildi)
- **Amaç:** Temiz Enerji Dönüşümü alanında özgün bir problem bulmak
- **Prompt:**

> COP31 hackathonuna katılıyorum. Tematik alan olarak Temiz Enerji Dönüşümü'nü seçeceğiz. Bize özgün bir problem lazım; fikirlerini alabilir miyiz?

- **Çıktı özeti:** Dört problem önerisi: yük kaydırma, mikro-depolama boyutlandırma (ördek eğrisi), enerji yoksulluğu için ortak güneş, karbon farkındalığı. Beş saatlik yol haritası.
- **Doğrulama / değişiklik:** Takım ikinci öneriyi (mikro-depolama boyutlandırma) seçti.

## 2. Problem cümlesi ve veri kaynakları
- **Araç:** Google Gemini (ek olarak şartname PDF'i ve hackathon MCP dosyası verildi)
- **Amaç:** Seçilen problemi ayrıntılandırmak, resmî cümleyi yazmak, güvenilir veri bulmak
- **Prompt:**

> Bu sorunu daha detaylı açıklayalım, problem cümlesini resmîleştirelim ve bu konuda güvenilir kaynaklardan veri seti bulabiliyorsan onları göster.

- **Çıktı özeti:** Teknik analiz, resmî problem cümlesi, hedef kullanıcı, üç kullanıcı hikâyesi ve açık veri tablosu (Kaggle, EPİAŞ, Ember).
- **Doğrulama / değişiklik:** Problem cümlesi kullanıldı; Kaggle'ın iki veri seti indirildi. Gemini'nin "akşam karbon yoğunluğu öğleye göre belirgin yükselir" ifadesi sonraki veri analizinde doğrulanmadı: ortalama faktörlerle 2023'te öğle yoğunluğu her ay akşamdan yüksek.

## 3. Proje analizi ve ilk sürüm
- **Araç:** Claude Code (Claude Sonnet 5.5) + hackathon MCP sunucusu
- **Amaç:** MCP bağlantısını denemek, veriyi analiz etmek, projeyi GitHub'a hazırlamak
- **Prompt:**

> Test the MCP connection for the hackathon. The rules and other things you need are in this directory. The project idea is an app that calculates the needed battery capacity for the duck curve problem, which creates a need for fossil fuels in the evening. There are datasets for electricity demand and usage from Kaggle in the "datasets" file. Create the needed files too (e.g. prompt book). The problem sentence is: "Türkiye elektrik şebekesinde güneş enerjisi üretiminin gün batımıyla sona erip akşam saatlerinde tüketimin zirveye ulaştığı 17.00–21.00 zaman diliminde ('Yenilenebilir Kör Nokta'), artan talep büyük ölçüde yüksek emisyonlu fosil yakıt santralleriyle karşılanmaktadır. Okullar, kamu kampüsleri ve yerel yönetimler ise kendi saatlik tüketim profilleri ile şebekenin yenilenebilir enerji açığını eşleştiren veri temelli bir karar destek aracına sahip olmadıkları için, bu fosil pik saatlerini dengeleyecek mikro-depolama (batarya) kapasitesini doğru boyutlandıramamakta; bu durum hem önlenebilir karbon salımına hem de verimsiz yatırım maliyetlerine yol açmaktadır." First analyze the data and the overall project. You may create a new folder for the main project and make it ready for GitHub. The project name is SunShift.

- **Çıktı özeti:** Veri analizi, Streamlit uygulaması, testler, grafikler, belge taslakları.
- **Doğrulama / değişiklik:** İki veri seti 26.304 ortak saatte karşılaştırıldı; otomatik testler geçti. Verinin "tüketim akşam zirve yapar" iddiasını her ay desteklemediği ve şebekeden şarjın salımı artırdığı bulundu.

## 4. Özet
- **Araç:** Claude Code (Claude Sonnet 5.5)
- **Amaç:** Yapılan işi kontrol etmek
- **Prompt:**

> Summarize what you did.

- **Çıktı özeti:** Yapılanlar, bulgular ve takıma kalan işler.
- **Doğrulama / değişiklik:** Özetteki eksikler (Görev Kartı, boş alanlar, teslim saati) takip listesine alındı.

## 5. Türkçe açıklama
- **Araç:** Claude Code (Claude Sonnet 5.5)
- **Amaç:** Çözümü ve demoyu takımın anlaması
- **Prompt:**

> Yaptığın her şeyi Türkçe olarak açıkla; yaptığın demonun nasıl çalıştığını ve ne işe yaradığını anlat.

- **Çıktı özeti:** Kapasite formülü, örnek hesap, şebeke ve güneş şarjı senaryoları, sunum uyarıları.
- **Doğrulama / değişiklik:** Örnek hesap: 114 kWh / (0,9 × √0,9) ≈ 134 kWh, uygulama çıktısıyla aynı.

## 6. Deneme CSV'si ve kullanım kılavuzu
- **Araç:** Claude Code (Claude Sonnet 5.5)
- **Amaç:** Dosya yükleme özelliğini denemek
- **Prompt:**

> Denemek için yükleyebileceğim bir CSV dosyası oluşturur musun? Ayrıca uygulamanın nasıl kullanıldığını ayrıntılı anlat.

- **Çıktı özeti:** 56 günlük sentetik okul verisi ve adım adım kullanım anlatımı.
- **Doğrulama / değişiklik:** Deneme sırasında hata bulundu: batarya her gün tam boşalıyor sayılıyordu. Günlük gerçek tüketime göre hesaplanacak şekilde düzeltildi ve test eklendi.

## 7. Prompt Book ve commit öncesi kontrol
- **Araç:** Claude Code (Claude Sonnet 5.5)
- **Amaç:** Belgeleri tamamlamak ve depoyu ilk commit'e hazırlamak
- **Prompt:**

> Bu sohbetteki promptları da Prompt Book'a ekle. [Gemini paylaşım bağlantısı] Görebiliyorsan bu sohbetteki promptları da yazım hatalarını vs. düzelterek Claude promptlarından önceye ekle; göremiyorsan söyle. Projedeki dosyaları tekrar kontrol edip initial commit öncesi yapılması veya düzenlenmesi gereken şeyleri yap veya söyle.

- **Çıktı özeti:** Prompt Book güncellendi, dosyalar gözden geçirildi.
- **Doğrulama / değişiklik:** Gemini sohbeti oturum açmamış tarayıcıda görüntülenip promptlar oradan alındı.

## 8. Proje incelemesi, "batarya kurulmazsa" senaryosu ve tasarım
- **Araç:** Claude Code (Claude Opus 5.5) + hackathon MCP sunucusu
- **Amaç:** Kodu gözden geçirip düzeltmek, bataryasız senaryonun kaybını göstermek, arayüzü yeniden tasarlamak, belgeleri güncellemek
- **Prompt:**

> Projeyi analiz et. Detaylı şekilde anlat. Düzeltilebilecek yerleri düzelt, frontend design skill'lerini kullanarak tasarımı elden geçir. Eklenecek özellikler: Eğer hesaplanan sistem kullanılmazsa verimlilik/enerji kaybını ve bu açığı kapatmak için kullanılacak fosil yakıtların karbondioksit salınımını göster ve bunu güzel bir grafikle karşılaştır. Prompt Book ve benzeri şeyleri de düzenle.

- **Çıktı özeti:**
  - Yeni `sunshift/impact.py`: bataryasız ve bataryalı senaryoları yakıt türüne göre CO₂e, fosil elektrik, yakılan yakıt, santral ısı kaybı, boşa giden güneş ve batarya kaybı olarak karşılaştırır.
  - Kenar çubuğuna "Akşam açığını hangi santraller kapatıyor?" seçeneği eklendi (yalnız fosil / ortalama karışım).
  - Yükleme doğrulaması `read_load` fonksiyonuna taşındı: eksik sütun mesajı, tekrarlanan saatler, 15 dakikalık veriyi saatliğe çevirme.
  - Arayüz yeniden tasarlandı: 24 saatlik fosil üretim şeridi, kurum tüketim grafiği, iki karşılaştırma grafiği ve tablo görünümü, Türkçe sayı biçimi (12.345,6).
  - Sunum için `docs/figures/bataryasiz_karsilastirma.png` grafiği eklendi.
- **Doğrulama / değişiklik:**
  - 3 yeni test eklendi, 10 testin tamamı geçti. Bir test, iki senaryo arasındaki CO₂e farkının eski `daily_co2_saving_kg` hesabıyla birebir aynı olduğunu kontrol ediyor.
  - Grafik renkleri renk körlüğü ve kontrast için doğrulayıcı betikle kontrol edildi. Kontrastı düşük renkler için tablo görünümü ve değer etiketleri eklendi.
  - Uygulama masaüstü ve mobil genişlikte ekran görüntüsüyle kontrol edildi; saat şeridinin kayması ve kesilen eksen etiketleri bu sırada düzeltildi.
  - Santral verimleri ölçüm değil, tipik değer olduğu için uygulamada ve belgelerde "varsayım" diye etiketlendi.
  - "Yalnız fosil" seçeneğinde de öğle fosil karışımı (699 gCO₂e/kWh) akşamdan (685) kirli çıktı; yani "şebekeden şarj salımı artırır" bulgusu bu yaklaşımla da değişmiyor.

## 9. Güncel veri ve yapay zekâ tahmin modeli
- **Araç:** Claude Code (Claude Opus 5.5) + web araması + hackathon MCP sunucusu
- **Amaç:** Uygulamaya, veri setleriyle bu yılı ve gelecek yılları tahmin eden bir model eklemek
- **Prompt:**

> Projeye yapay zekâ modeli entegrasyonu yapacağız. Uygulamada çalışan bir model, veri setlerini kullanarak gelecek ve şimdiki yılların verilerini de tahmin edebilmeli. Gerekli veri setleri varsa indir veya benden iste; uygun model varsa internetten de alabiliriz, önce araştır.

- **Çıktı özeti:**
  - Araştırma: Kaggle'da 2024 sonrası saatlik veri bulunamadı. Zenodo'da EPİAŞ kaynaklı, CC BY 4.0 lisanslı, 16.11.2022–16.10.2026 saatlik veri bulundu ve indirildi. Hazır modeller (Chronos-Bolt, TimesFM) incelendi; kısa ufuklu oldukları ve PyTorch gerektirdikleri için kendi eğittiğimiz model seçildi.
  - `sunshift/forecast.py`: scikit-learn Ridge regresyon; tüketim, güneş, rüzgâr ve hidro ayrı ayrı tahmin edilir, fosil üretim kalan açık olarak bulunur. Uygulamada 2026'nın kalanı ve 2027–2030 seçilebilir; yağış senaryosu eklendi.
  - Veri birleştirilirken lisanssız çatı güneşi (tüketim − lisanslı üretim) keşfedildi ve emisyon hesabına eklendi.
- **Doğrulama / değişiklik:**
  - Zenodo dosyasının MD5 değeri sayfadakiyle karşılaştırıldı. Paketteki betikler çalıştırılmadı, yalnızca veri dosyası okundu.
  - İki kaynak 9.864 ortak saatte karşılaştırıldı: tüketim ve dış ticaret birebir aynı.
  - Model 2025 öncesiyle eğitilip 2025–2026 tahmin edildi: fosil üretimde hata %19,4 (naif yöntem %24,8). 2026'da yağış yüzünden büyük sapma oldu; bu, uygulamada ve analizde açıkça yazıldı ve yağış senaryosu seçeneği bu yüzden eklendi.
  - **Önceki bulgu düzeltildi:** Lisanssız güneş eklenince "öğle elektriği akşamdan kirli" sonucu tersine döndü. Şebekeden şarjın salımı ancak 2025'te azalttığı görüldü; README, analiz ve sunum taslağı buna göre değiştirildi.
  - 2 yeni test eklendi (tahminde arz = talep, model naif yöntemden iyi), 12 testin tamamı geçti.

## 10. Maliyet ve kazanç, yeni menü, tahmini 2035'e uzatma
- **Araç:** Claude Code (Claude Opus 5.5) + web araması
- **Amaç:** Eksikleri tamamlamak, menüyü anlaşılır yapmak, tahmini uzatmak, maliyet kazancını ve bataryalı karşılaştırmayı göstermek
- **Prompt:**

> Önemli olduğunu düşündüğün eksiklikleri ve yeni özellikleri ekle. Sol menüyü daha kullanışlı bir tasarımla değiştir ve uygulamadaki bütün seçenekleri daha anlaşılır yap. Tahmin edilen yılları uzatabilirsen birkaç yıl daha uzat, gerekirse ekstra güvenilir veri kullan. Bir de hesaplanan maliyet nerede yazıyor? Uygulamaya maliyet kazancını da ekle ve "Önümüzdeki yıllar: yapay zekâ tahmini" kısmındaki grafiklerde bataryalı hâli de karşılaştır.

- **Çıktı özeti:**
  - Önceki sürümde maliyet yalnızca geri ödeme süresi olarak vardı; toplam yatırım ve kazanç yazmıyordu. Yeni "Maliyet ve kazanç" bölümü: yatırım, ilk yıl kazancı, birikimli kazanç grafiği (batarya ömrü ve yıllık kapasite kaybı dahil), geri ödeme yılı, ton CO₂e azaltmanın maliyeti, sonuç özetini CSV indirme.
  - Sol menü dört soruya bölündü (Hangi dönem? / Batarya / Fiyatlar / Hesap yöntemi). Az seçenekli sorular düğme grubu oldu, teknik ayarlar açılır bölüme taşındı, her seçeneğe sade açıklama eklendi. Şebekeden şarj seçilmezse gündüz fiyatı sorulmuyor.
  - Tahmin 2035'e uzatıldı. Ek güvenilir veri olarak Enerji Bakanlığı'nın 2035 hedefi (120 GW güneş + rüzgâr) ve Mart 2026 kurulu gücü (AA) kullanıldı; "Resmî 2035 hedefi" senaryosu eklendi.
  - Tahmin bölümüne bataryalı karşılaştırma eklendi: akşamın her kWh'inin karbonu bataryalı ve bataryasız, kurumun yıllık CO₂e'si yan yana çubuklarla 2018–2035.
  - Örnek CSV indirme düğmesi eklendi.
- **Doğrulama / değişiklik:**
  - 2 yeni test eklendi (nakit akışı, resmî hedef senaryosunda daha fazla yenilenebilir ve daha az fosil), 14 testin tamamı geçti.
  - Uygulama farklı yıl ve senaryolarla tarayıcıda açılıp ekran görüntüsüyle kontrol edildi; kesilen metrik değerleri ve üst üste binen etiketler düzeltildi.
  - Kontrol sırasında bir yöntem sınırı fark edildi: "yalnız fosil" varsayımı, öğlen fosil üretimi sıfıra yaklaşınca karamsar kalıyor. Bu, uygulamada grafiğin altına ve analize yazıldı.
  - 120 GW'ın güneş/rüzgâr dağılımı resmî kaynakta bulunamadı; bugünkü oranın süreceği varsayıldı ve belgelere yazıldı.

## 11. Deneme için gerçek tüketim verisi
- **Araç:** Claude Code (Claude Opus 5.5)
- **Amaç:** Uygulamayı bir teknoloji şirketi, bir okul ve bir mahalle verisiyle denemek
- **Prompt:**

> Uygulamada kullanılmaya hazır gerçek veriler (veya gerçeğe yakın suni veriler) bul. Bunlar bir teknoloji şirketi, okul ve mahalle olsun. Onlar üzerinden test edeceğim.

- **Çıktı özeti:** Building Data Genome Project 2'den (CC BY-SA 4.0, 1.600'den fazla binanın gerçek saatlik sayaç verisi) 2017 yılı için üç profil üretildi: K-12 okul, gece-gündüz sabit yüklü bir ofis (teknoloji ofisi yerine) ve 8 konut binasının toplamı (mahalle). Yeniden üretme betiği: `scripts/make_test_profiles.py`.
- **Doğrulama / değişiklik:** Binalar eksik saat oranı (%1'in altında), sıfır kayıt ve gün içi desene göre seçildi. Üç dosya uygulamanın fonksiyonlarıyla ve tarayıcıda yüklenerek denendi. Veri setinde "teknoloji şirketi" etiketi olmadığı için ofis binası seçildi ve bu belgelere yazıldı. Binaların ABD'de olduğu, Türkiye'den farklı iklim ve alışkanlıklar içerdiği `data/ornek/README.md` dosyasında belirtildi.

## 12. GitHub Pages ile kurulumsuz yayın ve batarya modeli önerisi
- **Araç:** Claude Code (Claude Opus 5.5) + web araması
- **Amaç:** Uygulamayı indirmeden kullanılabilir yapmak; kapasitenin yanında doğrudan ürün modeli önermek
- **Prompt:**

> Uygulamayı GitHub Pages ile indirmesiz canlıya çekebilir miyiz? Ayrıca batarya özelliklerinin yanında bir de doğrudan batarya modeli önermesini sağlayabilir miyiz?

- **Çıktı özeti:**
  - GitHub Pages yalnızca statik dosya sunar; Streamlit ise Python sunucusu ister. Çözüm olarak stlite (Streamlit'i tarayıcıda Pyodide/WebAssembly ile çalıştırır) kullanıldı: kökte `index.html` ve `.nojekyll`.
  - Tarayıcıda yavaş açıldığı görülünce model eğitimi hızlandırıldı: aynı özellikleri kullanan hedefler tek çok çıktılı Ridge modelinde eğitiliyor (sonuçlar birebir aynı).
  - `sunshift/catalog.py`: kapasite ve güce uyan ürün ve adet önerisi, fazla kapasite yüzdesi ve o modelle gerçek yatırım.
- **Doğrulama / değişiklik:**
  - Ürün verileri üretici sayfalarından doğrulandı (Huawei LUNA2000-215 / 241 / S1). Tesla'nın sitesi otomatik erişime kapalı olduğu, Pomega'nın kW değerleri resmî kaynakta bulunamadığı için bu ürünler kataloğa alınmadı.
  - Öneri testi: 5 farklı boyutta önerilen ürün hem kapasiteyi hem gücü karşılıyor; 15 testin tamamı geçti.
  - stlite sürümü yerel statik sunucuyla, GitHub Pages'in yaptığı gibi denendi.

## 13. Tahmin yönteminin açıklaması ve logo
- **Araç:** Claude Code (Claude Opus 5.5)
- **Prompt:**

> Şu an gelecek tahminleri tam olarak nasıl yapılıyor onu açıkla ve EPİAŞ API nerede kullanılıyor? Logomuzu projenin en üst klasörüne koydum, onu kullan.

- **Çıktı özeti:** Ridge regresyon tahmin yöntemi adım adım anlatıldı. EPİAŞ API'sinin canlı olarak kullanılmadığı açıkça belirtildi: veri, EPİAŞ Şeffaflık Platformu'ndan alınmış hazır veri setleri (Kaggle, Zenodo) üzerinden geliyor. Takımın logosu saydam arka planlı PNG'ye çevrilip uygulamanın girişine, sekme simgesine, GitHub Pages yükleme ekranına ve README'ye eklendi.
- **Doğrulama:** Uygulamanın ekran görüntüsü alınarak logo kontrol edildi; 15 testin tamamı geçti.

## 14. Başka bir yapay zekâ incelemesinin kontrolü ve teslim hazırlığı
- **Araç:** Claude Code (Claude Opus 5.5) + Hackathon MCP sunucusu
- **Prompt:**

> README'deki gelecek kısmını kaldıralım. Projenin son hali için uygun hale getirmeye başla. Logoyu README gibi yerlerde de kullan. Her şeyi kontrol et ve yarışma kurallarını tekrar oku. İnceleme dosyasına tekrar bak.

- **Çıktı özeti:** Teslim, değerlendirme, yapay zekâ ve davranış kuralları yeniden okundu. Başka bir yapay zekânın 25 maddelik incelemesi kodla tek tek karşılaştırıldı:
  - *Yanlış bulunan:* "Bataryanın güç sınırı dikkate alınmıyor": güç (kW) en yüksek akşam saatinden hesaplanıp gösteriliyor. "Tahminler kesin sonuç gibi sunuluyor": README ve uygulamada tahmin olarak işaretli; ifade "projeksiyon" olarak güçlendirildi.
  - *Doğru ama zaten belgelenmiş:* lisanssız güneşin tahmini olması, ortalama/marjinal ayrımı (uygulamada iki yöntem de seçilebilir), Akkuyu'nun modelde olmaması.
  - *Doğru, süre nedeniyle sınırlılık olarak eklendi:* sabit 17–21 aralığı, kömür türleri için tek IPCC değeri, saatlik doluluk simülasyonu ve inverter sınırı yok, iskonto/bakım/finansman yok, batarya üretim ayak izi yok, güven aralığı yok, talep kaydırma alternatifi yok.
  - *Belge tutarsızlığı:* Kaggle veri setinin adında 2023 geçmesine rağmen verinin 15.11.2022'de bittiği README'de açıkça yazıldı. README'deki "Gelecek" maddesi kaldırıldı. `requirements.txt` Streamlit alt sürümü, kullanılan özelliklere göre 1.50'ye yükseltildi.
  - Logo; README, tüm belgeler ve uygulama ekran görüntüsüne eklendi.
- **Doğrulama:** Her madde kaynak koddaki ilgili fonksiyonla karşılaştırıldı; 15 testin tamamı geçti, uygulama ekran görüntüsüyle kontrol edildi.

## 15. Logo tasarımı
*15 ve 16. kayıtlar ChatGPT ile yürütülen çalışmaları belgeler. Kullanıcının birden fazla mesajdaki talepleri konu bazında, yazım hataları düzeltilerek birleştirilmiştir; tek bir mesajın kelimesi kelimesine dökümü veya görsel üretim aracına iletilen teknik komutun birebir kaydı değildir.*

- **Araç:** ChatGPT (görsel üretimi)
- **Amaç:** SunShift'in gündüz üretilen güneş enerjisini akşam saatlerine taşıma fikrini yansıtan, sade ve modern bir görsel kimlik oluşturmak.
- **Prompt (kullanıcı talebi):**

> Bana SunShift projemiz için bir logo yap. Marka adı SunShift. Brandmark'taki modern ve sade logo örneklerinden ilham alabilirsin (https://chat.brandmark.io/generate). Logoda batarya ve güneş olsun. Modern, basit ve minimalist bir tasarım olsun.

- **Çıktı özeti:** Batarya çerçevesinin içine yerleştirilmiş sarı güneş simgesi ve koyu lacivert SunShift yazısından oluşan bir logo hazırlandı. Logo, sunumun kapak sayfasına yerleştirildi. Daha sonra Claude Code ile arka planı saydam yapılıp uygulamaya, README'ye ve belgelere eklendi (13. kayıt).
- **Doğrulama / değişiklik:** Logonun güneş ve batarya kavramlarını birlikte temsil etmesi, yazının okunabilirliği ve sunum kapağıyla görsel uyumu gözden geçirildi. Marka tescili veya benzer marka araştırması yapılmadı. Brandmark bağlantısı tasarım referansı olarak kullanıcı tarafından verildi; logo Brandmark aracında üretilmiş olarak gösterilmemelidir.

## 16. Yarışma sunumunun hazırlanması ve güncellenmesi
- **Araç:** ChatGPT (proje içeriğinin özetlenmesi, görsel üretimi, PowerPoint ve PDF sunum hazırlanması)
- **Amaç:** SunShift'in problem tanımını, hedef kitlesini, çözümünü, amacını ve veri temelli yerel uygulanabilirliğini jüriye üç dakikada anlaşılır biçimde sunmak.
- **Prompt (birleştirilmiş kullanıcı talepleri):**

> SunShift projemiz için bir yarışma sunumu hazırla. Takım adımız ATAK-1, okulumuz Ahmet Keleşoğlu Fen Lisesi. Projenin problem tanımını, çözümünü, hedef kitlesini, kullandığımız veri setlerini ve bulgularını dikkatle incele. GitHub deposundaki güncel bilgileri ve canlı uygulamayı esas al:
> - https://github.com/CircuitPhantom/SunShift
> - https://circuitphantom.github.io/SunShift/
>
> Türkçe karakterleri doğru kullan. PowerPoint tasarımında kayma veya metin taşması olmamasına dikkat et. Güneş enerjisi ve batarya temalı, modern, koyu yeşil-gri ve sarı renklerin kullanıldığı referans sunumdan ilham alınmış özgün bir tasarım oluştur. Gereksiz içerik ekleme; proje hakkında en önemli bilgileri açıklayan, anlaşılır ve akıcı bir sunum hazırla. Toplam süre üç dakika olsun.
>
> Son düzenlemede beş slayt kullan:
> 1. Kapak aynı kalsın.
> 2. Problem: Türkiye'de 17.00–21.00 arasındaki Yenilenebilir Kör Nokta, akşam fosil enerji ihtiyacı ve kurumların doğru batarya kapasitesini belirleyememesi. Bunun karbon salımı ve yatırım maliyeti üzerindeki etkisini açıkla.
> 3. Hedef kitle ve çözüm: Okullar, kampüsler ve yerel yönetimler için SunShift'in çalışma biçimi.
> 4. Projenin amacı: Önlenebilir karbon salımını ve verimsiz batarya yatırımlarını azaltmak.
> 5. Veriler ve yerel uygulanabilirlik: Veri kaynakları, tahmin modeli, örnek senaryo ve pilot hedefi.
>
> Sunum projenin güncel hâlini yansıtsın ve üç dakikalık anlatıma uygun olsun.

- **Çıktı özeti:**
  - Önceki sunum taslakları geri bildirimlerle güncellendi; son sürüm beş slayta indirildi, kapak tasarımı korundu.
  - SunShift logosu, "Güneş batar, enerjisi kalır" sloganı, ATAK-1 ve okul bilgileri kapakta yer aldı.
  - Ördek eğrisi, 2018–2025 fosil üretim karşılaştırmasıyla açıklandı.
  - Saatlik tüketim verisinden kapasite (kWh) ve güç (kW) hesaplama, ticari ürün eşleştirmesi, şarj ve maliyet senaryoları özetlendi.
  - EPİAŞ kaynaklı 77.055 saatlik veri, Kaggle ve Zenodo kaynakları, Ridge regresyon ile 2035'e kadar tahmin ve yerel pilot hedefi belirtildi.
  - Örnek okul senaryosunda yıllık CO₂e salımı karşılaştırması (19,5 ton ve 1,3 ton) ile yaklaşık 2 milyon TL yatırım örneği gösterildi.
  - Düzenlenebilir PowerPoint ve PDF hazırlandı; PowerPoint konuşmacı notlarındaki planlanan süreler toplam 180 saniyedir.
- **Doğrulama / değişiklik:**
  - GitHub deposunun o sırada kullanılan sürümü (2cf1622) ve yayınlanan uygulamanın `index.html` ile `app.py` dosyaları karşılaştırıldı; dosya içerikleri eşleşti. Canlı uygulamanın tarayıcıdaki hesaplamaları bu sunum çalışmasında yeniden çalıştırılarak test edilmedi.
  - Sunumdaki sayısal örnekler depo analiz belgesindeki değerlerle karşılaştırıldı. 16.10.2026 sonrası değerler tahmin; örnek okul verileri sentetiktir. BDG2 gerçek bina ölçümleri ABD'ye aittir, takımın okulunun ölçümü değildir.
  - Batarya şebekeden şarj edildiğinde karbon salımının artabileceği ve örnek yatırımın 15 yıllık senaryoda kendini tam geri ödemediği açıkça belirtildi; varsayımsal kazançlar gerçek yatırım sonucu olarak sunulmadı.
  - Kullanıcının verdiği resmî problem cümlesi konuşmacı notlarına tam olarak aktarıldı, slaytta anlamı korunarak kısaltıldı.
  - PowerPoint dışa aktarıldı, PDF'e dönüştürüldü, beş sayfa ayrı ayrı görüntülenerek Türkçe karakterler, metin taşmaları ve yerleşim denetlendi. İlk sayfanın önceki sürümle aynı göründüğü, iki renderın aynı olmasıyla doğrulandı. Konuşma süresi bir planlamadır; gerçek süre sunucunun konuşma hızına bağlıdır.

## 17. Yükleme ekranı ve batarya çizimleri
- **Araç:** Claude Code (Claude Opus 5.5)
- **Prompt:**

> GitHub Pages'de şu an ilk çok kısa süreliğine yüklendiği yazıyor, sonra siyah ekranda yükleniyor. Dondu hissini kaldırmak için yüklendiğini ve uzun sürdüğünü hep belirt. Ayrıca siteyi biraz daha görsel olarak çekici yap; örnek bataryalara fotoğraf ekleyerek başlayabilirsin.

- **Çıktı özeti:**
  - `index.html`: uygulama çizilene kadar ekranda kalan bir yükleme perdesi. Geçen süreyi saniye saniye, o anki aşamayı (Python indiriliyor, veri okunuyor, model eğitiliyor…) ve bir ilerleme çubuğu gösteriyor; 4 dakikayı geçerse sayfayı yenilemeyi öneriyor.
  - Önerilen batarya bir kartla gösteriliyor: önerilen adet kadar batarya kabini ya da modül yan yana çiziliyor (ör. 4 × kabin = 4 çizim).
- **Doğrulama / değişiklik:** Üretici ürün fotoğrafları telifli olduğu ve yarışma kuralları telifli marka kullanımını ve ticari tanıtımı yasakladığı için fotoğraf yerine takımın kendi SVG çizimleri kullanıldı; kartta "temsilî çizim, ürün fotoğrafı değildir" yazıyor. Streamlit'in HTML filtresi satır içi SVG'yi sildiği için çizim resim olarak gömüldü. Yükleme perdesi, GitHub Pages ile aynı şekilde yerel statik sunucuda denendi; ekran görüntüleriyle kontrol edildi.

## 18. Yazılımın nasıl çalıştığını gösteren tek sayfa
- **Araç:** Claude Code (Claude Opus 5.5)
- **Prompt:**

> Projenin yazılımının nasıl çalıştığını gösteren bir tasarım oluştur (PDF gibi, sen seç).

- **Çıktı özeti:** `docs/mimari.html` dosyasından üretilen tek sayfalık A4 PDF (`docs/mimari.pdf`) ve PNG (`docs/figures/mimari.png`): Girdiler → Veri hazırlama → Model ve hesap → Uygulama akışı, doğrulama ve dürüstlük kuralları.
- **Doğrulama:** Sayfadaki her bilgi kaynak koddaki ilgili modülle (grid, battery, forecast, impact, catalog, app) ve testlerle karşılaştırıldı; ilk çıktıda metin taşması görülüp yazı boyutu küçültüldü, son hâl ekran görüntüsüyle kontrol edildi.

