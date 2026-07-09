import joblib
import pandas as pd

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

# =====================================================
# PLANET CLASSIFICATION
# =====================================================

if temperature_k < 180:
    planet_type = "Frozen World"

elif temperature_k < 273:
    planet_type = "Cold Planet"

elif temperature_k < 330:
    planet_type = "Temperate Planet"

elif temperature_k < 500:
    planet_type = "Warm Planet"

elif temperature_k < 1000:
    planet_type = "Hot Planet"

else:
    planet_type = "Extreme Thermal World"

# =====================================================
# SURFACE CONDITION
# =====================================================

if temperature_k < 150:
    surface = "Permanent Ice"

elif temperature_k < 273:
    surface = "Mostly Frozen"

elif temperature_k < 330:
    surface = "Possible Liquid Water Conditions"

elif temperature_k < 500:
    surface = "High Surface Heating"

elif temperature_k < 1000:
    surface = "Rocky Surface with Extreme Heat"

else:
    surface = "Molten or Highly Irradiated Surface"

# =====================================================
# HABITABILITY
# =====================================================

if 273 <= temperature_k <= 330:
    habitability = "Potentially Suitable Temperature"

elif 330 < temperature_k <= 400:
    habitability = "Marginal Temperature Range"

else:
    habitability = "Outside Typical Habitable Temperature Range"

# =====================================================
# SCIENTIFIC REMARKS
# =====================================================

remarks = []

if st_teff > 7000:
    remarks.append("Host star is significantly hotter than the Sun.")

elif st_teff < 4000:
    remarks.append("Host star is relatively cool.")

if pl_orbsmax < 0.10:
    remarks.append("Planet orbits very close to its host star.")

elif pl_orbsmax > 2:
    remarks.append("Planet has a distant orbit.")

if pl_orbeccen > 0.4:
    remarks.append("Highly eccentric orbit may produce large seasonal variations.")

if pl_rade > 10:
    remarks.append("Likely a gas giant.")

elif pl_rade < 2:
    remarks.append("Likely a rocky planet.")

# =====================================================
# REPORT
# =====================================================

print()
print("=" * 60)
print("EXOTHERM REPORT")
print("=" * 60)

print(f"Predicted Equilibrium Temperature : {temperature_k:.2f} K")
print(f"Equivalent Temperature           : {temperature_c:.2f} °C")

print()

print(f"Planet Classification            : {planet_type}")
print(f"Estimated Surface Condition      : {surface}")
print(f"Habitability Assessment          : {habitability}")

print()

print("-" * 60)
print("Scientific Remarks")
print("-" * 60)

if remarks:
    for item in remarks:
        print(f"- {item}")
else:
    print("No significant remarks.")

print("=" * 60)