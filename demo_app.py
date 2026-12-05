import streamlit as st
import pandas as pd

st.title("タイムテーブル修正app(デモ)")
st.write("csvファイルを読み込む。")

# ファイルをアップロードする
uploaded_file = st.file_uploader("バンド一覧のcsvファイルを入れてください。",type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    #st.dataframe(df.columns) #見出しの名前表示
    # 出演可能日を挙げる
    date = st.multiselect("日程を選択してください。",[25,26,27])
    ng_date = (df["NG日"]
                 .fillna("")
                 .str.normalize("NFKC")# 全角から半角
                 .str.replace(r"\d+月","", regex=True)#12月の12を削除
                 .str.replace(r"\d+/","", regex=True)
    )

    st.success("読み込みに成功")
    st.write(ng_date) # 半角になったかのチェック

    #出演可能バンドのリストアップ
    for d in date:
        is_ng = df["NG日"].str.contains(str(d))
        st.subheader(f"12月{d}日に出演可能バンド")
        st.dataframe(df[~is_ng][["バンド名","NG日"]])

    