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

