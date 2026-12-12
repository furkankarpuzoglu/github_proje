# Örnek dosya: veri/ornek.csv içindeki ilk 5 satırı gösterir.
import csv

with open("veri/ornek.csv") as f:
    for i, satir in enumerate(csv.DictReader(f)):
        if i == 5:
            break
        print(satir)
