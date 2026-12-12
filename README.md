# KuryeKalkan

Motokuryelerin geçirdiği kazaları ivmeölçer verisinden fark etmeyi amaçlayan bir Python programı.

**[Tarayıcıda dene](https://furkankarpuzoglu.github.io/#demo)**

## Nasıl çalışıyor?

1. CSV dosyasındaki x, y, z ivme değerlerini satır satır okur. Bozuk satırları atlar ve sayar.
2. Her satır için toplam ivmeyi hesaplar: `√(x² + y² + z²)`
3. Sonucu eşik değerlerine göre sınıflandırır:

| Toplam ivme | Sonuç |
|---|---|
| 25 m/s² üstü | Düşme |
| 13 m/s² üstü, 25 m/s² ve altı | Ani fren |
| 13 m/s² ve altı | Normal |

Duran bir telefon, yerçekimi nedeniyle yaklaşık 9,8 m/s² gösterir.

## Çalıştırma

Python 3 yeterli, ek paket gerekmez.

```
python kurye_kalkan.py veri/ornek.csv
```

Windows'ta `python` yerine `py` yazman gerekebilir.

Çıktı:

```
--- KuryeKalkan Özeti ---
Satır sayısı: 1000
Bozuk satır (atlandı): 0
Düşme: 5
Ani fren: 10
Normal: 985
En büyük ivme: 34.81 m/s² (satır 121)
```

## Kendi verinle deneme

Dosyanın ilk satırı başlık olmalı. Sütunlar sırayla zaman, x, y, z olmalı. Değerler yerçekimi dahil ve m/s² olmalı.

```
zaman,x,y,z
0.0,-0.07,-0.09,9.74
0.1,0.35,-0.06,9.05
```

## Dosyalar

- `kurye_kalkan.py`: ana program
- `analiz.py`: örnek verinin ilk 5 satırını gösterir
- `veri/ornek.csv`: yapay olarak üretilmiş 1000 satırlık test verisi

## Durum

Bu ilk sürüm. Yalnızca yapay veriyle denendi, gerçek sürüş verisiyle henüz denenmedi. Sıradaki adım gerçek veri toplayıp eşikleri iyileştirmek. Gerçek bir güvenlik sistemi olarak kullanılmamalı.

Kodlarken yapay zekâ aracından destek alındı.
