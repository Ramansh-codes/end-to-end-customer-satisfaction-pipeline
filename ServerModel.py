import mlflow
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify

app = Flask(__name__)

model_uri = r"C:\Users\raman\AppData\Roaming\zenml\local_stores\64c1e9e2-3c75-485a-9b4b-371fc3cc1e7f\mlruns\932567388180947690\f9c33cef41354027b48b09718286caa1\artifacts\model"

print("Loading model...")
model = mlflow.pyfunc.load_model(model_uri)
print("Model loaded!")

@app.route("/invocations", methods=["POST"])
def predict():
    data = request.get_json()
    df = pd.DataFrame(data["dataframe_records"])
    predictions = model.predict(df)
    return jsonify({"predictions": predictions.tolist()})

@app.route("/ping", methods=["GET"])
def ping():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)