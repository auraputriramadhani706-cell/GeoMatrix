"""Demo terminal milestone 2; jalankan dengan python demo.py."""
from algorithms import (apply_transformation, determinant_2x2,
                        gauss_jordan, matrix_rank, polygon_area)
from objects import get_object, scaling


def show(matrix):
    for row in matrix:
        print("  [" + ", ".join(f"{v:.6g}" for v in row) + "]")


def main():
    P = get_object("Huruf L")
    T = scaling(2, 2)
    result = apply_transformation(T, P)
    det = determinant_2x2(T)
    print("=== GEOMATRIX | DEMO MINGGU 2 ===")
    print("Objek: Huruf L | Transformasi: scaling (2, 2)")
    print("\nMatriks koordinat awal P:")
    show(P)
    print("Matriks transformasi T:")
    show(T)
    print("Hasil P' = T P:")
    show(result)
    print(f"Determinan T = {det}")
    print(f"Luas awal = {polygon_area(P):g}")
    print(f"Luas akhir = {polygon_area(result):g}")
    print(f"Faktor luas = {abs(det):g}")
    print(f"Rank T = {matrix_rank(T)}")
    rref, steps = gauss_jordan(T)
    print("\nLangkah OBE:")
    for operation, matrix in steps:
        print(operation)
        show(matrix)
    print("RREF:")
    show(rref)

    print("\n=== CONTOH MATRIKS SINGULAR ===")
    singular = [[1, 2], [2, 4]]
    print(f"Determinan = {determinant_2x2(singular)}, rank = {matrix_rank(singular)}")
    rref, steps = gauss_jordan(singular)
    for operation, matrix in steps:
        print(operation)
        show(matrix)
    print("RREF:")
    show(rref)
    print("Interpretasi: bidang dipetakan menjadi garis; luas hasil nol.")


if __name__ == "__main__":
    main()
