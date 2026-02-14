from flask import Flask, render_template, request
import pandas as pd
import pickle
import io
import base64
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns

matplotlib.use("Agg")  # Non-GUI backend


from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

app = Flask(__name__)

# ================= LOAD DATA & MODEL =================
df = pd.read_csv("dataset.csv")

with open("model_rfff.pkl", "rb") as f:
    model = pickle.load(f)


# ================= MAIN PAGE =================
@app.route("/")
def main():
    return render_template("main.html")


# ================= MENU PAGE =================
@app.route("/menu")
def menu():
    return render_template("menu.html")


# ================= HOME PAGE =================
@app.route("/home")
def home():
    return render_template("home.html")


# ================= DASHBOARD (ML GRAPHS + METRICS) =================
@app.route("/dashboard")
def dashboard():
    # Features & Target
    X = df[
        [
            "Temperature (°C)",
            "Machine Speed (RPM)",
            "Production Quality Score",
            "Vibration Level (mm/s)",
        ]
    ]
    y = df["Energy Consumption (kWh)"]

    # Train-test split (for evaluation only)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Predictions
    y_pred = model.predict(X_test)
    residuals = y_test - y_pred

    # ================= METRICS (FIXED) =================
    r2 = round(r2_score(y_test, y_pred), 3)
    mae = round(mean_absolute_error(y_test, y_pred), 3)
    rmse = round(np.sqrt(mean_squared_error(y_test, y_pred)), 3)

    # ================= GRAPH 1: Actual vs Predicted =================
    plt.figure(figsize=(5, 5))
    plt.scatter(y_test, y_pred, alpha=0.6)
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--")
    plt.xlabel("Actual Energy (kWh)")
    plt.ylabel("Predicted Energy (kWh)")
    plt.title("Actual vs Predicted Energy")
    buf1 = io.BytesIO()
    plt.savefig(buf1, format="png", bbox_inches="tight")
    plt.close()
    plot1 = base64.b64encode(buf1.getvalue()).decode()

    # ================= GRAPH 2: Residual Distribution =================
    plt.figure(figsize=(5, 4))
    sns.histplot(residuals, kde=True)
    plt.xlabel("Prediction Error (kWh)")
    plt.title("Residual Error Distribution")
    buf2 = io.BytesIO()
    plt.savefig(buf2, format="png", bbox_inches="tight")
    plt.close()
    plot2 = base64.b64encode(buf2.getvalue()).decode()

    # ================= GRAPH 3: Feature Importance =================
    importance_df = pd.DataFrame(
        {"Feature": X.columns, "Importance": model.feature_importances_}
    ).sort_values(by="Importance", ascending=False)

    plt.figure(figsize=(5, 4))
    sns.barplot(x="Importance", y="Feature", data=importance_df)
    plt.title("Feature Importance")
    buf3 = io.BytesIO()
    plt.savefig(buf3, format="png", bbox_inches="tight")
    plt.close()
    plot3 = base64.b64encode(buf3.getvalue()).decode()

    # KPI values
    avg_energy = round(y.mean(), 2)
    max_energy = round(y.max(), 2)

    return render_template(
        "dashboard.html",
        avg_energy=avg_energy,
        max_energy=max_energy,
        r2=r2,
        mae=mae,
        rmse=rmse,
        plot1=plot1,
        plot2=plot2,
        plot3=plot3,
    )


# ================= PREDICT =================
@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None
    level = None
    recommendation = None

    if request.method == "POST":
        try:
            temp = float(request.form["temperature"])
            speed = float(request.form["speed"])
            quality = float(request.form["quality"])
            vibration = float(request.form["vibration"])

            input_df = pd.DataFrame(
                [
                    {
                        "Temperature (°C)": temp,
                        "Machine Speed (RPM)": speed,
                        "Production Quality Score": quality,
                        "Vibration Level (mm/s)": vibration,
                    }
                ]
            )

            prediction = round(float(model.predict(input_df)[0]), 2)

            # ===== INDUSTRIAL RULES =====
            if prediction <= 1.25:
                level = "Low"
                recommendation = "Use machine"
            elif prediction <= 1.60:
                level = "Medium"
                recommendation = "Optimize"
            else:
                level = "High"
                recommendation = "Do not use"

        except ValueError as err:
            print("Input error:", err)

    return render_template(
        "predict.html",
        prediction=prediction,
        level=level,
        recommendation=recommendation,
    )


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)
