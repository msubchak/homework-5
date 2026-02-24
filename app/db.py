import psycopg2
from app.mini_orm import BaseModel
import os


conn = psycopg2.connect(
    database=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host=os.getenv("POSTGRES_HOST_LOCAL"),
    port=os.getenv("POSTGRES_PORT")
)

db = BaseModel(
    "currency",
    {"id": "SERIAL", "currency": "VARCHAR(155)", "rate": "FLOAT"},
    conn
)
