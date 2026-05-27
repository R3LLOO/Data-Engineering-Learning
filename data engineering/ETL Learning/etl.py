import requests
import pandas as pd
import datetime
import sqlite3

print("Running ETL Pipeline...")

# EXTRACT
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data)

# TRANSFORM
df = df[["name", "email", "phone"]]

# LOAD
connection = sqlite3.connect("users.db")

df.to_sql("users", connection, if_exists="replace", index=False)

print("ETL Complete!")

print("ETL started at:", datetime.datetime.now())
