from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("sensor.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        value INTEGER
    )
    """)

    conn.commit()
    conn.close()


@app.route('/')
def home():
    return "AI Anomaly Detection Backend Running"


@app.route('/detect', methods=['POST'])
def detect():

    data = request.json
    value = data["value"]

    conn = sqlite3.connect("sensor.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO sensor_data(value) VALUES(?)",(value,))
    conn.commit()
    conn.close()

    if value > 70:
        result = "Anomaly detected"
    else:
        result = "Normal data"

    return jsonify({
        "value": value,
        "result": result
    })


# 👇 YE CODE YAHAN ADD KARNA HAI
@app.route('/data')
def get_data():

    conn = sqlite3.connect("sensor.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sensor_data")
    rows = cursor.fetchall()

    conn.close()

    return jsonify(rows)


init_db()

if __name__ == "__main__":
    app.run(debug=True)