import streamlit as st
import requests
import pandas as pd
import sqlite3
import plotly.express as px

print("Running ETL...")

# EXTRACT
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

# TRANSFORM
df = pd.DataFrame(data)

df = df[["name", "email", "phone"]]

df["sales"] = [100, 200, 150, 300, 250, 180, 120, 400, 350, 275]

# LOAD
connection = sqlite3.connect("dashboard.db")

df.to_sql(
    "users",
    connection,
    if_exists="replace",
    index=False
)

print("ETL Complete!")