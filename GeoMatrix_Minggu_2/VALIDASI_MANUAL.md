# Validasi perhitungan manual — GeoMatrix

Kasus utama: desainer ingin membuat variasi logo huruf L dengan memperbesar koordinat 2 kali pada masing-masing sumbu, tanpa menggambar ulang.

## 1. Perkalian matriks — T02

Titik awal: A(0,0), B(4,0), C(4,1), D(1,1), E(1,5), F(0,5).

```text
P = [ 0  4  4  1  1  0 ]
    [ 0  0  1  1  5  5 ]

T = [ 2  0 ]
    [ 0  2 ]
```

P' = T P. Untuk setiap titik (x,y), hasilnya (2x+0y, 0x+2y).

| Titik | x' (manual) | y' (manual) | Hasil |
|---|---|---|---|
| A | 2(0)+0(0)=0 | 0(0)+2(0)=0 | (0,0) |
| B | 2(4)+0(0)=8 | 0(4)+2(0)=0 | (8,0) |
| C | 2(4)+0(1)=8 | 0(4)+2(1)=2 | (8,2) |
| D | 2(1)+0(1)=2 | 0(1)+2(1)=2 | (2,2) |
| E | 2(1)+0(5)=2 | 0(1)+2(5)=10 | (2,10) |
| F | 2(0)+0(5)=0 | 0(0)+2(5)=10 | (0,10) |

```text
P' = [ 0  8  8  2  2   0 ]
     [ 0  0  2  2 10  10 ]
```

## 2. Determinan dan luas — T02

det(T) = (2×2) − (0×0) = 4.

Luas awal huruf L = persegi panjang bawah (4×1) + bagian tegak atas (1×4) = 8 satuan².

Luas akhir manual = (8×2) + (2×8) = 32 satuan².

Prediksi dari determinan: |4|×8 = 32 satuan². Sama dengan perhitungan luas langsung.

## 3. OBE matriks nonsingular — T02

```text
T = [ 2  0 ]
    [ 0  2 ]

R1 <- R1 / 2
    [ 1  0 ]
    [ 0  2 ]

R2 <- R2 / 2
    [ 1  0 ]
    [ 0  1 ]
```

RREF = I₂, rank = 2. Kedua kolom bebas linier.

## 4. OBE matriks singular — O02/T06

```text
A = [ 1  2 ]
    [ 2  4 ]

R1 <-> R2
    [ 2  4 ]
    [ 1  2 ]

R1 <- R1 / 2
    [ 1  2 ]
    [ 1  2 ]

R2 <- R2 - R1
    [ 1  2 ]
    [ 0  0 ]
```

Rank = 1. det(A) = 1(4) − 2(2) = 0.  
Untuk segitiga (0,0), (4,0), (2,3), hasil transformasi:

- (0,0) → (0,0)
- (4,0) → (4,8)
- (2,3) → (8,16)

Semua titik memenuhi y = 2x, sehingga luas hasil = 0.

## 5. Rotasi dan refleksi — T03/T04

Rotasi 90° berlawanan arah jarum jam: T = [[0,-1],[1,0]] sehingga (x,y) → (−y,x).

Segitiga (0,0), (4,0), (2,3) menjadi (0,0), (0,4), (−3,2).  
det(T) = 0×0 − (−1×1) = 1. Luas awal dan akhir = 6.

Refleksi terhadap sumbu X: T = [[1,0],[0,-1]] sehingga (x,y) → (x,−y).  
Hasil: (0,0), (4,0), (2,−3). det(T) = −1, orientasi berubah, luas tetap 6.

## 6. Tabel perbandingan manual dengan program

Nilai program pada kasus berikut diperiksa terhadap dataset ekspektasi oleh unittest serta demo terminal untuk T02 dan O02.

| ID | Parameter | Hasil hitung tangan | Hasil program | Status |
|---|---|---|---|---|
| T02 | Baris x' logo L | [0,8,8,2,2,0] | [0,8,8,2,2,0] | Sesuai |
| T02 | Baris y' logo L | [0,0,2,2,10,10] | [0,0,2,2,10,10] | Sesuai |
| T02 | Determinan | 4 | 4 | Sesuai |
| T02 | Luas awal → akhir | 8 → 32 | 8 → 32 | Sesuai |
| T02 | RREF/rank | I₂ / 2 | I₂ / 2 | Sesuai |
| O02 | RREF/rank | [[1,2],[0,0]] / 1 | [[1,2],[0,0]] / 1 | Sesuai |
| T06 | Determinan/luas akhir | 0 / 0 | 0 / 0 | Sesuai |
| T03 | Rotasi 90° | (0,0),(0,4),(−3,2) | (0,0),(0,4),(−3,2) | Sesuai |
| T04 | Refleksi X | (0,0),(4,0),(2,−3) | (0,0),(4,0),(2,−3) | Sesuai |

**Kesimpulan:** pengujian contoh menunjukkan bahwa ketiga algoritma manual menghasilkan keluaran sesuai perhitungan matematis. Bukti ini berlaku untuk kasus yang diuji; bukan jaminan akurasi numerik untuk semua matriks ekstrem.
