# 🌅 SunShift

Okul, kampüs ve belediyeler için, güneş battıktan sonraki fosil pik saatlerine (17.00–21.00) göre batarya boyutlandıran karar destek aracı.

**Takım:** ATAK-1 · **Okul:** Ahmet Keleşoğlu Fen Lisesi · **Tematik alan:** TA-1 Temiz Enerji Dönüşümü

## Problem
Türkiye'de akşam saatlerinde fosil yakıtlı üretim öğleye göre artıyor. Ortalama fark 2018'de 0,2 GW iken 2023'te 2,5 GW oldu. Kurumlar kendi tüketimlerine uygun batarya boyutunu bilmiyor.

![Saatlik fosil üretim](docs/figures/fosil_profil.png)

## Çözüm
1. Kurum saatlik tüketimini CSV olarak yükler (veya örnek profili düzenler).
2. SunShift 17.00–21.00 enerjisinden batarya kapasitesi (kWh) ve gücü (kW) hesaplar.
3. Gerçek şebeke verisiyle CO₂e etkisini ve girilen fiyatlarla geri ödeme süresini gösterir.
4. Batarya salımı artıracaksa bunu açıkça söyler.

Formül: `Kapasite = akşam enerjisi × karşılama oranı / (DoD × √verim)`

Deneme dosyası (**sentetik**, gerçek ölçüm değildir): `data/ornek/ornek_okul_sentetik.csv`

CSV biçimi (saatlik):

```
timestamp,kwh
2026-03-02 17:00,42.5
```

## Temel bulgu
2023 verisinde, ortalama emisyon faktörleriyle öğle elektriği akşamdan daha temiz değil; bataryayı şebekeden şarj etmek salımı artırıyor. Kazanç, aksi halde kullanılmayacak güneş fazlasıyla şarj edildiğinde oluşuyor. Ayrıntı: [veri analizi](docs/analiz.md).

## Veri
[Veri Kaynakları Listesi](docs/veri_kaynaklari.md). Ana veri: *Hourly energy data, Türkiye 2018-2023* (Ahmet Zamanis, CC BY-SA 4.0).

## Teknolojiler
Python, pandas, Streamlit, Plotly, Matplotlib, pytest

## Kurulum
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Test ve grafikler: `python -m pytest` · `python -m scripts.make_figures`

## Ekran görüntüsü
Sentetik deneme dosyasıyla:

![SunShift ekranı](docs/figures/uygulama.png)

## Yapay zekâ kullanımı
Gemini: Veri seti ve proje fikir araştırması, problem cümlesi.  
Claude Code (Claude Sonnet 5.5): veri analizi, kod ve belge taslakları.

Ayrıntı: [YZ Kullanım Beyanı](docs/yz_kullanim_beyani.md), [Prompt Book](docs/prompt_book.md).

## Sınırlılıklar ve gelecek adımlar
- Güneş verisi lisanssız (çatı tipi) üretimi kapsamaz; gerçek "ördek eğrisi" verideki kadar belirgin görünmeyebilir.
- Emisyon hesabı ortalama faktörlerle yapılır; marjinal santral analizi yapılmaz.
- Veri 2023'te bitiyor.
- Tarife ve batarya fiyatları varsayımdır; PV yatırım maliyeti ve batarya yaşlanması hesaba katılmaz.
- Örnek tüketim profili sentetiktir, gerçek ölçüm değildir.
- Gelecek: güncel EPİAŞ verisi, mevsimlik talep tahmini, PV boyutlandırma.

## Lisans
Kod: MIT · Veri: CC BY-SA 4.0
