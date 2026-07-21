# 🌾 Sustainable Farming Recommendation System

An interactive decision-support tool that helps farmers make data-driven, sustainable choices around **crop rotation, fertilizer use, pest management, irrigation, and yield forecasting** — built with a machine learning backend and a Streamlit dashboard front end.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B)
![scikit--learn](https://img.shields.io/badge/scikit--learn-RandomForest-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Overview

Modern farming decisions — what to plant next, how much fertilizer to use, when to switch irrigation methods — are often made on intuition rather than data. This project combines a **synthetic agricultural dataset**, a **Random Forest yield-prediction model**, and a set of **rule-based recommendation engines** into a single Streamlit application that gives farmers actionable, sustainability-focused guidance in one place.

## ✨ Features

| Module | What it does |
|---|---|
| 🌱 **Crop Rotation Advisor** | Recommends the next crop based on the current crop and a 3-season planting history, and scores rotation diversity |
| 🌿 **Fertilizer Management** | Flags soil health issues (low organic matter, acidic/alkaline pH) and suggests organic alternatives to chemical fertilizers with estimated transition timelines |
| 🐛 **Pest Management** | Recommends organic/IPM alternatives to current pesticide use, tailored to crop and season |
| 💧 **Water Management** | Evaluates irrigation efficiency by method (drip, sprinkler, flood, etc.) and compares actual usage against crop-specific water requirements |
| 🌦️ **Weather & Water Quality Impact** | Models how temperature, rainfall, irrigation water pH, and salinity affect crop performance |
| 📊 **Yield Prediction** | A Random Forest regression model trained on farm, soil, and environmental features predicts expected yield per acre and in total |
| 📈 **Interactive Dashboards** | Plotly gauges and charts visualize soil health, irrigation efficiency, and predicted yield in real time |

## 🏗️ Architecture

```
sustainable_farming_dataset.csv   →  synthetic dataset (10 crops, soil/irrigation/season variety)
        │
        ▼
dataset.py                        →  dataset generation & feature engineering
        │
        ▼
integrated_farm_recommendations.py →  core engine: model training (RandomForest),
                                       recommendation logic, weather/water assessment
        │
        ▼
app.py (Streamlit)                →  3-tab UI: Farm Input → Recommendations → Analytics
```

**Tech stack:** Python · Streamlit · scikit-learn (RandomForestRegressor / RandomForestClassifier) · pandas · NumPy · Plotly · joblib

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip

### Installation

```bash
git clone https://github.com/shaikhmazz/sustainable-farming-advisor.git
cd sustainable-farming-advisor
pip install -r requirements.txt
```

### Run the app

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## 📂 Project Structure

```
├── app.py                              # Streamlit dashboard (main entry point)
├── integrated_farm_recommendations.py  # ML model training + recommendation engines
├── dataset.py                          # Synthetic dataset generator
├── sustainable_farming_dataset.csv     # Training data
├── label_encoders.joblib               # Persisted label encoders
├── requirements.txt
└── README.md
```

## 🖥️ How It Works

1. **Input** — Enter farm details: current and previous crops, soil type, season, organic matter, pH, fertilizer/pesticide type, irrigation method, farm area, and current weather/water conditions.
2. **Generate Recommendations** — The app runs the input through the trained models and rule engines.
3. **Review Results** — Get a recommended next crop, a rotation diversity score, fertilizer/pesticide transition plans, irrigation efficiency insights, and a predicted yield — all visualized with interactive gauges and charts.

## 📊 Dataset

The model is trained on a synthetic dataset of ~4,500 farm records covering 10 crop types, 5 soil types, 5 irrigation methods, and 3 growing seasons, with engineered features for rotation health, water/fertilizer/pesticide usage, and an overall sustainability score.

## 🔮 Future Improvements

- Replace synthetic data with real agricultural datasets for improved model accuracy
- Add authentication and persistent user farm profiles
- Containerize the app and deploy to a cloud platform for public access
- Add automated testing and a CI pipeline for model retraining

## 📄 License

This project is licensed under the MIT License.
