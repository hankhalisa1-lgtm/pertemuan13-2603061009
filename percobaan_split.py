with open("kantin.csv", "r", encoding="utf-8") as f:
    judul = f.readline().strip().split(",")
    for baris in f:
        print(dict(zip(judul, baris.strip().split(","))))
