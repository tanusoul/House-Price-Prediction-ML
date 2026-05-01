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

```text
House-Price-Prediction/
├── data/
│   └── housing_data.csv            # Raw dataset used for training
├── models/
│   └── house_price_model.pkl       # Saved machine learning model
├── src/
│   ├── main.py                     # ML pipeline (EDA + training script)
│   ├── app.py                      # FastAPI backend implementation
│   └── dashboard.py                # Streamlit frontend code
├── images/
│   ├── price_distribution.png      # Data visualization charts
│   ├── area_vs_price.png
│   ├── bedrooms_vs_price.png
│   ├── correlation_heatmap.png
│   ├── actual_vs_predicted.png
│   ├── predicted_price.png
│   └── streamlit_UI.png            # Screenshot of the dashboard
├── requirements.txt                # Project dependencies
└── README.md                       # Project documentation
```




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

Follow these steps to get the project running on your local machine.

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-link>
cd House-Price-Prediction
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run FastAPI Backend
```bash
cd src
uvicorn app:app --reload
```
**Access the API:**
* **Home:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Interactive API Documentation:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 5️⃣ Run Dashboard (New Terminal)
*Open a new terminal window, activate the virtual environment, and run:*
```bash
cd src
streamlit run dashboard.py
```

---

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience in:
* **End-to-end ML Pipelines:** Building a full workflow from scratch.
* **Data Engineering:** Preprocessing and feature engineering for better model performance.
* **Model Development:** Training and evaluating regression models.
* **Deployment:** Wrapping models in **FastAPI** for production-ready serving.
* **UI/UX:** Creating interactive data dashboards using **Streamlit**.
* **Project Structure:** Organizing code effectively for GitHub and collaboration.

---

## 💼 Use Cases

This tool can be adapted for several real-world applications:
* **Real Estate Platforms:** Instant price estimation for listings.
* **Property Valuation:** Helping buyers and sellers understand market value.
* **Investment Support:** Identifying underpriced properties for investors.
* **Loan Risk Analysis:** Assisting banks in property appraisal for mortgages.

---

## 🚀 Future Improvements

- [ ] **Cloud Deployment:** Deploy the API and dashboard online using Render, Heroku, or AWS.
- [ ] **Advanced Datasets:** Integrate real-world housing data (e.g., Zillow or Kaggle).
- [ ] **Enhanced Features:** Add location coordinates, neighborhood amenities, and school ratings.
- [ ] **Modern Frontend:** Build a custom user interface using Next.js or React.
- [ ] **Model Explainability:** Implement SHAP values to explain "why" a certain price was predicted.

---

## ⭐ Final Note

This project serves as a strong portfolio piece for data-driven roles, demonstrating proficiency in the technical skills required for:
* **Data Scientist**
* **Machine Learning Engineer**
* **Data Analyst**
* **Business Analyst**

---
