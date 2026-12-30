
import streamlit as st
from algorithms import gauss_jordan

st.set_page_config(
    page_title="SPL Solver",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Sistem Persamaan Linear Solver")

st.write(
    "Menyelesaikan sistem persamaan linear "
    "menggunakan eliminasi Gauss-Jordan manual."
)

st.latex(r"Ax=b")

st.latex(r"a_{11}x+a_{12}y=b_1")
st.latex(r"a_{21}x+a_{22}y=b_2")

st.subheader("Masukkan Koefisien Persamaan")

c1, c2, c3 = st.columns(3)

with c1:
    a11 = st.number_input("a11", value=2.0)
    a21 = st.number_input("a21", value=1.0)

with c2:
    a12 = st.number_input("a12", value=1.0)
    a22 = st.number_input("a22", value=-1.0)

with c3:
    b1 = st.number_input("b1", value=7.0)
    b2 = st.number_input("b2", value=2.0)

augmented = [
    [a11, a12, b1],
    [a21, a22, b2]
]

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

st.subheader("Matriks Augmented")

st.latex(latex_matrix(augmented))

if st.button("Selesaikan SPL", type="primary"):

    eps = 1e-10

    rref, steps = gauss_jordan(augmented)

    rank_A = sum(
        any(abs(v) > eps for v in row[:2])
        for row in rref
    )

    rank_augmented = sum(
        any(abs(v) > eps for v in row)
        for row in rref
    )

    st.divider()
    st.subheader("Langkah Operasi Baris Elementer")

    if not steps:
        st.info("Tidak diperlukan operasi baris.")

    for i, (operasi, matriks) in enumerate(steps, 1):

        with st.expander(
            f"Langkah {i}: {operasi}",
            expanded=True
        ):
            st.latex(latex_matrix(matriks))

    st.subheader("Hasil RREF")

    st.latex(latex_matrix(rref))

    col1, col2 = st.columns(2)

    col1.metric("Rank A", rank_A)
    col2.metric("Rank Augmented", rank_augmented)

    st.subheader("Jenis Solusi")

    if rank_A < rank_augmented:

        st.error("Tidak ada solusi.")

        st.write(
            "Karena rank matriks koefisien "
            "lebih kecil daripada rank augmented."
        )

    elif rank_A == 2:

        x = rref[0][2]
        y = rref[1][2]

        st.success("SPL memiliki solusi tunggal.")

        c4, c5 = st.columns(2)

        c4.metric("Nilai x", f"{x:.6g}")
        c5.metric("Nilai y", f"{y:.6g}")

        st.subheader("Validasi Solusi")

        hasil1 = a11*x + a12*y
        hasil2 = a21*x + a22*y

        st.write(f"Persamaan 1: {hasil1:.6g}")
        st.write(f"Persamaan 2: {hasil2:.6g}")

        if (
            abs(hasil1-b1) <= 1e-8
            and abs(hasil2-b2) <= 1e-8
        ):
            st.success(
                "Solusi memenuhi kedua persamaan."
            )
        else:
            st.warning(
                "Terdapat selisih numerik pada validasi."
            )

    else:

        st.warning(
            "SPL memiliki solusi tak hingga."
        )

        if rank_A == 0:

            st.write(
                "x dan y dapat bernilai sembarang."
            )

        else:

            row = next(
                r for r in rref
                if any(abs(v) > eps for v in r[:2])
            )

            p, q, r = row

            if abs(p) > eps:

                st.latex("y=t")

                st.latex(
                    f"x={r/p:.6g}"
                    f"-({q/p:.6g})t"
                )

            else:

                st.latex("x=t")
                st.latex(f"y={r/q:.6g}")

            st.write("Dengan t adalah parameter bebas.")

    st.caption(
        "Penyelesaian menggunakan algoritma "
        "Gauss-Jordan manual tanpa solver instan."
    )
