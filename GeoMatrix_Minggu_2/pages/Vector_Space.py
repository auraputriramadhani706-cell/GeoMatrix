
import streamlit as st
import matplotlib.pyplot as plt

from algorithms import (
    determinant_2x2,
    matrix_rank
)

st.set_page_config(
    page_title="Vector Space",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Vector Space Visualization")

st.write(
    "Visualisasi basis, span, kombinasi linier, "
    "dan kebebasan linier dalam ruang vektor R²."
)

st.subheader("Input Vektor")

col1, col2 = st.columns(2)

with col1:
    st.write("Vektor pertama")
    x1 = st.number_input("Vektor 1 - X", value=1.0)
    y1 = st.number_input("Vektor 1 - Y", value=1.0)

with col2:
    st.write("Vektor kedua")
    x2 = st.number_input("Vektor 2 - X", value=1.0)
    y2 = st.number_input("Vektor 2 - Y", value=-1.0)

A = [
    [x1, x2],
    [y1, y2]
]

st.subheader("Koefisien Kombinasi Linier")

alpha = st.slider(
    "Koefisien Alpha",
    -5.0, 5.0, 2.0, 0.1
)

beta = st.slider(
    "Koefisien Beta",
    -5.0, 5.0, 1.0, 0.1
)

rx = alpha*x1 + beta*x2
ry = alpha*y1 + beta*y2

det = determinant_2x2(A)
rank = matrix_rank(A)

st.divider()

c1, c2, c3 = st.columns(3)

c1.metric("Determinan", f"{det:.4g}")

c2.metric("Dimensi Span", rank)

c3.metric(
    "Status Vektor",
    "Bebas Linier" if rank == 2
    else "Bergantung Linier"
)

st.subheader("Perhitungan Matematis")

st.latex(r"v=\alpha v_1+\beta v_2")

st.latex(
    rf"v={alpha:.2f}"
    rf"\begin{{bmatrix}}{x1:g}\\{y1:g}"
    rf"\end{{bmatrix}}"
    rf"+{beta:.2f}"
    rf"\begin{{bmatrix}}{x2:g}\\{y2:g}"
    rf"\end{{bmatrix}}"
)

st.latex(
    rf"v=\begin{{bmatrix}}"
    rf"{rx:.4g}\\{ry:.4g}"
    rf"\end{{bmatrix}}"
)

st.subheader("Visualisasi Vektor")

fig, ax = plt.subplots(figsize=(7, 6))

def draw_vector(x, y, color, label):

    ax.quiver(
        0, 0, x, y,
        angles="xy",
        scale_units="xy",
        scale=1,
        color=color,
        width=0.008,
        label=label
    )

draw_vector(
    x1, y1,
    "royalblue",
    "Vektor 1"
)

draw_vector(
    x2, y2,
    "darkorange",
    "Vektor 2"
)

draw_vector(
    rx, ry,
    "seagreen",
    "Kombinasi Linier"
)

# Visualisasi jajargenjang

px = alpha*x1
py = alpha*y1

qx = beta*x2
qy = beta*y2

ax.plot(
    [0, px, rx, qx, 0],
    [0, py, ry, qy, 0],
    linestyle="--",
    color="gray"
)

limit = max(
    abs(x1), abs(y1),
    abs(x2), abs(y2),
    abs(px), abs(py),
    abs(qx), abs(qy),
    abs(rx), abs(ry),
    2
) + 1

# Visualisasi span satu dimensi

if rank == 1:

    if max(abs(x1), abs(y1)) > 1e-10:
        vx, vy = x1, y1
    else:
        vx, vy = x2, y2

    norm = max(abs(vx), abs(vy))

    if norm > 0:

        dx = vx / norm * limit
        dy = vy / norm * limit

        ax.plot(
            [-dx, dx],
            [-dy, dy],
            "--",
            color="purple",
            label="Span"
        )

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)

ax.axhline(0, color="black")
ax.axvline(0, color="black")

ax.set_aspect("equal")
ax.grid(True, alpha=0.3)

ax.set_xlabel("Sumbu X")
ax.set_ylabel("Sumbu Y")

ax.legend()

st.pyplot(fig)
plt.close(fig)

st.subheader("Interpretasi")

if rank == 2:

    st.success(
        "Kedua vektor bebas linier "
        "dan membentuk basis R²."
    )

    st.write(
        "Span mencakup seluruh bidang "
        "dua dimensi."
    )

elif rank == 1:

    st.warning(
        "Kedua vektor bergantung linier."
    )

    st.write(
        "Span membentuk garis satu dimensi."
    )

else:

    st.info(
        "Span berdimensi nol secara numerik "
        "dan hanya merepresentasikan titik asal."
    )

st.caption(
    "Determinan dan rank dihitung menggunakan "
    "algoritma manual GeoMatrix."
)
