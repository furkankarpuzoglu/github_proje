# KuryeKalkan MVP - CSV'deki ivme verisinden düşme / ani fren / normal olaylarını sayar.
# Kullanım: python3 kurye_kalkan.py veri/ornek.csv
import csv
import math
import sys

# Dosya yolu komut satırından gelir, verilmezse örnek dosya kullanılır.
dosya = sys.argv[1] if len(sys.argv) > 1 else "veri/ornek.csv"

# Eşik değerleri (m/s²). Durgun telefon yaklaşık 9.8 gösterir (yer çekimi).
DUSME_ESIGI = 25.0  # Bunun üstü: düşme
FREN_ESIGI = 13.0   # Bunun üstü (düşme değilse): ani fren


def etiketle(buyukluk):
    if buyukluk > DUSME_ESIGI:
        return "düşme"
    if buyukluk > FREN_ESIGI:
        return "ani fren"
    return "normal"


satir_sayisi = 0
sayac = {"düşme": 0, "ani fren": 0, "normal": 0}  # Her etiketten kaç tane var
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
        sayac[etiketle(buyukluk)] += 1

print("--- KuryeKalkan Özeti ---")
print("Satır sayısı:", satir_sayisi)
print("Bozuk satır (atlandı):", bozuk_satir)
for etiket, adet in sayac.items():
    print(f"{etiket.capitalize()}: {adet}")
print(f"En büyük ivme: {en_buyuk:.2f} m/s² (satır {en_buyuk_satir})")
