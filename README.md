# Paket Website Prodi Arsitektur UII, Tahap 1

Satu berkas HTML tanpa pustaka luar, ditambah folder foto dosen. Semua halaman lain yang belum siap diarahkan ke halaman "Sedang disiapkan".

## Isi paket

- `index.html` 172 KB. Varian navigasi atas. Berisi dua bahasa sekaligus (Indonesia dan Inggris) dan sembilan halaman tahap 1.
- `index_nav_kiri.html` 174 KB. Varian navigasi kiri, isi sama, hanya tata letak menu yang berbeda. Di layar di bawah 1080 px kembali ke menu atas.
- `foto/` 35 potret dosen, hasil ambil dari situs lama, dipotong dan diperkecil ke sisi terpanjang 760 px.
- `build_v4.py` generator varian atas. Jalankan ulang bila isi berubah.
- `buat_varian_nav_kiri.py` penyusun varian kiri dari `index.html`. Jalankan setelah `build_v4.py`.
- `README.md` berkas ini.

## Halaman yang sudah bisa dibuka

1. Beranda. Hero dengan sepuluh caption bergilir, tiga pintu masuk, promo aktivitas studi, dan cuplikan kabar.
2. Pimpinan. Delapan jabatan periode 2026-2030, yaitu empat pimpinan program studi dan empat kepala laboratorium, lengkap dengan foto, nama bergelar, surel resmi, dan riwayat akademik.
3. Dosen. Tiga puluh tujuh kartu, foto, riwayat akademik, dan narasi profil dari Lampiran B (versi Indonesia dan Inggris).
4. Laboratorium. Empat lab dari situs lama.
5. Layanan Studio. Konsultasi desain dan fasilitas kerja.
6. Tentang. Profil, tonggak sejarah, visi dan misi ditandai menunggu teks resmi.
7. Kabar. Sepuluh catatan September sampai November 2026, sumber UII, FTDI, dan pemberitaan.
8. Kontak. Alamat, surel, kanal resmi, peta.
9. Sedang disiapkan. Satu halaman untuk semua tab yang belum jadi, dengan foto studio, caption dwibahasa, dan satu tombol pendaftaran.

## Yang diarahkan ke halaman "Sedang disiapkan"

Akademik, Layanan mahasiswa, Alumni, Riset, Penerimaan, Layanan profesi (PPAr), Magister (MARS).

## Cara membuka

Klik dua kali `index.html`. Bila ingin lewat server lokal:

```
python -m http.server 8860
```

lalu buka `http://127.0.0.1:8860/index.html`.

## Cara membangun ulang

```
python build_v4.py
```

Keluaran menimpa `index.html`.

## Aturan yang dipegang

- Pemilih bahasa di kepala halaman. Seluruh isi tahap 1 punya padanan Inggris.
- Semua tombol pendaftaran memakai kata "Daftar" (Indonesia) dan "Enroll" (Inggris), menuju `https://pmb.uii.ac.id`, dibuka di tab baru.
- Tanpa angka biaya dan tanpa kata "jenjang".
- Data dosen dan pimpinan diambil dari situs lama, bukan dikarang. Dua orang belum punya foto dan ditandai kotak "FOTO".
- Visi dan misi belum diisi karena teks resmi belum ada. Halaman menyatakan status itu apa adanya.
- Popup penerimaan muncul sekali per sesi setelah 14 detik, tombol tutup, Esc, dan "Nanti saja". Isinya ikut bahasa yang sedang dipilih.
- Caption beranda masih sepuluh pilihan, bisa dipangkas setelah pimpinan memutuskan.
- Caption berganti tiap enam detik, berhenti saat kursor atau sentuhan di atasnya, dan mati bila pengunjung memakai pengaturan kurangi gerak.

## Catatan untuk editor

- Warna, huruf, dan lambang mengikuti pola situs lama. Penggantian ke panduan merek UII menunggu keputusan.
- Gambar hero masih bidang kosong berlabel "Slot foto". Satu foto karya studio selebar 1200 px sudah cukup.
- Kabar memuat tautan keluar ke situs FTDI, UII, CILACS, RRI, dan Berita Bernas. Semua terbuka di tab baru.


## Navigasi

Menu atas: Beranda, Pimpinan, Dosen, Laboratorium (dropdown: Fasilitas, Riset dan publikasi, Kerja sama), Akademik (dropdown: Layanan Studio, Kurikulum dan SKS, Layanan mahasiswa, Beasiswa), Tentang (dropdown: Akreditasi, Alumni), Kabar, Kontak. Dropdown muncul saat kursor di atas menu, seperti versi awal. Di bawah 1080 px sub-menu ikut tampil sejajar dan bisa digeser mendatar.

Tidak ada pita pengumuman di bawah header. Header langsung menyambung ke isi, tanpa tulisan tentang tahap pengembangan.


Varian kiri: menu vertikal, tinggi baris sama 44 px, teks putih semua. Submenu dibuka dengan klik dan terbuka ke bawah, menekan item di bawahnya. Menutup otomatis saat menu lain dibuka.
