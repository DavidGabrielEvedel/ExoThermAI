import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score
)

# -------------------------------
# Load Dataset
# -------------------------------

df = pd.read_csv("data/processed/exoplanet_clean.csv")

print("Dataset Shape :", df.shape)

# -------------------------------
# Features and Target
# -------------------------------

X = df.drop(columns=["pl_eqt"])
y = df["pl_eqt"]

# Save feature names
feature_names = X.columns.tolist()

# -------------------------------
# Train-Test Split
# -------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Shape :", X_train.shape)
print("Testing Shape  :", X_test.shape)

# -------------------------------
# Train Model
# -------------------------------

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel Training Complete!")

# -------------------------------
# Predictions
# -------------------------------

predictions = model.predict(X_test)

print("\nFirst 10 Predictions:")
print(predictions[:10])

print("\nActual Values:")
print(y_test.values[:10])

# -------------------------------
# Evaluation
# -------------------------------

mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = root_mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\n========== MODEL PERFORMANCE ==========")
print(f"MAE  : {mae:.3f}")
print(f"MSE  : {mse:.3f}")
print(f"RMSE : {rmse:.3f}")
print(f"R²   : {r2:.4f}")

# -------------------------------
# Coefficients
# -------------------------------

importance = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

importance = importance.sort_values(
    by="Coefficient",
    ascending=False
)

print("\nFeature Coefficients\n")
print(importance)

# -------------------------------
# Save Model
# -------------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    "models/linear_regression.pkl"
)

joblib.dump(
    feature_names,
    "models/features.pkl"
)

print("\nModel Saved!")