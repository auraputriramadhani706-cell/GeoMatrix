
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import math
from io import BytesIO

from algorithms import (
    matrix_multiply,
    apply_transformation,
    determinant_2x2,
    matrix_rank,
    polygon_area
)

from objects import (
    OBJECTS,
    get_object,
    rotation,
    scaling,
    reflection,
    shear
)

st.set_page_config(
    page_title="Transformation Simulator",
    page_icon="📐",
    layout="wide"
)

st.title("Transformation Simulator")

st.write(
    "Simulasikan perubahan bentuk, ukuran, "
    "dan orientasi objek menggunakan matriks."
)

# -------------------------------
# PEMILIHAN OBJEK
# -------------------------------

st.sidebar.header("Pengaturan Objek")

nama = st.sidebar.selectbox(
    "Pilih objek",
    list(OBJECTS.keys()) + ["Objek Kustom"]
)

if nama == "Objek Kustom":

    koordinat = st.sidebar.text_area(
        "Masukkan koordinat x,y per baris",
        "0,0\n4,0\n4,2\n0,2"
    )

    try:

        titik = [
            [float(v.strip()) for v in line.split(",")]
            for line in koordinat.splitlines()
            if line.strip()
        ]

        if len(titik) < 3:
            raise ValueError("Minimal tiga titik.")

        if any(len(p) != 2 for p in titik):
            raise ValueError("Format titik harus x,y.")

        if not all(
            math.isfinite(v)
            for p in titik for v in p
        ):
            raise ValueError("Koordinat harus finite.")

        P = [
            [p[0] for p in titik],
            [p[1] for p in titik]
        ]

    except ValueError as error:

        st.error(f"Koordinat tidak valid: {error}")
        st.stop()

    st.sidebar.caption(
        "Susun titik mengikuti keliling poligon "
        "dan hindari sisi yang berpotongan."
    )

else:

    P = get_object(nama)

# -------------------------------
# MATRIKS TRANSFORMASI
# -------------------------------

st.sidebar.header("Pengaturan Transformasi")

jumlah = st.sidebar.selectbox(
    "Jumlah tahap transformasi",
    [1, 2, 3]
)

def pilih_transformasi(i):

    jenis = st.sidebar.selectbox(
        f"Transformasi {i+1}",
        [
            "Rotasi",
            "Scaling",
            "Refleksi",
            "Shear",
            "Matriks Kustom"
        ],
        key=f"jenis_{i}"
    )

    if jenis == "Rotasi":

        sudut = st.sidebar.slider(
            "Sudut rotasi",
            -360, 360, 45,
            key=f"sudut_{i}"
        )

        T = rotation(sudut)

    elif jenis == "Scaling":

        sx = st.sidebar.slider(
            "Skala X",
            -3.0, 3.0, 2.0,
            key=f"sx_{i}"
        )

        sy = st.sidebar.slider(
            "Skala Y",
            -3.0, 3.0, 2.0,
            key=f"sy_{i}"
        )

        T = scaling(sx, sy)

    elif jenis == "Refleksi":

        axis = st.sidebar.selectbox(
            "Sumbu refleksi",
            ["x", "y", "origin", "y=x", "y=-x"],
            key=f"axis_{i}"
        )

        T = reflection(axis)

    elif jenis == "Shear":

        arah = st.sidebar.selectbox(
            "Arah shear",
            ["Horizontal", "Vertikal"],
            key=f"arah_{i}"
        )

        k = st.sidebar.slider(
            "Faktor shear",
            -3.0, 3.0, 1.0,
            key=f"shear_{i}"
        )

        if arah == "Horizontal":
            T = shear(kx=k, ky=0)

        else:
            T = shear(kx=0, ky=k)

    else:

        a = st.sidebar.number_input(
            "a", value=1.0, key=f"a_{i}"
        )

        b = st.sidebar.number_input(
            "b", value=0.0, key=f"b_{i}"
        )

        c = st.sidebar.number_input(
            "c", value=0.0, key=f"c_{i}"
        )

        d = st.sidebar.number_input(
            "d", value=1.0, key=f"d_{i}"
        )

        T = [[a, b], [c, d]]

    return jenis, T

# -------------------------------
# TRANSFORMASI GABUNGAN
# -------------------------------

T_total = [[1, 0], [0, 1]]

daftar_transformasi = []
hasil_tahapan = [P]

for i in range(jumlah):

    jenis, T = pilih_transformasi(i)

    daftar_transformasi.append((jenis, T))

    T_total = matrix_multiply(T, T_total)

    tahap = apply_transformation(
        T,
        hasil_tahapan[-1]
    )

    hasil_tahapan.append(tahap)

Q = apply_transformation(T_total, P)

det = determinant_2x2(T_total)
rank = matrix_rank(T_total)

luas_awal = polygon_area(P)
luas_akhir = polygon_area(Q)

# -------------------------------
# DASHBOARD HASIL
# -------------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Determinan", f"{det:.4g}")
c2.metric("Rank", rank)
c3.metric("Luas Awal", f"{luas_awal:.2f}")
c4.metric("Luas Akhir", f"{luas_akhir:.2f}")

