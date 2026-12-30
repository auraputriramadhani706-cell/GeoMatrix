
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from algorithms import determinant_2x2

st.set_page_config(
    page_title="Eigen Analysis",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 Eigenvalue & Eigenvector Analysis")

st.write(
    "Menganalisis nilai eigen dan vektor eigen "
    "pada matriks transformasi geometri 2D."
)

st.latex(r"Av=\lambda v")

st.subheader("Input Matriks")

col1, col2 = st.columns(2)

with col1:
    a = st.number_input("Elemen a", value=2.0)
    c = st.number_input("Elemen c", value=0.0)

with col2:
    b = st.number_input("Elemen b", value=0.0)
    d = st.number_input("Elemen d", value=1.0)

A = [
    [a, b],
    [c, d]
]

matrix = np.array(A, dtype=float)

trace = a + d
det = determinant_2x2(A)

st.subheader("Persamaan Karakteristik")

st.latex(
    rf"A=\begin{{bmatrix}}"
    rf"{a:g}&{b:g}\\{c:g}&{d:g}"
    rf"\end{{bmatrix}}"
)

st.latex(r"\det(A-\lambda I)=0")

st.latex(
    r"\lambda^2-\operatorname{tr}(A)"
    r"\lambda+\det(A)=0"
)

st.latex(
    rf"\lambda^2-({trace:g})"
    rf"\lambda+({det:g})=0"
)

def format_number(z):

    z = complex(z)

    if abs(z.imag) < 1e-9:
        return f"{z.real:.6g}"

    return f"{z.real:.6g}{z.imag:+.6g}i"

if st.button("Hitung Eigen", type="primary"):

    eigenvalues, eigenvectors = np.linalg.eig(matrix)

    st.divider()
    st.subheader("Hasil Nilai Eigen")

    c1, c2 = st.columns(2)

    c1.metric(
        "Eigenvalue 1",
        format_number(eigenvalues[0])
    )

    c2.metric(
        "Eigenvalue 2",
        format_number(eigenvalues[1])
    )

    if np.isclose(
        eigenvalues[0],
        eigenvalues[1]
    ):

        st.info(
            "Matriks memiliki nilai eigen "
            "berulang atau sangat berdekatan. "
            "Vektor eigen belum tentu bebas linier."
        )

    fig, ax = plt.subplots(figsize=(7, 6))

    colors = ["royalblue", "darkorange"]

    limit = 2.0
    jumlah_real = 0

    st.subheader("Vektor Eigen")

    for i in range(2):

        lam = eigenvalues[i]
        v = eigenvectors[:, i]

        Av = matrix @ v
        lambda_v = lam*v

        residual = np.linalg.norm(
            Av - lambda_v
        )

        st.write(f"**Vektor Eigen {i+1}**")

        st.latex(
            rf"v_{i+1}="
            rf"\begin{{bmatrix}}"
            rf"{format_number(v[0])}\\"
            rf"{format_number(v[1])}"
            rf"\end{{bmatrix}}"
        )

        st.latex(
            rf"\lambda_{i+1}="
            rf"{format_number(lam)}"
        )

        st.write(
            "Residual validasi:",
            f"{residual:.3e}"
        )

        if np.allclose(
            Av,
            lambda_v,
            rtol=1e-8,
            atol=1e-8
        ):

            st.success(
                "Memenuhi persamaan Av ≈ λv."
            )

        else:

            st.warning(
                "Terdapat selisih numerik "
                "pada persamaan eigen."
            )

        # Vektor kompleks tidak digambar
        # pada bidang koordinat real.

        if abs(complex(lam).imag) > 1e-9:

            st.info(
                "Nilai eigen kompleks. "
                "Tidak memiliki arah eigen real "
                "untuk nilai eigen tersebut."
            )

            continue

        if np.max(np.abs(np.imag(v))) > 1e-9:
            continue

        v_real = np.real(v)
        Av_real = np.real(Av)

        jumlah_real += 1

        limit = max(
            limit,
            float(np.max(np.abs(v_real))),
            float(np.max(np.abs(Av_real)))
        )

        ax.quiver(
            0, 0,
            Av_real[0], Av_real[1],
            angles="xy",
            scale_units="xy",
            scale=1,
            color=colors[i],
            alpha=0.35,
            width=0.014,
            label=f"Av{i+1}"
        )

        ax.quiver(
            0, 0,
            v_real[0], v_real[1],
            angles="xy",
            scale_units="xy",
            scale=1,
            color=colors[i],
            width=0.006,
            label=f"v{i+1}"
        )

    st.subheader("Visualisasi Vektor Eigen")

    if jumlah_real > 0:

        ax.set_xlim(-limit-0.5, limit+0.5)
        ax.set_ylim(-limit-0.5, limit+0.5)

        ax.axhline(0, color="black")
        ax.axvline(0, color="black")

        ax.grid(True, alpha=0.3)
        ax.set_aspect("equal")

        ax.set_xlabel("Sumbu X")
        ax.set_ylabel("Sumbu Y")

        ax.legend()

        st.pyplot(fig)

    else:

        st.info(
            "Tidak terdapat vektor eigen real "
            "yang dapat divisualisasikan."
        )

    plt.close(fig)

    st.caption(
        "Determinan dihitung secara manual. "
        "Nilai dan vektor eigen dihitung "
        "menggunakan NumPy serta divalidasi "
        "dengan persamaan Av = λv."
    )
