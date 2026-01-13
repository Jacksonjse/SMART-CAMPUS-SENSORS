from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route("/sensor-data")
def sensor_data():
    return jsonify({
        "temperature": random.randint(20, 40),
        "humidity": random.randint(30, 80)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6001)
