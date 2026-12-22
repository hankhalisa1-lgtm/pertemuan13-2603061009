# Sumber: disusun sendiri, berangkat dari jawaban Gemini untuk prompt Langkah 2.
# Perubahan: merapikan struktur ke skrip langsung yang mudah dijelaskan, memakai csv.DictReader, encoding="utf-8", int(), dan json.dump(..., ensure_ascii=False, indent=2).
import csv
import json

daftar_ringkasan = []
total_pendapatan = 0

with open("kantin.csv", "r", encoding="utf-8", newline="") as berkas_csv:
    pembaca = csv.DictReader(berkas_csv)
    for baris in pembaca:
        porsi_terjual = int(baris["porsi_terjual"])
        harga_satuan = int(baris["harga"])
        pendapatan_menu = porsi_terjual * harga_satuan
        total_pendapatan += pendapatan_menu

        data_menu = {
            "kode": baris["kode"],
            "menu": baris["menu"],
            "porsi_terjual": porsi_terjual,
            "harga": harga_satuan,
            "pendapatan": pendapatan_menu,
        }
        daftar_ringkasan.append(data_menu)
        print(f"{baris['kode']} | {baris['menu']} | {pendapatan_menu}")

print(f"Total pendapatan: {total_pendapatan}")

with open("ringkasan.json", "w", encoding="utf-8") as berkas_json:
    json.dump(daftar_ringkasan, berkas_json, ensure_ascii=False, indent=2)
