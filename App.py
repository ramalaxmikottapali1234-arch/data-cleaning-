import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Data Cleaning Project")
st.write("Messy Dataset - Clean Chesam!")
df = pd.read_csv("cleaned_data.csv")
st.write("Cleaned Data:")
st.dataframe(df)
st.write("Rows:", len(df))
st.write("Chart:")
st.bar_chart(df[["Age"]])
st.write("Pie Chart: Gender")
fig, ax = plt.subplots()
ax.pie(df["Gender"].value_counts(), labels=df["Gender"].unique(), autopct='%1.1f%%')
st.pyplot(fig)
