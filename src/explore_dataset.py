import pandas as pd

df = pd.read_csv("data/raw/exoplanets.csv")

print("\n========== FIRST 5 ROWS ==========\n")
print(df.head())

print("\n========== DATASET INFO ==========\n")
print(df.info())

print("\n========== STATISTICS ==========\n")
print(df.describe())

print("\n========== MISSING VALUES ==========\n")
print(df.isnull().sum())

print("\n========== COLUMN NAMES ==========\n")
print(df.columns.tolist())