import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import sqlite3

# st.title("My First Dashboard")

# st.write("Hello Data Engineering World!")

# # Extract
# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url)

# data = response.json()

# # Transform
# df = pd.DataFrame(data)

# df = df[["name", "email", "phone"]]
# df["sales"] = [100, 200, 150, 300, 250, 180, 120, 400, 350, 275]
# df["expenses"] = [60, 130, 90, 210, 175, 120, 80, 280, 240, 190]

# # Load
# # st.write(df)
# # st.bar_chart(df["sales"])
# # st.bar_chart(df["expenses"])

# # fig = px.bar(
# #     df,
# #     x="name",
# #     y="sales",
# #     title="User Sales"
# # )

# # st.plotly_chart(fig)

# # fig1 = px.line(
# #     df,
# #     x="name",
# #     y="sales",
# #     title="User sales"
# # )

# # st.plotly_chart(fig1)

# # fig2 = px.pie(
# #     df,
# #     values="sales",
# #     names="name",
# #     title="User sales"
# # )

# # st.plotly_chart(fig2)

# # fig3 = px.bar(
# #     df,
# #     x="name",
# #     y="expenses",
# #     title="User expenses"
# # )

# # st.plotly_chart(fig3)

# search = st.text_input("Search by name")

# # text_input() - this create an input box | where users can type

# if search:
#     df = df[df["name"].str.contains(search, case=False)]

# # df["name"].str.contains()
# # Check if the name contains this text

# st.write(df)

# total_sales = df["sales"].sum()

# st.metric("Total Sales", total_sales)

# selected_user = st.selectbox(
#     "Choose User",
#     df["name"]
# )

# filtered_df = df[df["name"] == selected_user]

# st.write(filtered_df)

# fig = px.bar(
#     df,
#     x="name",
#     y="sales",
#     title="Sales Per User"
# )

# st.plotly_chart(fig)

# avg_sales = round(df["sales"].mean(), 2)

# df["profit"] = df["sales"] - df["expenses"]

# fig1 = px.pie(
#     df,
#     values="sales",
#     names="name",
#     title="Average Sales"
# )

# st.metric("Average_Sales", avg_sales)

st.title("SQL Dashboard")

# Connect to database
connection = sqlite3.connect("dashboard.db")

search = st.text_input("Search User")

# SQL query
# query = "SELECT * FROM users"
query = f"""
SELECT * FROM users
WHERE name LIKE '%{search}%'
"""

# Load into pandas
df = pd.read_sql(query, connection)

if search:
    df = df[df["name"].str.contains(search, case=False)]

# Show table
st.write(df)

# Metric
total_sales = df["sales"].sum()

st.metric("Total Sales", total_sales)

# Chart

fig = px.bar(
    df,
    x="name",
    y="sales",
    title="Sales Per User"
)

st.plotly_chart(fig)