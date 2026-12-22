# Refleksi

1. Jawaban dari prompt singkat di Langkah 1 cenderung generik dan belum tentu langsung menghasilkan perhitungan pendapatan, total seluruh menu, maupun keluaran ringkasan.json. Sebaliknya, prompt lengkap di Langkah 2 menghasilkan kode yang jauh lebih terarah karena memuat konteks, tugas, struktur data, dan batasan pemakaian pustaka. Bagian prompt yang paling mengubah jawaban adalah rincian data contoh beserta aturan encoding UTF-8 dan format keluaran JSON.

2. Kekurangan seperti pemecahan kolom yang keliru pada nilai ber-koma di K02 dan K04 sering tidak langsung memunculkan error sintaks. Perbedaan encoding seperti cp1252 pada tanda pisah K03 serta ketiadaan ensure_ascii=False pada JSON juga mudah terlewat jika hanya memeriksa sekilas. Tanpa membaca Modul 12 dan menjalankan percobaan di Langkah 3, masalah-masalah tersebut sulit terdeteksi sebelum pengumpulan.
