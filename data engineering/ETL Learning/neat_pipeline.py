import requests
import pandas as pd
import sqlite3
import logging

logging.basicConfig(level=logging.INFO)

logging.info("Pipeline started")

def extract_data():
    try:
        print("Extracting data...")

        url = "https://jsonplaceholder.typicode.com/users"

        response = requests.get(url)

        data = response.json()

        df = pd.DataFrame(data)

        return df
    except Exception as error:
        print("Error during extraction:")
        print(error)



def transform_data(df):
    print("Transforming data...")

    df = df[["name", "email", "phone"]]

    return df

def load_data(df):
    print("Loading data...")

    connection = sqlite3.connect("users2.db")

    df.to_sql("users2", connection, if_exists="replace", index=False)

    print("Load complete!")

    print("ETL pipeline finished!")


df = extract_data()

df = transform_data(df)

load_data(df)

# connection = sqlite3.connect("users2.db")


# cursor = connection.cursor()

# db = cursor.execute("SELECT * FROM users2")

# for row in db:
#     print(row)
