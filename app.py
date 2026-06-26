import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Aplikasi Statistik", layout="wide")

st.title("📊 Aplikasi Statistik")

# Dataset contoh
df = pd.DataFrame({
    "Mahasiswa": [
        "A","B","C","D","E",
        "F","G","H","I","J"
    ],
    "Nilai": [
        78,85,90,65,88,
        72,95,80,76,84
    ]
})

st.subheader("Dataset")

st.dataframe(df)

st.subheader("Statistik Deskriptif")

st.write(df["Nilai"].describe())

st.metric("Mean", round(df["Nilai"].mean(),2))
st.metric("Median", round(df["Nilai"].median(),2))
st.metric("Standar Deviasi", round(df["Nilai"].std(),2))
st.metric("Varians", round(df["Nilai"].var(),2))

st.subheader("Grafik Batang")
st.bar_chart(df.set_index("Mahasiswa"))

st.subheader("Grafik Garis")
st.line_chart(df.set_index("Mahasiswa"))

st.subheader("Histogram")

hist = np.histogram(df["Nilai"], bins=5)
hist_df = pd.DataFrame({
    "Interval": [f"{round(hist[1][i],1)}-{round(hist[1][i+1],1)}" for i in range(len(hist[0]))],
    "Frekuensi": hist[0]
})

st.bar_chart(hist_df.set_index("Interval"))
