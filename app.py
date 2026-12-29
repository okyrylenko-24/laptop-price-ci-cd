from pathlib import Path

import joblib
from flask import Flask, request, jsonify


app = Flask(__name__)

model_path = Path(__file__).with_name("model.joblib")
regressor = joblib.load(model_path)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    cpu = data.get("cpu")
    ram = data.get("ram")
    storage = data.get("storage")
    gpu = data.get("gpu")

    if (
        not isinstance(cpu, str) or not cpu.strip()
        or not isinstance(gpu, str) or not gpu.strip()
        or type(ram) is not int or ram <= 0
        or type(storage) is not int or storage <= 0
    ):
        return jsonify({"error": "Invalid laptop configuration"}), 400

    laptop = {
        "CPU": cpu,
        "RAM": ram,
        "Storage": storage,
        "GPU": gpu
    }

    price = float(regressor.predict([laptop])[0])

    return jsonify({
        "price": round(price, 2),
        "currency": "EUR"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)