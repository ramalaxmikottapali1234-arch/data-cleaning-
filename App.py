import streamlit as st
import pandas as pd

st.title("Data Cleaning Project")
st.write("Messy Dataset - Clean Chesam!")
df = pd.read_csv("cleaned_data.csv")
st.write("Cleaned Data:")
st.dataframe(df)
st.write("Rows:", len(df))
st.write("Chart: Age")
st.bar_chart(df[["Age"]])
st.write("Chart: Gender")
st.bar_chart(df["Gender"].value_counts())

st.download_button("Download Cleaned Data", df.to_csv(index=False), "cleaned_data.csv", "text/csv")
