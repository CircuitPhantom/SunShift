# Prompt Book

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
