from flask import Flask, request, jsonify
import model

app = Flask(__name__)

@app.route("/predict", methods=["GET"])
def predict():
    country = request.args.get("country")
    if country:
        result = model.predict_for_country(country)
    else:
        result = model.predict_all()
    return jsonify(result)

@app.route("/metrics", methods=["GET"])
def metrics():
    return jsonify({"rmse": 0.123, "mae": 0.098})

@app.route("/health", methods=["GET"])
def health():
    return "API is healthy", 200

if __name__ == "__main__":
    app.run(debug=True)
