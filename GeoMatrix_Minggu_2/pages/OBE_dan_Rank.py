
import streamlit as st

from algorithms import (
    gauss_jordan,
    matrix_rank,
    determinant_2x2
)

st.set_page_config(
    page_title="OBE & Matrix Rank",
    page_icon="📊",
    layout="wide"
)

st.title("📊 OBE & Matrix Rank")

st.write(
    "Analisis Operasi Baris Elementer "
    "menggunakan algoritma Gauss-Jordan manual."
)

ukuran = st.selectbox(
    "Ukuran matriks",
    [2, 3],
    format_func=lambda x: f"{x} x {x}"
)

st.subheader("Masukkan Matriks")

A = []

for i in range(ukuran):
    cols = st.columns(ukuran)
    row = []

    for j in range(ukuran):
        with cols[j]:
            nilai = st.number_input(
                f"A[{i+1},{j+1}]",
                value=float(1 if i == j else 0),
                key=f"matrix_{ukuran}_{i}_{j}"
            )
            row.append(nilai)

    A.append(row)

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

if st.button("Proses Gauss-Jordan", type="primary"):

    rref, steps = gauss_jordan(A)
    rank = matrix_rank(A)

    st.divider()
    st.header("Hasil Analisis")

    c1, c2 = st.columns(2)

    c1.metric("Rank Matriks", rank)
    c2.metric(
        "Status Matriks",
        "Nonsingular" if rank == ukuran else "Singular"
    )

    if ukuran == 2:
        det = determinant_2x2(A)
        st.metric("Determinan", f"{det:.6g}")

    st.subheader("Matriks Awal")
    st.latex("A=" + latex_matrix(A))

    st.subheader("Langkah Operasi Baris Elementer")

    if not steps:
        st.info("Tidak diperlukan operasi baris.")

    for nomor, (operasi, matriks) in enumerate(steps, 1):

        with st.expander(
            f"Langkah {nomor}: {operasi}",
            expanded=True
        ):
            st.latex(latex_matrix(matriks))

    st.subheader("Hasil RREF")
    st.latex(latex_matrix(rref))

    st.subheader("Interpretasi")

    if rank == ukuran:
        st.success(
            "Matriks memiliki rank penuh. "
            "Kolom matriks bebas linier secara numerik."
        )

    else:
        st.warning(
            "Matriks tidak memiliki rank penuh. "
            "Kolom matriks bergantung linier secara numerik."
        )

    if ukuran == 2:
        if rank == 2:
            st.write(
                "Transformasi mempertahankan "
                "dimensi ruang dua dimensi."
            )
        elif rank == 1:
            st.write(
                "Transformasi memetakan bidang "
                "menjadi garis satu dimensi."
            )
        else:
            st.write(
                "Transformasi memetakan seluruh "
                "bidang menjadi titik asal."
            )

    st.caption(
        "Algoritma Gauss-Jordan menggunakan "
        "toleransi numerik 1e-10."
    )
