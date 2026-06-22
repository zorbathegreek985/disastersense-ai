import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("data/historical_floods.csv")

X = df[
    [
        "rainfall",
        "humidity",
        "terrain_risk",
        "flood_frequency"
    ]
]

y = df["risk_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    predictions
)

print("MAE:", mae)

joblib.dump(
    model,
    "models/flood_model.pkl"
)

print("Model Saved")