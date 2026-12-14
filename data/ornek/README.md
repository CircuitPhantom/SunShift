<img src="../../assets/logo.png" alt="SunShift" width="220">

# Deneme tüketim profilleri

Uygulamadaki "Saatlik tüketim CSV'si yükleyin" alanına doğrudan yüklenebilir. Biçim: `timestamp,kwh` (saatlik).

| Dosya | Tür | Ne | Süre |
|---|---|---|---|
| `okul_gercek_bdg2.csv` | **Gerçek ölçüm** | K-12 okul binası, 3.995 m², Washington DC (ABD) | 2017, 364 tam gün |
| `teknoloji_ofisi_gercek_bdg2.csv` | **Gerçek ölçüm** | Ofis binası, 1.186 m², Orlando (ABD). Gece ve gündüz tüketimi neredeyse aynı; sunucu odası olan bir teknoloji ofisine benzer. Binanın gerçek kullanıcısı bilinmiyor. | 2017, 363 tam gün |
| `mahalle_gercek_bdg2.csv` | **Gerçek ölçüm** | 8 konut binasının toplamı (ABD, Doğu saat dilimi) | 2017, 354 tam gün |
| `ornek_okul_sentetik.csv` | **Sentetik** | Yapay zekâ ile üretilmiş örnek okul; gerçek ölçüm değildir | 56 gün |

**Kaynak:** Building Data Genome Project 2 (Miller ve ark., 2020), https://github.com/buds-lab/building-data-genome-project-2, lisans CC BY-SA 4.0. Saatler binanın yerel saatidir. Yeniden üretmek için: `python -m scripts.make_test_profiles`

**Dikkat:** Bu binalar ABD'de. İklim, çalışma saatleri ve ısıtma/soğutma alışkanlıkları Türkiye'den farklıdır. Okulun bulunduğu Washington DC, Ankara ile hemen hemen aynı enlemdedir (38,9° ve 39,9°). Mahalle verisinde gece tüketimi yüksek; bu, büyük olasılıkla elektrikli ısıtmadan kaynaklanıyor. Mahalle ve teknoloji ofisi her gün çalıştığı için uygulamada "Batarya yılda kaç gün kullanılacak?" değerini 365 yapın.
