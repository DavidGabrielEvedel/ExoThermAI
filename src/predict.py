import joblib
import pandas as pd
from exotherm_engine import generate_report
# =====================================================
# LOAD MODEL
# =====================================================

model = joblib.load("models/random_forest.pkl")
features = joblib.load("models/features.pkl")

# =====================================================
# HEADER
# =====================================================

print("=" * 60)
print("EXOTHERM AI")
print("Exoplanet Equilibrium Temperature Predictor")
print("=" * 60)

# =====================================================
# INPUTS
# =====================================================

st_teff = float(input("Star Temperature (K): "))
st_rad = float(input("Star Radius (Solar Radius): "))
st_mass = float(input("Star Mass (Solar Mass): "))

pl_orbsmax = float(input("Orbital Distance (AU): "))
pl_orbper = float(input("Orbital Period (days): "))

pl_rade = float(input("Planet Radius (Earth Radius): "))
pl_bmasse = float(input("Planet Mass (Earth Mass): "))

pl_orbeccen = float(input("Orbital Eccentricity (0-1): "))

# =====================================================
# CREATE INPUT DATAFRAME
# =====================================================

planet = pd.DataFrame([{
    "st_teff": st_teff,
    "st_rad": st_rad,
    "st_mass": st_mass,
    "pl_orbsmax": pl_orbsmax,
    "pl_orbper": pl_orbper,
    "pl_rade": pl_rade,
    "pl_bmasse": pl_bmasse,
    "pl_orbeccen": pl_orbeccen
}])

planet = planet.reindex(columns=features)

# =====================================================
# PREDICTION
# =====================================================

temperature_k = float(model.predict(planet)[0])
temperature_c = temperature_k - 273.15

inputs = {
    "st_teff": st_teff,
    "st_rad": st_rad,
    "st_mass": st_mass,
    "pl_orbsmax": pl_orbsmax,
    "pl_orbper": pl_orbper,
    "pl_rade": pl_rade,
    "pl_bmasse": pl_bmasse,
    "pl_orbeccen": pl_orbeccen
}

report = generate_report(inputs, temperature_k)

print()
print("=" * 70)
print("EXOTHERM SCIENTIFIC REPORT")
print("=" * 70)

print(f"Predicted Equilibrium Temperature : {temperature_k:.2f} K")
print(f"Equivalent Temperature            : {temperature_c:.2f} °C")
print(f"Solar System Comparison           : {report['Solar Comparison']}")

print()

print(f"Planet Classification            : {report['Planet Type']}")
print(f"Planet Category                  : {report['Planet Category']}")
print(f"Host Star Class                  : {report['Star Class']}")

print()

print("Surface Assessment")
print("-" * 70)
print(report["Surface"])

print()

print("Habitability")
print("-" * 70)
print(report["Habitability"])

print()

print("Scientific Remarks")
print("-" * 70)

for remark in report["Remarks"]:
    print(f"- {remark}")
    
print()

print("Mission Summary")

print("-"*70)

print(report["Mission Summary"])

print("=" * 70)