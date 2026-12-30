 # GeoMatrix — Milestone Minggu ke-2

**Topik:** Simulator Transformasi Geometri 2D pada Objek Desain Grafis  
**Studi kasus:** menghasilkan variasi logo sederhana berbentuk huruf L/F melalui transformasi linier.  
**Target minggu ke-2:** implementasi struktur data utama dan minimal dua algoritma inti manual.

## 1. Isi paket

| File | Fungsi |
|---|---|
| algorithms.py | Perkalian matriks, determinan 2×2, Gauss-Jordan, rank, transformasi dan luas poligon |
| objects.py | Dictionary objek dan pembentuk matriks transformasi |
| demo.py | Demonstrasi perhitungan melalui terminal |
| test_algorithms.py | Pengujian otomatis menggunakan unittest |
| data/test_cases.json | 9 kasus transformasi dan 6 kasus OBE dengan hasil ekspektasi |
| VALIDASI_MANUAL.md | Perhitungan tangan dan perbandingan hasil |
| test_results.txt | Rekaman hasil uji aktual |
| demo_output.txt | Rekaman hasil demo aktual |
| requirements.txt | Tidak ada paket eksternal yang diperlukan |

## 2. Cara menjalankan di VS Code (Windows)

1. Ekstrak ZIP. Jangan menjalankan file langsung dari arsip.
2. Buka VS Code, pilih **File > Open Folder**, lalu pilih folder GeoMatrix_Minggu_2.
3. Pastikan Python 3.10 atau lebih baru sudah terpasang. Ekstensi Python pada VS Code disarankan.
4. Pilih **Terminal > New Terminal**. Pastikan terminal berada di dalam folder yang berisi demo.py.
5. Periksa Python dan jalankan demo:

    ```powershell
    python --version
    python demo.py
    ```

    Jika Windows mengenali perintah `py` alih-alih `python`, gunakan `py demo.py`.
6. Jalankan pengujian:

    ```powershell
    python -m unittest -v
    ```

    Atau `py -m unittest -v`.

Tidak perlu menjalankan pip install, NumPy, Streamlit, atau solver eksternal pada milestone ini. Hasil pengujian yang diharapkan berakhir dengan `Ran 17 tests` dan `OK`.

## 3. Struktur data

- **P:** nested list berukuran 2×n. Baris 0 berisi x, baris 1 berisi y; kolom ke-j adalah titik vertex ke-j. Titik disimpan dalam urutan keliling poligon, tanpa pengulangan titik terakhir.
- **T:** nested list 2×2 sebagai matriks transformasi terhadap titik asal.
- **P'**: hasil perkalian T P, dengan ukuran 2×n.
- **OBJECTS:** dictionary nama objek → matriks koordinat. Tersedia segitiga, persegi, persegi panjang, huruf L, dan huruf F. Data sintetis, bukan hasil pengambilan dataset eksternal.
- **steps:** list pasangan deskripsi operasi baris dan salinan matriks pada setiap langkah Gauss-Jordan.
- **test_cases.json:** objek JSON dengan array transformations dan obe. Setiap kasus mempunyai ID, masukan, dan keluaran yang diharapkan. Tes membaca file ini secara otomatis.

Contoh:

```python
from objects import get_object, scaling
from algorithms import apply_transformation

P = get_object("Huruf L")
T = scaling(2, 2)
P_baru = apply_transformation(T, P)
print(P_baru)
# [[0, 8, 8, 2, 2, 0], [0, 0, 2, 2, 10, 10]]
```

Untuk objek sendiri, masukkan P secara manual, misalnya `[[0, 2, 1], [0, 0, 2]]`.

## 4. Algoritma inti manual

| Algoritma | Rumus / metode | Kompleksitas waktu |
|---|---|---|
| matrix_multiply(A, B) | C[i,j] = jumlah A[i,k] × B[k,j]; tiga loop | O(mnp) untuk A m×n dan B n×p |
| determinant_2x2(T) | ad - bc | O(1) |
| gauss_jordan(A) | Pivot parsial, pertukaran, normalisasi, eliminasi | O(n³) untuk n×n tanpa penyalinan log |
| matrix_rank(A) | Jumlah baris tidak nol pada RREF | Menggunakan Gauss-Jordan |

Riwayat OBE menyimpan salinan matriks pada setiap operasi, sehingga biaya memori dan waktu pencatatan meningkat bila matriks besar. Untuk matriks kecil proyek ini, riwayat diperlukan agar langkah dapat diperlihatkan pada aplikasi berikutnya.

### Pseudocode perkalian matriks
1. Validasi dimensi.
2. Buat C dengan ukuran m×p, isi nol.
3. Untuk setiap i dan j, jumlahkan produk A[i,k] dan B[k,j] untuk semua k.
4. Kembalikan C.

### Pseudocode determinan
1. Pastikan matriks 2×2.
2. Ambil a, b, c, d.
3. Hitung a×d − b×c.
4. Kembalikan nilai determinan.

### Pseudocode Gauss-Jordan
1. Salin matriks input.
2. Pada tiap kolom, cari pivot terbesar secara absolut di baris tersisa.
3. Jika pivot mendekati nol, lanjut ke kolom berikut.
4. Tukar baris pivot ke posisi aktif; normalkan pivot menjadi 1.
5. Eliminasi seluruh elemen lain pada kolom pivot.
6. Catat setiap OBE; ulangi hingga tidak ada pivot tersisa.
7. Kembalikan RREF dan riwayat langkah.

## 5. Hubungan matematika dan kasus desain

- Perkalian matriks: menghasilkan seluruh koordinat logo baru dengan P' = TP.
- Determinan: faktor perubahan luas = |det(T)|. Tanda negatif membalik orientasi; det = 0 menghilangkan luas.
- OBE/rank: rank 2 menghasilkan bidang dua dimensi, rank 1 memetakan bidang ke garis, rank 0 memetakan bidang ke titik asal.
- Rumus Shoelace memberikan luas poligon awal dan hasil untuk memeriksa hubungan luas akhir = |det(T)| × luas awal.

## 6. Hasil uji dan batasan

Diuji dengan Python 3.12.16: 17 metode unittest lulus, termasuk 15 kasus dataset (9 transformasi, 6 OBE) yang dieksekusi sebagai subtest. Detail aktual ada pada test_results.txt. Cocok untuk Python 3.10+, tetapi versi/OS pengguna belum diuji langsung.

Gauss-Jordan menggunakan floating point dengan toleransi absolut 1e-10; angka sangat kecil atau matriks ill-conditioned dapat menyebabkan klasifikasi rank numerik berbeda dari hasil eksak. Fungsi luas mengasumsikan poligon sederhana dengan vertex tersusun berurutan. Transformasi berpusat di titik (0,0) dan tidak mencakup translasi. Ini bukan aplikasi Streamlit final: SPL solver, menu ruang vektor/eigen, UI, dan ekspor visual direncanakan untuk tahap selanjutnya.

## 7. Bukti untuk milestone

- Tunjukkan tiga fungsi inti di algorithms.py.
- Jelaskan representasi P dan T di objects.py.
- Jalankan demo.py dan test_algorithms.py.
- Bandingkan hasil dengan VALIDASI_MANUAL.md.
- Tambahkan nama/NIM mahasiswa dan dokumentasikan penggunaan AI yang benar-benar dilakukan sesuai panduan dosen.
