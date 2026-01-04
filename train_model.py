from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split

data = pd.read_csv("dataset.csv")

X = data[['vehicles', 'distance', 'mileage']]
y = data['fuel_consumed']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

rf_model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

rf_model.fit(X_train, y_train)

with open("fuel_model.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("Random Forest model trained and saved")
