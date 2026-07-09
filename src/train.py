import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score
)

# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv(
    "data/processed/exoplanet_clean.csv"
)

print("Dataset Shape :", df.shape)

# =====================================================
# FEATURES & TARGET
# =====================================================

X = df.drop(columns=["pl_eqt"])
y = df["pl_eqt"]

feature_names = X.columns.tolist()

print("Features :", X.shape)
print("Target   :", y.shape)

# =====================================================
# TRAIN TEST SPLIT
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Shape :", X_train.shape)
print("Testing Shape  :", X_test.shape)

# =====================================================
# RANDOM FOREST
# =====================================================

print("\nTraining Random Forest...\n")

model = RandomForestRegressor(

    n_estimators=300,

    random_state=42,

    n_jobs=-1

)

model.fit(
    X_train,
    y_train
)

print("Training Complete!")

# =====================================================
# PREDICTIONS
# =====================================================

predictions = model.predict(X_test)

print("\nFirst 10 Predictions:")

print(predictions[:10])

print("\nActual Values:")

print(y_test.values[:10])

comparison = pd.DataFrame({

    "Actual": y_test.values[:20],

    "Predicted": predictions[:20]

})

print("\nPrediction Comparison\n")

print(comparison)

# =====================================================
# METRICS
# =====================================================

mae = mean_absolute_error(
    y_test,
    predictions
)

mse = mean_squared_error(
    y_test,
    predictions
)

rmse = root_mean_squared_error(
    y_test,
    predictions
)

r2 = r2_score(
    y_test,
    predictions
)

print("\n========== MODEL PERFORMANCE ==========\n")

print(f"MAE  : {mae:.3f}")

print(f"MSE  : {mse:.3f}")

print(f"RMSE : {rmse:.3f}")

print(f"R²   : {r2:.4f}")

# =====================================================
# FEATURE IMPORTANCE
# =====================================================

importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": model.feature_importances_

})

importance = importance.sort_values(

    by="Importance",

    ascending=False

)

print("\n========== FEATURE IMPORTANCE ==========\n")

print(importance)

# =====================================================
# FEATURE IMPORTANCE GRAPH
# =====================================================

plt.figure(figsize=(8,6))

plt.barh(

    importance["Feature"],

    importance["Importance"]

)

plt.gca().invert_yaxis()

plt.title("Random Forest Feature Importance")

plt.xlabel("Importance")

plt.tight_layout()

plt.show()

# =====================================================
# ACTUAL VS PREDICTED
# =====================================================

plt.figure(figsize=(7,7))

plt.scatter(

    y_test,

    predictions,

    alpha=0.6

)

minimum = min(

    y_test.min(),

    predictions.min()

)

maximum = max(

    y_test.max(),

    predictions.max()

)

plt.plot(

    [minimum, maximum],

    [minimum, maximum],

    "r--"

)

plt.xlabel("Actual Temperature (K)")

plt.ylabel("Predicted Temperature (K)")

plt.title("Actual vs Predicted")

plt.tight_layout()

plt.show()

# =====================================================
# SAVE MODEL
# =====================================================

os.makedirs(

    "models",

    exist_ok=True

)

joblib.dump(

    model,

    "models/random_forest.pkl"

)

joblib.dump(

    feature_names,

    "models/features.pkl"

)

print("\n====================================")

print("Model Saved Successfully!")

print("Location : models/random_forest.pkl")

print("====================================")