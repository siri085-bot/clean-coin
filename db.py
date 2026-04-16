import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clean_coin"
)

print("Connected Successfully!")