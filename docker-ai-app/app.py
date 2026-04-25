import time
import mysql.connector

while True:
    try:
        conn = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="testdb"
        )
        print("Connected to DB ✅")
        break
    except:
        print("Waiting for DB...")
        time.sleep(3)