# ================= TRAIN MODEL (RANDOM FOREST) =================

import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.dummy import DummyRegressor

# ================= LOAD DATA =================
df = pd.read_csv("dataset.csv")

# ================= FEATURES & TARGET =================
X = df[
    [
        "Temperature (°C)",
        "Machine Speed (RPM)",
        "Production Quality Score",
        "Vibration Level (mm/s)",
    ]
]

y = df["Energy Consumption (kWh)"]

# ================= TRAIN-TEST SPLIT =================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ================= BASELINE MODEL =================
baseline = DummyRegressor(strategy="mean")
baseline.fit(X_train, y_train)
baseline_pred = baseline.predict(X_test)
baseline_r2 = r2_score(y_test, baseline_pred)

# ================= RANDOM FOREST MODEL =================
rf_model = RandomForestRegressor(
    n_estimators=300,
    max_depth=15,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)

# ================= PREDICTION =================
y_pred = rf_model.predict(X_test)

# ================= METRICS =================
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# ================= RESULTS =================
print("\n📊 BASELINE PERFORMANCE")
print("Baseline R² :", round(baseline_r2, 4))

print("\n🌲 RANDOM FOREST PERFORMANCE")
print("MAE :", round(mae, 4))
print("MSE :", round(mse, 4))
print("R²  :", round(r2, 4))

# ================= SAVE MODEL =================
with open("model_rfff.pkl", "wb") as f:
    pickle.dump(rf_model, f)

print("\n✅ model_rfff.pkl saved successfully")
