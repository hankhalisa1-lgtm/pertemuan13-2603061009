# Sumber: jawaban AI untuk prompt Langkah 1 ("buatkan program python untuk baca file csv")
import csv

with open("kantin.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
