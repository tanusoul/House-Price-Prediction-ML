import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

# -------------------------
# Load Dataset
# -------------------------
file_path = os.path.join("..", "data", "housing_data.csv")
data = pd.read_csv(file_path)

print("✅ Dataset Loaded\n")

# -------------------------
# Feature Engineering
# -------------------------
data = pd.get_dummies(data, columns=['location'], drop_first=True)

# -------------------------
# Split Data
# -------------------------
X = data.drop('price', axis=1)
y = data['price']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------
# Train Model
# -------------------------
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)

print("✅ Model Trained\n")

# -------------------------
# Save Model
# -------------------------
model_path = os.path.join("..", "models", "house_price_model.pkl")
joblib.dump(model, model_path)

print(f"✅ Model saved at: {model_path}\n")

# -------------------------
# Evaluation
# -------------------------
pred = model.predict(X_test)

print("📊 Model Performance")
print("MAE :", mean_absolute_error(y_test, pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, pred)))
print("R2  :", r2_score(y_test, pred))

# -------------------------
# Visualization
# -------------------------
plt.figure()
plt.scatter(y_test, pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted")
plt.savefig("../images/actual_vs_predicted.png")
plt.show()

# -------------------------
# Prediction Example
# -------------------------
new_house = pd.DataFrame({
    'area': [2000],
    'bedrooms': [3],
    'bathrooms': [2],
    'age': [5],
    'location_B': [1],
    'location_C': [0]
})

new_house = new_house.reindex(columns=X.columns, fill_value=0)

predicted_price = model.predict(new_house)

print("\n🏠 New House Details:")
print(new_house)

print("\n💰 Predicted Price:", int(predicted_price[0]))