from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

db_host = os.getenv("DB_HOST", "db")

def get_connection():
    return mysql.connector.connect(
        host=db_host,
        user="root",
        password="rootpass",
        database="testdb"
    )

@app.route("/")
def hello():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS visits (count INT)")
    cursor.execute("SELECT count FROM visits")
    row = cursor.fetchone()

    if row:
        count = row[0] + 1
        cursor.execute("UPDATE visits SET count=%s", (count,))
    else:
        count = 1
        cursor.execute("INSERT INTO visits VALUES (1)")

    conn.commit()
    cursor.close()
    conn.close()

    return f"Hello! You have visited {count} times."

if __name__ == "__main__":
    time.sleep(10)  # wait for DB
    app.run(host="0.0.0.0", port=5000)
