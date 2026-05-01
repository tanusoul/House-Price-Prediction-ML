from fastapi import FastAPI
import pandas as pd
import joblib
import os

app = FastAPI()

# -------------------------
# Load Model
# -------------------------
model_path = os.path.join("..", "models", "house_price_model.pkl")
model = joblib.load(model_path)

# -------------------------
# Home Route
# -------------------------
@app.get("/")
def home():
    return {"message": "House Price Prediction API is running"}

# -------------------------
# Prediction Route
# -------------------------
@app.post("/predict")
def predict(data: dict):
    try:
        # Convert input to DataFrame
        input_data = pd.DataFrame([data])

        # Ensure correct columns
        expected_columns = ['area', 'bedrooms', 'bathrooms', 'age', 'location_B', 'location_C']
        input_data = input_data.reindex(columns=expected_columns, fill_value=0)

        # Predict
        prediction = model.predict(input_data)

        return {
            "predicted_price": int(prediction[0])
        }

    except Exception as e:
        return {"error": str(e)}