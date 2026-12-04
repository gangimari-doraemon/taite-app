import streamlit as st
import pandas as pd

st.title("タイテ調整app（試作）")
st.write("Hello, world, CVSファイルを読み込む")

# cvsファイルの読み込み
uploaded_file = st.file_uploader("バンド一覧のcvs",type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("読み込みに成功")
    st.dataframe(df)