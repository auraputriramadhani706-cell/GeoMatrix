
import streamlit as st
import matplotlib.pyplot as plt

from algorithms import (
    determinant_2x2,
    apply_transformation,
    polygon_area,
    matrix_rank
)

from objects import OBJECTS, get_object

st.set_page_config(
    page_title="Determinant Analysis",
    page_icon="📐",
    layout="wide"
)

st.title("📐 Determinant Analysis")

st.write(
    "Menganalisis pengaruh determinan matriks "
    "terhadap luas, orientasi, dan dimensi objek."
)

st.latex(r"\det(A)=ad-bc")

nama = st.selectbox("Pilih objek", list(OBJECTS.keys()))

P = get_object(nama)

st.subheader("Masukkan Matriks Transformasi")

col1, col2 = st.columns(2)

with col1:
    a = st.number_input("Elemen a", value=2.0)
    c = st.number_input("Elemen c", value=0.0)

with col2:
    b = st.number_input("Elemen b", value=0.0)
    d = st.number_input("Elemen d", value=2.0)

A = [[a, b], [c, d]]

det = determinant_2x2(A)
rank = matrix_rank(A)

Q = apply_transformation(A, P)

luas_awal = polygon_area(P)
luas_akhir = polygon_area(Q)

st.divider()
st.subheader("Hasil Analisis")

m1, m2, m3, m4 = st.columns(4)

m1.metric("Determinan", f"{det:.4g}")
m2.metric("Rank", rank)
m3.metric("Luas Awal", f"{luas_awal:.2f}")
m4.metric("Luas Akhir", f"{luas_akhir:.2f}")

st.subheader("Perhitungan Manual")

st.latex(
    rf"A=\begin{{bmatrix}}"
    rf"{a:g}&{b:g}\\{c:g}&{d:g}"
    rf"\end{{bmatrix}}"
)

st.latex(
    f"\\det(A)=({a:g})({d:g})"
    f"-({b:g})({c:g})={det:.6g}"
)

st.latex(
    f"L_{{akhir}}=|{det:.6g}|"
    f"\\times {luas_awal:g}"
    f"={luas_akhir:.6g}"
)

st.subheader("Interpretasi Determinan")

if rank < 2:
    st.warning(
        "Matriks singular secara numerik. "
        "Transformasi mengurangi dimensi objek."
    )

elif det < 0:
    st.info("Orientasi objek terbalik.")

else:
    st.success("Orientasi objek tetap.")

if abs(det) == 0:
    st.write("Luas objek menjadi nol.")

elif abs(det) > 1:
    st.write("Luas objek bertambah.")

elif abs(det) < 1:
    st.write("Luas objek berkurang.")

else:
    st.write("Luas objek tetap.")

st.subheader("Visualisasi Transformasi")

fig, ax = plt.subplots(figsize=(7, 5))

def draw_shape(M, color, label):

    x = M[0] + [M[0][0]]
    y = M[1] + [M[1][0]]

    ax.plot(
        x, y,
        color=color,
        marker="o",
        label=label
    )

    ax.fill(x, y, color=color, alpha=0.2)

draw_shape(P, "royalblue", "Objek Awal")
draw_shape(Q, "seagreen", "Hasil Transformasi")

ax.axhline(0, color="black", linewidth=0.8)
ax.axvline(0, color="black", linewidth=0.8)

ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.legend()
ax.set_xlabel("Sumbu X")
ax.set_ylabel("Sumbu Y")

st.pyplot(fig)
plt.close(fig)

st.caption(
    "Perhitungan determinan menggunakan "
    "fungsi manual determinant_2x2()."
)
