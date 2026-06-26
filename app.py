import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Aplikasi Statistik",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Aplikasi Statistik Sederhana")

st.write("Masukkan data angka dipisahkan dengan koma.")

data_input = st.text_area(
    "Contoh:",
    "10,20,30,40,50"
)


def hitung_statistik(data):

    arr = np.array(data)

    hasil = {
        "Jumlah Data": len(arr),
        "Total": np.sum(arr),
        "Mean": np.mean(arr),
        "Median": np.median(arr),
        "Minimum": np.min(arr),
        "Maximum": np.max(arr),
        "Range": np.max(arr) - np.min(arr),
        "Varians": np.var(arr),
        "Standar Deviasi": np.std(arr)
    }

    return hasil


if st.button("Hitung Statistik"):

    try:

        data = [
            float(x.strip())
            for x in data_input.split(",")
            if x.strip() != ""
        ]

        if len(data) == 0:
            st.error("Data tidak boleh kosong.")
        else:

            hasil = hitung_statistik(data)

            st.success("Perhitungan Berhasil")

            df = pd.DataFrame(
                hasil.items(),
                columns=["Statistik", "Nilai"]
            )

            st.dataframe(df, use_container_width=True)

            st.subheader("Data")

            st.write(data)

            st.subheader("Grafik")

            grafik = pd.DataFrame({"Data": data})

            st.bar_chart(grafik)

            st.line_chart(grafik)

    except Exception:

        st.error("Masukkan hanya angka yang dipisahkan koma.")
