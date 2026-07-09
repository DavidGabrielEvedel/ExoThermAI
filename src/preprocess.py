import pandas as pd

df = pd.read_csv("data/raw/exoplanets.csv")

selected_columns = [
    "st_teff",
    "st_rad",
    "st_mass",
    "pl_orbsmax",
    "pl_orbper",
    "pl_rade",
    "pl_bmasse",
    "pl_insol",
    "pl_orbeccen",
    "pl_eqt"
]

df = df[selected_columns]

print("Original Shape :", df.shape)

df = df.dropna()

print("After Removing Missing Values :", df.shape)

print(df.head())

df.to_csv(
    "data/processed/exoplanet_clean.csv",
    index=False
)

print("\nDataset saved successfully!")