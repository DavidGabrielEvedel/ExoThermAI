import joblib
import pandas as pd
from exotherm_engine import generate_report
import sys
import json

# =====================================================
# LOAD MODEL
# =====================================================

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.pkl")
FEATURE_PATH = os.path.join(BASE_DIR, "models", "features.pkl")

model = joblib.load(MODEL_PATH)
features = joblib.load(FEATURE_PATH)

# =====================================================
# INPUT MODE
# =====================================================

api_mode = len(sys.argv) == 9

if api_mode:

    st_teff = float(sys.argv[1])
    st_rad = float(sys.argv[2])
    st_mass = float(sys.argv[3])
    pl_orbsmax = float(sys.argv[4])
    pl_orbper = float(sys.argv[5])
    pl_rade = float(sys.argv[6])
    pl_bmasse = float(sys.argv[7])
    pl_orbeccen = float(sys.argv[8])

else:

    print("=" * 60)
    print("EXOTHERM AI")
    print("Exoplanet Equilibrium Temperature Predictor")
    print("=" * 60)

    st_teff = float(input("Star Temperature (K): "))
    st_rad = float(input("Star Radius (Solar Radius): "))
    st_mass = float(input("Star Mass (Solar Mass): "))
    pl_orbsmax = float(input("Orbital Distance (AU): "))
    pl_orbper = float(input("Orbital Period (days): "))
    pl_rade = float(input("Planet Radius (Earth Radius): "))
    pl_bmasse = float(input("Planet Mass (Earth Mass): "))
    pl_orbeccen = float(input("Orbital Eccentricity (0-1): "))

# =====================================================
# CREATE DATAFRAME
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
# PREDICT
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

# =====================================================
# API MODE
# =====================================================

if api_mode:

    output = {

        "temperature": round(temperature_k, 2),
        "celsius": round(temperature_c, 2),

        "planetType": report["Planet Type"],
        "planetCategory": report["Planet Category"],
        "starClass": report["Star Class"],

        "surface": report["Surface"],
        "habitability": report["Habitability"],
        "solarComparison": report["Solar Comparison"],

        "remarks": report["Remarks"],

        "missionSummary": report["Mission Summary"]

    }

    print(json.dumps(output))

# =====================================================
# CLI MODE
# =====================================================

else:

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
    print("-" * 70)
    print(report["Mission Summary"])

    print("=" * 70)