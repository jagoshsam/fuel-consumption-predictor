from flask import Flask, render_template, request
from model import predict_fuel

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        vehicles = float(request.form["vehicles"])
        distance = float(request.form["distance"])
        mileage = float(request.form["mileage"])
        price = float(request.form["price"])

        # Normal calculation (math)
        calculated_fuel = (vehicles * distance) / mileage

        # ML prediction (must pass calculated_fuel also!)
        ml_fuel = predict_fuel(
            vehicles,
            distance,
            mileage,
            calculated_fuel
        )

        # Cost estimation
        cost = ml_fuel * price

        return render_template(
            "result.html",
            calculated_fuel=round(calculated_fuel, 2),
            ml_fuel=round(ml_fuel, 2),
            cost=round(cost, 2)
        )

    return render_template("predict.html")


if __name__ == "__main__":
    app.run(debug=True)
