# KuryeKalkan MVP - Görev 2: Her satır için ivme büyüklüğünü hesapla.
# Kullanım: python3 kurye_kalkan.py veri/ornek.csv
import csv
import math
import sys

# Dosya yolu komut satırından gelir, verilmezse örnek dosya kullanılır.
dosya = sys.argv[1] if len(sys.argv) > 1 else "veri/ornek.csv"

satir_sayisi = 0
bozuk_satir = 0
en_buyuk, en_buyuk_satir = 0.0, 0

with open(dosya, newline="") as f:
    okuyucu = csv.reader(f)
    next(okuyucu, None)  # İlk satır başlık (zaman,x,y,z), sayma.
    for satir in okuyucu:
        satir_sayisi += 1
        try:
            x, y, z = float(satir[1]), float(satir[2]), float(satir[3])
        except (ValueError, IndexError):  # Boş, "abc" ya da eksik değer.
            bozuk_satir += 1
            continue  # Bu satırı atla, devam et.
        buyukluk = math.sqrt(x * x + y * y + z * z)  # √(x² + y² + z²)
        if buyukluk > en_buyuk:
            en_buyuk, en_buyuk_satir = buyukluk, satir_sayisi

print("Satır sayısı:", satir_sayisi)
print("Bozuk satır:", bozuk_satir)
print(f"En büyük ivme: {en_buyuk:.2f} m/s² (satır {en_buyuk_satir})")
