
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

st.set_page_config(page_title="Professional Data Mining Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("avenged_songs.csv")

df = load_data()

st.title("📊 Professional Data Mining Dashboard")
st.markdown("Dashboard siap deploy ke Streamlit Cloud dan GitHub")

# Sidebar
st.sidebar.header("Filter Data")
all_cols = df.columns.tolist()

if len(all_cols) > 0:
    selected_cols = st.sidebar.multiselect(
        "Pilih Kolom",
        all_cols,
        default=all_cols[:min(5, len(all_cols))]
    )
else:
    selected_cols = []

# KPI
col1, col2, col3 = st.columns(3)
col1.metric("Jumlah Baris", len(df))
col2.metric("Jumlah Kolom", len(df.columns))
col3.metric("Missing Value", int(df.isna().sum().sum()))

st.divider()

# Dataset Preview
st.subheader("Dataset Preview")
st.dataframe(df[selected_cols] if selected_cols else df, use_container_width=True)

# Statistik
numeric_cols = df.select_dtypes(include="number").columns.tolist()

if numeric_cols:
    st.subheader("Statistik Deskriptif")
    st.dataframe(df[numeric_cols].describe(), use_container_width=True)

    st.subheader("Distribusi Data")
    feature = st.selectbox("Pilih Variabel", numeric_cols)

    fig = px.histogram(df, x=feature, marginal="box")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Korelasi")
    corr = df[numeric_cols].corr()

    heatmap = ff.create_annotated_heatmap(
        z=corr.values,
        x=list(corr.columns),
        y=list(corr.index),
        annotation_text=round(corr,2).values,
        showscale=True
    )
    st.plotly_chart(heatmap, use_container_width=True)

# Kategorikal
cat_cols = df.select_dtypes(exclude="number").columns.tolist()

if cat_cols:
    st.subheader("Analisis Kategori")
    cat = st.selectbox("Pilih Kolom Kategori", cat_cols)

    vc = df[cat].value_counts().head(15)

    fig = px.bar(
        x=vc.index,
        y=vc.values,
        labels={"x": cat, "y": "Jumlah"}
    )
    st.plotly_chart(fig, use_container_width=True)

# Download
st.subheader("Download Dataset")
csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "📥 Download CSV",
    csv,
    "dataset_export.csv",
    "text/csv"
)

st.success("Dashboard berhasil dijalankan.")
