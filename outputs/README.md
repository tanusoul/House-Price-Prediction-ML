# 🏠 House Price Prediction using Machine Learning

## 📌 Overview
This project is an end-to-end Machine Learning application that predicts house prices based on key property features such as area, number of bedrooms, bathrooms, age, and location.

It combines:
- 📊 Data Analysis & Visualization  
- 🤖 Machine Learning (Regression Models)  
- ⚡ FastAPI Backend (for predictions)  
- 🎛 Interactive Dashboard (Streamlit UI)  

The goal is to simulate how real-world real estate platforms estimate property prices.

---

## 🎯 Problem Statement
House pricing is influenced by multiple factors and is often inconsistent when done manually.  
This project builds a data-driven system to:

- Predict house prices accurately  
- Help buyers avoid overpaying  
- Help sellers set competitive prices  
- Assist businesses in decision-making  

---

## 🛠 Tech Stack
- **Python**
- **Pandas, NumPy** (Data Processing)
- **Matplotlib, Seaborn** (Visualization)
- **Scikit-learn** (Machine Learning)
- **Random Forest Regressor**
- **FastAPI** (Backend API)
- **Streamlit** (Interactive Dashboard)
- **Joblib** (Model Saving)

---

## 📁 Project Structure
House-Price-Prediction/
│
├── data/
│ └── housing_data.csv
│
├── src/
│ ├── main.py # ML pipeline (EDA + training)
│ ├── app.py # FastAPI backend
│ └── dashboard.py # Streamlit UI
│
├── models/
│ └── house_price_model.pkl
│
├── images/
│ ├── price_distribution.png
│ ├── area_vs_price.png
│ ├── bedrooms_vs_price.png
│ ├── correlation_heatmap.png
│ ├── actual_vs_predicted.png
│ ├── predicted_price.png
│ └── streamlit_UI.png
│
├── requirements.txt
└── README.md


---

## ⚙️ Features

- ✔ Synthetic dataset generation (real-world simulation)  
- ✔ Data cleaning & preprocessing  
- ✔ Exploratory Data Analysis (EDA)  
- ✔ Feature engineering (encoding categorical data)  
- ✔ Model training using Random Forest  
- ✔ Model evaluation (MAE, RMSE, R²)  
- ✔ Model saving for reuse  
- ✔ FastAPI endpoint for predictions  
- ✔ Interactive Streamlit dashboard  

---

## 📊 Exploratory Data Analysis

### 🔹 Price Distribution
![Price Distribution](images/price_distribution.png)

### 🔹 Area vs Price
![Area vs Price](images/area_vs_price.png)

### 🔹 Bedrooms vs Price
![Bedrooms vs Price](images/bedrooms_vs_price.png)

### 🔹 Correlation Heatmap
![Correlation Heatmap](images/correlation_heatmap.png)

---

## 🤖 Model Performance

### 🔹 Actual vs Predicted Prices
![Actual vs Predicted](images/actual_vs_predicted.png)

- Model used: **Random Forest Regressor**
- Evaluated using:
  - MAE (Mean Absolute Error)
  - RMSE (Root Mean Squared Error)
  - R² Score

---

## 💰 Sample Prediction Output

![Predicted Price](images/predicted_price.png)

The model takes user inputs such as:
- Area  
- Bedrooms  
- Bathrooms  
- Age  
- Location  

And returns an estimated house price.

---

## 🎛 Interactive Dashboard

![Streamlit UI](images/streamlit_UI.png)

The Streamlit dashboard allows users to:
- Select house features using sliders  
- Choose location  
- Instantly get predicted price  

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-link>
cd House-Price-Prediction
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run FastAPI Backend
cd src
uvicorn app:app --reload

Open:
👉 http://127.0.0.1:8000

👉 http://127.0.0.1:8000/docs
 (API testing)

5️⃣ Run Dashboard (New Terminal)
cd src
streamlit run dashboard.py
🎯 Learning Outcomes

Through this project, I learned:

Building end-to-end ML pipelines
Data preprocessing and feature engineering
Regression model training and evaluation
Model deployment using FastAPI
Creating interactive dashboards using Streamlit
Structuring projects for GitHub
🚀 Future Improvements
Deploy API & dashboard online (Render / AWS)
Use real-world housing datasets
Add more features (location coordinates, amenities)
Build advanced frontend (Next.js)
Add model explainability (SHAP values)
💼 Use Cases
Real estate platforms
Property price estimation tools
Investment decision support
Loan risk analysis
⭐ Final Note

This project demonstrates a complete Machine Learning lifecycle — from data generation to deployment — making it a strong portfolio project for roles like:

Data Analyst
Data Scientist
Machine Learning Engineer
Business Analyst
