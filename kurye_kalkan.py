# KuryeKalkan MVP - Görev 1: CSV dosyasını oku, satır sayısını yazdır.
# Kullanım: python3 kurye_kalkan.py veri/ornek.csv
import csv
import sys

# Dosya yolu komut satırından gelir, verilmezse örnek dosya kullanılır.
dosya = sys.argv[1] if len(sys.argv) > 1 else "veri/ornek.csv"

with open(dosya, newline="") as f:
    okuyucu = csv.reader(f)
    next(okuyucu, None)  # İlk satır başlık (zaman,x,y,z), sayma.
    satir_sayisi = sum(1 for _ in okuyucu)  # Satırları tek tek say.

print("Satır sayısı:", satir_sayisi)
