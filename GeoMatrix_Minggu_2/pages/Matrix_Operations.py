
import streamlit as st
from algorithms import matrix_multiply

st.set_page_config(
    page_title="Matrix Operations",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Matrix Operations")
st.write("Eksplorasi dasar-dasar operasi Aljabar Matriks.")

operasi = st.selectbox(
    "Pilih operasi matriks",
    [
        "Penjumlahan",
        "Pengurangan",
        "Perkalian Matriks",
        "Perkalian Skalar",
        "Transpose"
    ]
)

def input_matrix(nama, prefix):
    st.subheader(nama)
    c1, c2 = st.columns(2)

    with c1:
        a = st.number_input(
            "Elemen [1,1]", value=1.0,
            key=prefix + "a"
        )
        c = st.number_input(
            "Elemen [2,1]", value=3.0,
            key=prefix + "c"
        )

    with c2:
        b = st.number_input(
            "Elemen [1,2]", value=2.0,
            key=prefix + "b"
        )
        d = st.number_input(
            "Elemen [2,2]", value=4.0,
            key=prefix + "d"
        )

    return [[a, b], [c, d]]

def latex_matrix(M):
    rows = [
        " & ".join(f"{x:.6g}" for x in row)
        for row in M
    ]
    return (
        r"\begin{bmatrix}"
        + r" \\ ".join(rows)
        + r"\end{bmatrix}"
    )

col1, col2 = st.columns(2)

with col1:
    A = input_matrix("Matriks A", "A")

B = None
k = None

with col2:
    if operasi in [
        "Penjumlahan",
        "Pengurangan",
        "Perkalian Matriks"
    ]:
        B = input_matrix("Matriks B", "B")

    elif operasi == "Perkalian Skalar":
        k = st.number_input("Nilai skalar", value=2.0)

if st.button("Hitung", type="primary"):

    if operasi == "Penjumlahan":
        hasil = [
            [A[i][j] + B[i][j] for j in range(2)]
            for i in range(2)
        ]
        rumus = "A+B"

    elif operasi == "Pengurangan":
        hasil = [
            [A[i][j] - B[i][j] for j in range(2)]
            for i in range(2)
        ]
        rumus = "A-B"

    elif operasi == "Perkalian Matriks":
        hasil = matrix_multiply(A, B)
        rumus = "AB"

    elif operasi == "Perkalian Skalar":
        hasil = [
            [k * A[i][j] for j in range(2)]
            for i in range(2)
        ]
        rumus = "kA"

    else:
        hasil = [
            [A[j][i] for j in range(2)]
            for i in range(2)
        ]
        rumus = "A^T"

    st.divider()
    st.header("Hasil Perhitungan")
    st.latex(rumus + "=" + latex_matrix(hasil))

    st.subheader("Langkah Perhitungan")

    if operasi == "Perkalian Matriks":
        for i in range(2):
            for j in range(2):
                st.latex(
                    f"C_{{{i+1}{j+1}}}="
                    f"({A[i][0]:g})({B[0][j]:g})+"
                    f"({A[i][1]:g})({B[1][j]:g})"
                    f"={hasil[i][j]:g}"
                )

    elif operasi == "Transpose":
        st.write("Baris matriks diubah menjadi kolom.")
        st.latex(r"(A^T)_{ij}=A_{ji}")

    elif operasi == "Perkalian Skalar":
        for i in range(2):
            for j in range(2):
                st.latex(
                    f"C_{{{i+1}{j+1}}}="
                    f"({k:g})({A[i][j]:g})"
                    f"={hasil[i][j]:g}"
                )

    else:
        tanda = "+" if operasi == "Penjumlahan" else "-"
        for i in range(2):
            for j in range(2):
                st.latex(
                    f"C_{{{i+1}{j+1}}}="
                    f"({A[i][j]:g}){tanda}({B[i][j]:g})"
                    f"={hasil[i][j]:g}"
                )

    st.success("Perhitungan matriks berhasil.")
