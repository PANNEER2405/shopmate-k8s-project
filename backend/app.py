from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql
import os

app = Flask(__name__)
CORS(app)

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def get_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/health")
def health():
    return "OK", 200

@app.route("/customers", methods=["POST"])
def add_customer():
    data = request.json
    name = data.get("name")

    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO customers(name) VALUES(%s)", (name,))
        conn.commit()
    conn.close()

    return jsonify({"message": "Customer saved successfully"})

@app.route("/customers", methods=["GET"])
def get_customers():
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM customers ORDER BY id DESC")
        customers = cur.fetchall()
    conn.close()

    return jsonify(customers)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
