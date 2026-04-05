Muhammad Faqih Muhyiddin | H1D024068

Praktikum Kecerdasan Buatan | Pertemuan 3

Studi Kasus 1 – Toko Hewan

Judul

Implementasi Logika Fuzzy Mamdani untuk Menentukan Persediaan Stok Makanan Hewan

Tujuan

Menentukan jumlah stok makanan hewan yang optimal berdasarkan jumlah barang terjual, permintaan, harga per item, dan profit.

Variabel Input

1.	Barang Terjual = 80
2.	Permintaan = 255
3.	Harga per Item = Rp25.000
4.	Profit = Rp3.500.000

Variabel Output

Stok Makanan

Himpunan Fuzzy

1.	Barang Terjual: Rendah, Sedang, Tinggi
2.	Permintaan: Rendah, Sedang, Tinggi
3.	Harga per Item: Murah, Sedang, Mahal
4.	Profit: Rendah, Sedang, Tinggi
5.	Stok Makanan: Sedang, Banyak

Proses Fuzzifikasi

Barang Terjual = 80

•	Sedang = 0,4

•	Tinggi = 0,6

Permintaan = 255

•	Sedang = 0,3

•	Tinggi = 0,7

Harga per Item = 25.000

•	Murah = 0,75

•	Sedang = 0,25

Profit = 3.500.000

•	Sedang = 0,25

•	Tinggi = 0,75

Aturan yang Aktif

1.	Jika Barang Terjual tinggi, Permintaan tinggi, Harga murah, dan Profit tinggi maka Stok Banyak α = min(0,6 ; 0,7 ; 0,75 ; 0,75) = 0,6
2.	Jika Barang Terjual tinggi, Permintaan tinggi, Harga murah, dan Profit sedang maka Stok Sedang α = min(0,6 ; 0,7 ; 0,75 ; 0,25) = 0,25
3.	Jika Barang Terjual tinggi, Permintaan sedang, Harga murah, dan Profit sedang maka Stok Sedang α = min(0,6 ; 0,3 ; 0,75 ; 0,25) = 0,25
4.	Jika Barang Terjual sedang, Permintaan tinggi, Harga murah, dan Profit sedang maka Stok Sedang α = min(0,4 ; 0,7 ; 0,75 ; 0,25) = 0,25
5.	Jika Barang Terjual sedang, Permintaan tinggi, Harga murah, dan Profit tinggi maka Stok Banyak α = min(0,4 ; 0,7 ; 0,75 ; 0,75) = 0,4

Defuzzifikasi

Menggunakan metode centroid diperoleh hasil:

Stok Makanan = 706 unit

Kesimpulan

Berdasarkan hasil perhitungan logika fuzzy Mamdani, jumlah stok makanan hewan yang disarankan adalah sekitar 706 unit. Nilai ini dipilih karena permintaan dan profit cukup tinggi sehingga stok perlu diperbanyak agar tidak terjadi kekurangan barang.

Studi Kasus 2 – Pelayanan Masyarakat

Judul

Implementasi Logika Fuzzy Mamdani untuk Menentukan Tingkat Kepuasan Pelayanan Masyarakat

Tujuan

Menentukan tingkat kepuasan pelayanan masyarakat berdasarkan kejelasan informasi, kejelasan persyaratan, kemampuan petugas, dan ketersediaan sarana prasarana.

Variabel Input

•	Kejelasan Informasi = 80

•	Kejelasan Persyaratan = 60

•	Kemampuan Petugas = 50

•	Ketersediaan Sarpras = 90

Variabel Output

Kepuasan Pelayanan

Himpunan Fuzzy

•	Kejelasan Informasi: Tidak Memuaskan, Cukup Memuaskan, Memuaskan

•	Kejelasan Persyaratan: Tidak Memuaskan, Cukup Memuaskan, Memuaskan

•	Kemampuan Petugas: Tidak Memuaskan, Cukup Memuaskan, Memuaskan

•	Ketersediaan Sarpras: Tidak Memuaskan, Cukup Memuaskan, Memuaskan

•	Kepuasan Pelayanan: Tidak Memuaskan, Kurang Memuaskan, Cukup Memuaskan, Memuaskan, Sangat Memuaskan

Proses Fuzzifikasi

Kejelasan Informasi = 80

•	Cukup Memuaskan = 0,4

•	Memuaskan = 0,6

Kejelasan Persyaratan = 60

•	Cukup Memuaskan = 0,8

•	Memuaskan = 0,2

Kemampuan Petugas = 50

•	Cukup Memuaskan = 1,0

Ketersediaan Sarpras = 90

•	Memuaskan = 0,8

•	Cukup Memuaskan = 0,2

Aturan yang Aktif

1.	Jika Kejelasan Informasi cukup memuaskan, Kejelasan Persyaratan cukup memuaskan, Kemampuan Petugas cukup memuaskan, dan Sarpras memuaskan maka Kepuasan Memuaskan α = min(0,4 ; 0,8 ; 1,0 ; 0,8) = 0,4
3.	Jika Kejelasan Informasi cukup memuaskan, Kejelasan Persyaratan memuaskan, Kemampuan Petugas cukup memuaskan, dan Sarpras memuaskan maka Kepuasan Sangat Memuaskan α = min(0,4 ; 0,2 ; 1,0 ; 0,8) = 0,2
4.	Jika Kejelasan Informasi memuaskan, Kejelasan Persyaratan memuaskan, Kemampuan Petugas cukup memuaskan, dan Sarpras memuaskan maka Kepuasan Sangat Memuaskan α = min(0,6 ; 0,2 ; 1,0 ; 0,8) = 0,2
Defuzzifikasi
Menggunakan metode centroid diperoleh hasil:
Kepuasan Pelayanan = 78,5
Kesimpulan
Berdasarkan hasil perhitungan logika fuzzy Mamdani, tingkat kepuasan pelayanan masyarakat berada pada nilai 78,5. Nilai tersebut termasuk dalam kategori memuaskan menuju sangat memuaskan karena sebagian besar variabel input memiliki nilai tinggi.
