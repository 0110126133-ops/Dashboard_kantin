import streamlit as st
import pandas as pd

st.title("📈 Dashboard Penjualan Kantin Per Hari")
file = st.sidebar.file_uploader(
    "Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    Kategori = st.sidebar.selectbox(
        "Pilih Kategori", df["Kategori"].unique())
    data = df[df["Kategori"] == Kategori]

    kol1, kol2 = st.columns(2)

    kol1.metric("Total Pendapatan", data["Total"].sum())
    Total = round(data["Total"].sum(), 1)
    kol2.metric("Total Produk Terjual", Total)

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data)
    tab2.bar_chart(data, x="Tanggal", y="Total")
else:
    st.info("Unggah CSV data penjualan")
