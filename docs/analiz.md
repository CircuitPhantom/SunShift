# Veri analizi

## Veri kalitesi
- Ana veri: 52.584 saat (2018–2023), eksik veya tekrar eden saat yok, boş değer yok.
- İkinci veri (2020–2022): 26.304 ortak saatte tüketim, güneş, doğal gaz ve rüzgâr ana veriyle birebir aynı. Bağımsız kaynak değil; ikisi de EPİAŞ. Yalnızca doğrulama için kullanıldı (`python -m scripts.cross_check`).
- Güneşte çok küçük negatif değerler var (en düşük -1,7 MWh); düzeltilmedi.

## Bulgu 1: Öğle → akşam fosil farkı büyüyor
| Yıl | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|---|---|
| Fark (GW) | 0,22 | 0,48 | 0,71 | 1,04 | 1,23 | 2,48 |

![](figures/aksam_farki.png)

## Bulgu 2: Güneş verisi eksik kapsamlı
Verideki güneş payı 2023'te üretimin yalnızca %1,2'si. Lisanssız üretim bu seride görünmüyor.

## Bulgu 3: Şebekeden öğle şarjı bugün salımı azaltmıyor
2023'ün her ayında öğle karbon yoğunluğu akşamdan yüksek (ortalama faktörlerle). Akşam doğal gaz ve barajlı hidro artıyor, öğlenin karışımında kömürün payı daha büyük. Batarya kayıpları da eklenince şebekeden şarj salımı artırıyor.

![](figures/karbon_yogunlugu.png)

**Sonuç:** Batarya, aksi halde kullanılmayacak güneş fazlasıyla şarj edildiğinde salım azaltır. Fazla elektrik şebekeye verilebiliyorsa bu kazanç geçerli değildir; uygulamadaki "boşa gidecek GES fazlası" seçeneği yalnızca o durum içindir.

**Belirsizlik:** Ortalama faktör, talep değişince hangi santralin devreye gireceğini (marjinal etki) göstermez.
