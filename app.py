from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi Untuk Memantau Penjualan")

# Membaca dataset dan hitung omzet penjualan
file_path = Path("penjualan_kantin.csv")
data = pd.read_csv(
    file_path,
    sep=",",
    parse_dates=["tanggal"]
)
data["omzet"] = data["harga_satuan"] * data["jumlah"]

# Filter di sidebar
periode = st.sidebar.date_input(
    "Pilih Periode Tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("Silahkan Pilih Periode Tanggal yang Valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("Tidak ada data penjualan pada periode ini.")
    st.stop()

# Dua Metrik utama: Omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"Rp {data['omzet'].sum():,.0f}".replace(",", ".")

kolom1.metric("Omzet Penjualan", omzet)
kolom2.metric("Jumlah Penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan tabel penjualan
st.subheader("Omzet per Hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)