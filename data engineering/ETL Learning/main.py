import pandas as pd
import os
import requests
import sqlite3


# Get the directory where main.py is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build the full path to sales.csv
# sales_csv_path = os.path.join(script_dir, "sales.csv")
students_json_path = os.path.join(script_dir, "students.json")

# print(script_dir)

# data = {
#     "Name": ["Sam", "Lily", "John"],
#     "Age": [10,12,11]
# }

# df = pd.DataFrame(data) A dataframe is a table

# Extract

# df = pd.read_csv(sales_csv_path) # This opens a csv file and turns it into a table

# print("Original: ")
# print(df)

# # Transform

# # amount with null values given a 0 value
# df["amount"] = df["amount"].fillna(0) # df["amount"] means give me the amount column
#                                          # fillna(0) means if something is empty, replace it with 0
 

# # this capitalizes lower case values
# df["city"] = df["city"].str.upper() # MAKE EVERYTHING UPPERCASE

# print("\nNew data:")
# print(df)

# # Load

# df.to_csv("clean_sales.csv", index=False)
# print("\nData Saved!")

# Important Pandas Things to Know

# View first rows

# print(df.head()) # Shows the first 5 rows

# Get column names
# print(df.columns)

# Get information about data
# print(df.info())

# Tells you:
# number of rows
# column names
# missing values

# Select one column
# print(df["name"])

# Select rows
# print(df[df["amount"] > 100])
# Show rows where amount is bigger than 100

# df["tax"] = df["amount"] + df["amount"] * 0.15

# print(df)

# Extract
# df = pd.read_json(students_json_path)

# Transform
# df["city"] = df["city"].str.upper()

# df["age_next_year"] = df["age"] + 1

# print(df)

# Load
# df.to_json("clean_students.json", orient="records", indent=4)
# orient saves each row as its own object
# indent=4 makes it readable
# without it
# {"name": "Sam","age": 10}
# with it
# {
#        "name": "Sam",
#        "age": 10
# }

# df["Grade"] = "A"

# print(df["Grade"])

# Extract
# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url) # requests.get(url) means go to this website/API and ask for data
#  This is also called a get request

# data = response.json() # Convert the API response into Python data

# df = pd.DataFrame(data)

# print("Original Data:")
# print(df)

# Transform

# df = df[["name", "email", "phone"]] # Keep only these columns

# print("\nCleaned Data:")
# print(df)

# Load
# df.to_csv("users.csv", index=False)

# print("\nAPI ETL Complete")

connection = sqlite3.connect("school.db")

# print("Database created!")

cursor = connection.cursor()

# Think of cursor as a robot finger pointing at the database

# cursor.execute("""
# CREATE TABLE students (
#     id INTEGER,
#     name TEXT,
#     age INTEGER
# )
# """)

# cursor.execute("""
# INSERT INTO students VALUES (1, 'Sam', 10)
# """)

# connection.commit() # Saves changes

# results = cursor.execute("SELECT * FROM students")

# for row in results:
#     print(row)

# Extract
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url) # requests.get(url) means go to this website/API and ask for data
#  This is also called a get request

data = response.json() # Convert the API response into Python data

df = pd.DataFrame(data)

# Transform

df = df[["name", "email", "phone"]] # Keep only these columns

print(df)

# Load

connection = sqlite3.connect("users.db")

df.to_sql("users", connection, if_exists="replace", index=False)
# to_sql() takes your pandas DataFrame and puts it directly into SQL

print("\nData loaded into database!")
