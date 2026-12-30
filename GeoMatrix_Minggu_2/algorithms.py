"""Algoritma inti GeoMatrix — Python standar, tanpa solver/library matriks."""
import math

EPS = 1e-10


def _validate_matrix(matrix):
    """Memastikan matriks persegi panjang, tidak kosong, dan berisi angka real finite."""
    if not isinstance(matrix, (list, tuple)) or not matrix:
        raise ValueError("Matriks tidak boleh kosong.")
    if not isinstance(matrix[0], (list, tuple)) or not matrix[0]:
        raise ValueError("Baris matriks tidak boleh kosong.")
    n = len(matrix[0])
    for row in matrix:
        if not isinstance(row, (list, tuple)) or len(row) != n:
            raise ValueError("Panjang setiap baris harus sama.")
        for x in row:
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
                raise ValueError("Elemen harus berupa bilangan real finite.")
    return len(matrix), n


# Algoritma inti 1: C_ij = sum(A_ik * B_kj)
def matrix_multiply(A, B):
    """Perkalian matriks m x n dan n x p dengan tiga loop."""
    m, n = _validate_matrix(A)
    q, p = _validate_matrix(B)
    if n != q:
        raise ValueError("Jumlah kolom A harus sama dengan jumlah baris B.")
    C = [[0 for _ in range(p)] for _ in range(m)]
    for i in range(m):
        for j in range(p):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C


# Algoritma inti 2: det(T) = ad - bc
def determinant_2x2(T):
    """Menghitung determinan matriks 2 x 2 tanpa fungsi det bawaan."""
    if _validate_matrix(T) != (2, 2):
        raise ValueError("Determinan ini khusus matriks 2 x 2.")
    a, b = T[0]
    c, d = T[1]
    return a * d - b * c


# Algoritma inti 3: OBE dengan pivot parsial.
def gauss_jordan(matrix, eps=EPS):
    """Menghasilkan (RREF, riwayat OBE). Tidak mengubah input.

    Riwayat berupa pasangan (deskripsi operasi, salinan matriks).
    Pivot dengan nilai absolut <= eps dianggap nol.
    """
    m, n = _validate_matrix(matrix)
    if not isinstance(eps, (int, float)) or not math.isfinite(eps) or eps <= 0:
        raise ValueError("Toleransi harus positif dan finite.")
    A = [[float(x) for x in row] for row in matrix]
    steps = []
    r = 0

    def record(description):
        steps.append((description, [row[:] for row in A]))

    for col in range(n):
        if r == m:
            break

        # Pilih pivot terbesar agar lebih stabil secara numerik.
        pivot = max(range(r, m), key=lambda i: abs(A[i][col]))
        if abs(A[pivot][col]) <= eps:
            continue

        # OBE 1: tukar baris jika diperlukan.
        if pivot != r:
            A[r], A[pivot] = A[pivot], A[r]
            record(f"R{r+1} <-> R{pivot+1}")

        # OBE 2: normalisasi pivot menjadi 1.
        divisor = A[r][col]
        if divisor != 1:
            A[r] = [x / divisor for x in A[r]]
            record(f"R{r+1} <- R{r+1} / ({divisor:.12g})")

        # OBE 3: eliminasi elemen di atas dan di bawah pivot.
        for i in range(m):
            if i == r:
                continue
            factor = A[i][col]
            if factor != 0:
                A[i] = [A[i][j] - factor * A[r][j] for j in range(n)]
                record(f"R{i+1} <- R{i+1} - ({factor:.12g})R{r+1}")
        r += 1

    # Rapikan residu floating point yang lebih kecil dari toleransi.
    rref = [[0.0 if abs(x) <= eps else x for x in row] for row in A]
    return rref, steps


def matrix_rank(A, eps=EPS):
    """Rank = jumlah baris tidak nol setelah OBE."""
    rref, _ = gauss_jordan(A, eps)
    return sum(any(abs(x) > eps for x in row) for row in rref)


def apply_transformation(T, P):
    """P' = T P, T berordo 2 x 2 dan P berordo 2 x n."""
    if _validate_matrix(T) != (2, 2):
        raise ValueError("T harus berordo 2 x 2.")
    if _validate_matrix(P)[0] != 2:
        raise ValueError("P harus mempunyai dua baris koordinat x dan y.")
    return matrix_multiply(T, P)


def polygon_area(P):
    """Luas poligon sederhana dengan rumus Shoelace."""
    m, n = _validate_matrix(P)
    if m != 2 or n < 3:
        raise ValueError("Poligon memerlukan minimal tiga titik 2D.")
    x, y = P
    total = 0
    for i in range(n):
        j = (i + 1) % n
        total += x[i] * y[j] - y[i] * x[j]
    return abs(total) / 2
