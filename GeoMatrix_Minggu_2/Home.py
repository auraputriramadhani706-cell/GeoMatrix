
import streamlit as st

st.set_page_config(
    page_title="GeoMatrix",
    page_icon="📐",
    layout="wide"
)

st.title("📐 GeoMatrix")

st.subheader(
    "Interactive 2D Geometry "
    "Transformation & Linear Algebra"
)

st.write(
    "Simulator interaktif untuk mempelajari "
    "dan menerapkan konsep Aljabar Matriks "
    "pada transformasi objek desain grafis."
)

st.divider()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Konsep Matematika", 7)
c2.metric("Menu Aplikasi", 8)
c3.metric("Algoritma Inti Manual", 3)
c4.metric("Dimensi Geometri", "2D")

st.header("Mulai Eksplorasi")

col1, col2 = st.columns(2)

with col1:

    st.subheader("📐 Transformation Simulator")

    st.write(
        "Rotasi, scaling, refleksi, shear, "
        "dan transformasi gabungan."
    )

    st.page_link(
        "pages/Transformation_Simulator.py",
        label="Buka Simulator"
    )

    st.divider()

    st.subheader("🧮 Matrix Operations")

    st.write(
        "Penjumlahan, pengurangan, transpose, "
        "dan perkalian matriks."
    )

    st.page_link(
        "pages/Matrix_Operations.py",
        label="Buka Matrix Operations"
    )

    st.divider()

    st.subheader("📊 OBE & Matrix Rank")

    st.write(
        "Eliminasi Gauss-Jordan, RREF, "
        "dan analisis rank."
    )

    st.page_link(
        "pages/OBE_dan_Rank.py",
        label="Buka OBE & Rank"
    )

    st.divider()

    st.subheader("📏 Determinant Analysis")

    st.write(
        "Analisis determinan, perubahan luas, "
        "dan orientasi objek."
    )

    st.page_link(
        "pages/Determinant_Analysis.py",
        label="Buka Determinant Analysis"
    )

with col2:

    st.subheader("🔢 SPL Solver")

    st.write(
        "Penyelesaian sistem persamaan linear "
        "dengan tiga kondisi solusi."
    )

    st.page_link(
        "pages/SPL_Solver.py",
        label="Buka SPL Solver"
    )

    st.divider()

    st.subheader("📈 Vector Space")

    st.write(
        "Visualisasi basis, span, "
        "dan kombinasi linier."
    )

    st.page_link(
        "pages/Vector_Space.py",
        label="Buka Vector Space"
    )

    st.divider()

    st.subheader("🔬 Eigen Analysis")

    st.write(
        "Analisis nilai eigen, vektor eigen, "
        "dan validasi matematis."
    )

    st.page_link(
        "pages/Eigen_Analysis.py",
        label="Buka Eigen Analysis"
    )

st.divider()

st.header("Studi Kasus")

st.write(
    "GeoMatrix menggunakan studi kasus "
    "transformasi objek desain grafis. "
    "Pengguna dapat menghasilkan variasi "
    "logo menggunakan operasi matriks "
    "tanpa harus menggambar ulang objek."
)

st.latex(r"P'=TP")

with st.expander("Tentang Proyek"):

    st.write("**Mata Kuliah:** Aljabar Matriks")

    st.write("**Nama Mahasiswa:** Isi Nama Kamu")

    st.write("**NIM:** Isi NIM Kamu")

    st.write(
        "**Bahasa Pemrograman:** Python"
    )

    st.write("**Platform:** Streamlit")

    st.write(
        "**Algoritma Manual:** Perkalian Matriks, "
        "Determinan, dan Gauss-Jordan."
    )

st.caption(
    "GeoMatrix | Proyek Akhir Aljabar Matriks"
)