if rank < 2:

    st.warning(
        "Transformasi singular secara numerik "
        "dan mengurangi dimensi objek."
    )

elif det < 0:

    st.info("Orientasi objek mengalami pembalikan.")

else:

    st.success("Orientasi objek dipertahankan.")

# -------------------------------
# VISUALISASI
# -------------------------------

st.subheader("Visualisasi Transformasi")

mode = st.radio(
    "Mode visualisasi",
    ["Overlay", "Before & After", "Setiap Tahapan"],
    horizontal=True
)

def gambar(ax, M, color, label):

    x = M[0] + [M[0][0]]
    y = M[1] + [M[1][0]]

    ax.plot(
        x, y,
        color=color,
        marker="o",
        label=label
    )

    ax.fill(x, y, color=color, alpha=0.2)

# Skala seragam untuk seluruh grafik
limit = max(
    2,
    max(
        abs(v)
        for M in hasil_tahapan
        for row in M
        for v in row
    )
) * 1.15

def format_grafik(ax):

    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)

    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)

    ax.set_aspect("equal")
    ax.grid(True, alpha=0.25)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.legend()

if mode == "Overlay":

    fig, ax = plt.subplots(figsize=(8, 6))

    gambar(ax, P, "royalblue", "Objek Awal")
    gambar(ax, Q, "seagreen", "Hasil Akhir")

    format_grafik(ax)

elif mode == "Before & After":

    fig, axes = plt.subplots(
        1, 2,
        figsize=(11, 5)
    )

    gambar(
        axes[0], P,
        "royalblue", "Before"
    )

    gambar(
        axes[1], Q,
        "seagreen", "After"
    )

    for ax in axes:
        format_grafik(ax)

else:

    fig, axes = plt.subplots(
        1,
        jumlah+1,
        figsize=(4*(jumlah+1), 4)
    )

    colors = [
        "royalblue",
        "darkorange",
        "purple",
        "seagreen"
    ]

    for i, M in enumerate(hasil_tahapan):

        label = (
            "Awal" if i == 0
            else f"Tahap {i}"
        )

        gambar(axes[i], M, colors[i], label)
        format_grafik(axes[i])

fig.tight_layout()

st.pyplot(fig)

buffer = BytesIO()

fig.savefig(
    buffer,
    format="png",
    dpi=200,
    bbox_inches="tight"
)

st.download_button(
    "Download Grafik PNG",
    data=buffer.getvalue(),
    file_name="geomatrix_transformasi.png",
    mime="image/png"
)

plt.close(fig)

# -------------------------------
# ANALISIS MATRIKS
# -------------------------------

st.divider()
st.subheader("Analisis Matriks")

def latex_matrix(M):

    rows = [
        " & ".join(f"{x:.5g}" for x in row)
        for row in M
    ]

    return (
        r"\begin{bmatrix}"
        + r" \\ ".join(rows)
        + r"\end{bmatrix}"
    )

for i, (jenis, T) in enumerate(
    daftar_transformasi, 1
):

    with st.expander(
        f"Transformasi {i} — {jenis}"
    ):

        st.latex(
            f"T_{i}=" + latex_matrix(T)
        )

        st.latex(
            f"P_{i}=" + latex_matrix(
                hasil_tahapan[i]
            )
        )

st.write("**Matriks transformasi gabungan**")

urutan = "".join(
    f"T_{i}"
    for i in range(jumlah, 0, -1)
)

st.latex("T_{total}=" + urutan)

st.latex(
    "T_{total}=" + latex_matrix(T_total)
)

st.write("**Matriks objek awal**")

st.latex("P=" + latex_matrix(P))

st.write("**Matriks objek akhir**")

st.latex(r"P'=T_{total}P")

st.latex("P'=" + latex_matrix(Q))

st.subheader("Validasi Perubahan Luas")

luas_prediksi = abs(det)*luas_awal

st.latex(
    f"L_{{akhir}}=|{det:.5g}|"
    f"\\times {luas_awal:.5g}"
    f"={luas_prediksi:.5g}"
)

if math.isclose(
    luas_prediksi,
    luas_akhir,
    rel_tol=1e-9,
    abs_tol=1e-8
):

    st.success(
        "Luas hasil sesuai dengan "
        "hubungan determinan dan luas."
    )

else:

    st.warning(
        "Terdapat selisih numerik pada validasi luas."
    )

# -------------------------------
# TABEL KOORDINAT DAN EKSPOR
# -------------------------------

st.subheader("Tabel Koordinat")

df = pd.DataFrame({

    "Titik": [
        f"P{i+1}"
        for i in range(len(P[0]))
    ],

    "X Awal": P[0],
    "Y Awal": P[1],
    "X Akhir": Q[0],
    "Y Akhir": Q[1]

})

st.dataframe(
    df.round(5),
    hide_index=True,
    use_container_width=True
)

st.download_button(
    "Export Koordinat CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="geomatrix_koordinat.csv",
    mime="text/csv"
)

st.caption(
    "Transformasi dihitung menggunakan "
    "algoritma perkalian matriks manual."
)
