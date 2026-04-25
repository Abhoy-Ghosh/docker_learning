import mysql.connector

conn = mysql.connector.connect(
    host="db",
    user="root",
    password="root",
    database="testdb"
)

cursor = conn.cursor()
cursor.execute("SELECT 'Hello from MySQL in Docker!")
result = cursor.fetchone()

print(result)