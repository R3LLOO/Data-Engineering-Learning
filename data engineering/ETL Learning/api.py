from fastapi import FastAPI
import requests
import pandas as pd

app = FastAPI() # Create my API application

@app.get("/")
def home():
    return {"message": "Hello ETL World!"}

def get_data():

    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data)

    df = df[["name", "email", "phone"]]

    return df

def get_emails():

    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data)

    df = df[["email"]]

    return df

@app.get("/users")
def users():

    df = get_data()

    return df.to_dict(orient="records")
# df.to_dict(orient="records") means converting DataFrame into JSON-friendly format, because APIs only return JSON

@app.get("/emails")
def emails():

    df = get_emails()

    return df.to_dict(orient="records")