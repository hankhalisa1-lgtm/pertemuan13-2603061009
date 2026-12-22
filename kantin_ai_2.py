# Sumber: jawaban Gemini untuk prompt Langkah 2, tanpa perubahan
import csv
import json


def main():
    hasil = []
    total = 0

    with open("kantin.csv", "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            porsi = int(row["porsi_terjual"])
            harga = int(row["harga"])
            pendapatan = porsi * harga
            total += pendapatan

            item = {
                "kode": row["kode"],
                "menu": row["menu"],
                "porsi_terjual": porsi,
                "harga": harga,
                "pendapatan": pendapatan,
            }
            hasil.append(item)
            print(f"{row['kode']} - {row['menu']}: {pendapatan}")

    print(f"Total pendapatan: {total}")

    with open("ringkasan.json", "w", encoding="utf-8") as out:
        json.dump(hasil, out, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
