import pickle
import numpy as np

with open("fuel_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_fuel(vehicles, distance, mileage, calculated_fuel):
    X = np.array([[vehicles, distance, mileage]])
    prediction = model.predict(X)[0]

    # Safety rules (domain knowledge)
    if prediction < 0:
        prediction = 0

    # Allow ML to vary only ±30% of calculated value
    upper_limit = calculated_fuel * 1.3
    lower_limit = calculated_fuel * 0.7

    prediction = min(max(prediction, lower_limit), upper_limit)

    return round(prediction, 2)
