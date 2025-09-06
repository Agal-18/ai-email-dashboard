import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv(r"C:\Users\agaly\Downloads\68b1acd44f393_Sample_Support_Emails_Dataset.csv")

st.title("📧 AI-Powered Communication Assistant")

keywords = ["support", "help", "request", "query"]
filtered_df = df[df['subject'].str.lower().str.contains('|'.join(keywords))]

st.subheader("Filtered Support Emails")
st.dataframe(filtered_df)

st.subheader("📊 Analytics & Stats")
st.metric("Total Emails", len(df))
st.metric("Filtered Support Emails", len(filtered_df))


fig = px.histogram(filtered_df, x="sent_date", title="Emails per Date")
st.plotly_chart(fig)
