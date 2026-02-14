# ⚡ Industrial Energy Consumption Prediction System

A Machine Learning-based web application that predicts industrial machine energy consumption using operating parameters and provides real-time risk-level recommendations.

---

## 📌 Project Overview

This project predicts **Energy Consumption (kWh)** of industrial machines based on key operating parameters.  

The system uses **Random Forest Regression** for prediction and is deployed using **Flask** with an interactive ML dashboard.

---

## 🎯 Problem Statement

Industries face challenges such as:

- High electricity costs  
- Inefficient machine performance  
- Sudden energy spikes  
- Lack of predictive monitoring  

This system helps industries **predict energy usage in advance** and make better operational decisions.

---

## 📊 Dataset Description

The dataset contains the following machine operating parameters:

- 🌡 **Temperature (°C)**
- ⚙ **Machine Speed (RPM)**
- 📈 **Production Quality Score**
- 🔧 **Vibration Level (mm/s)**

### 🎯 Target Variable:
- ⚡ **Energy Consumption (kWh)**

---

## 🧠 Machine Learning Model

### Algorithm Used
- 🌲 Random Forest Regressor

### Why Random Forest?
- Handles nonlinear relationships
- Reduces overfitting
- Provides feature importance
- Performs well on industrial datasets

---

## 📈 Model Evaluation Metrics

- **R² Score** – Measures model accuracy
- **MAE (Mean Absolute Error)** – Average prediction error
- **RMSE (Root Mean Square Error)** – Penalizes large errors

---

## 🏭 Industrial Classification Logic

After prediction, energy is categorized into risk levels:

| Predicted Energy (kWh) | Level   | Recommendation |
|------------------------|---------|---------------|
| ≤ 1.25                 | Low     | ✅ Use Machine |
| 1.25 – 1.60            | Medium  | ⚠ Optimize |
| > 1.60                 | High    | ❌ Do Not Use |

---

## 📊 Dashboard Features

The dashboard displays:

- ✔ Average Energy Usage  
- ✔ Maximum Energy Usage  
- ✔ Model Accuracy Metrics (R², MAE, RMSE)  
- ✔ Actual vs Predicted Graph  
- ✔ Residual Error Distribution  
- ✔ Feature Importance Visualization  

---

## 🏗 Project Structure

# ⚡ Industrial Energy Consumption Prediction System

A Machine Learning-based web application that predicts industrial machine energy consumption using operating parameters and provides real-time risk-level recommendations.

---

## 📌 Project Overview

This project predicts **Energy Consumption (kWh)** of industrial machines based on key operating parameters.  

The system uses **Random Forest Regression** for prediction and is deployed using **Flask** with an interactive ML dashboard.

---

## 🎯 Problem Statement

Industries face challenges such as:

- High electricity costs  
- Inefficient machine performance  
- Sudden energy spikes  
- Lack of predictive monitoring  

This system helps industries **predict energy usage in advance** and make better operational decisions.

---

## 📊 Dataset Description

The dataset contains the following machine operating parameters:

- 🌡 **Temperature (°C)**
- ⚙ **Machine Speed (RPM)**
- 📈 **Production Quality Score**
- 🔧 **Vibration Level (mm/s)**

### 🎯 Target Variable:
- ⚡ **Energy Consumption (kWh)**

---

## 🧠 Machine Learning Model

### Algorithm Used
- 🌲 Random Forest Regressor

### Why Random Forest?
- Handles nonlinear relationships
- Reduces overfitting
- Provides feature importance
- Performs well on industrial datasets

---

## 📈 Model Evaluation Metrics

- **R² Score** – Measures model accuracy
- **MAE (Mean Absolute Error)** – Average prediction error
- **RMSE (Root Mean Square Error)** – Penalizes large errors

---

## 🏭 Industrial Classification Logic

After prediction, energy is categorized into risk levels:

| Predicted Energy (kWh) | Level   | Recommendation |
|------------------------|---------|---------------|
| ≤ 1.25                 | Low     | ✅ Use Machine |
| 1.25 – 1.60            | Medium  | ⚠ Optimize |
| > 1.60                 | High    | ❌ Do Not Use |

---

## 📊 Dashboard Features

The dashboard displays:

- ✔ Average Energy Usage  
- ✔ Maximum Energy Usage  
- ✔ Model Accuracy Metrics (R², MAE, RMSE)  
- ✔ Actual vs Predicted Graph  
- ✔ Residual Error Distribution  
- ✔ Feature Importance Visualization  

---

## 🏗 Project Structure

project/
│
├── app.py
├── train_model.py
├── dataset.csv
├── model_rfff.pkl
├── templates/
│ ├── main.html
│ ├── menu.html
│ ├── home.html
│ ├── dashboard.html
│ └── predict.html


---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt

2️⃣ Train the Model
python train_model.py

3️⃣ Run the Flask App
python app.py

4️⃣ Open in Browser
http://127.0.0.1:5000

---
🔥 Challenges Faced

During the development of this project, several practical and technical challenges were addressed:

📊 Dataset tuning and threshold calibration

🔁 Handling nonlinear relationships between features

🎯 Improving model accuracy and reducing error

⚙ Flask deployment and environment configuration

📈 Designing and enhancing dashboard visualizations

🧠 Balancing ML performance with industrial logic rules

--- 
🚀 Applications

This system can be applied in:

🏭 Industrial Energy Optimization

🤖 Smart Manufacturing Systems

🔧 Predictive Maintenance Solutions

💰 Energy Cost Reduction Strategies

🎓 Academic Machine Learning Deployment Projects

---
🛠 Technologies Used
Category	Tools
Programming	Python
Web Framework	Flask
Machine Learning	Scikit-learn (Random Forest)
Data Handling	Pandas, NumPy
---
Visualization	Matplotlib, Seaborn
Frontend	HTML, CSS
👩‍💻 Author

Yaparla Bhargavi
B.Tech – Computer Science & Engineering (Data Science)
