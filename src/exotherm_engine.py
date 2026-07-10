import math


# ==========================================================
# PLANET CLASSIFICATION
# ==========================================================

def classify_planet(temp):

    if temp < 180:
        return "Cryogenic Planet"

    elif temp < 273:
        return "Frozen Planet"

    elif temp < 330:
        return "Temperate Planet"

    elif temp < 500:
        return "Warm Planet"

    elif temp < 1000:
        return "Hot Planet"

    elif temp < 1800:
        return "Ultra-Hot Planet"

    else:
        return "Extreme Thermal World"


# ==========================================================
# SURFACE CONDITION
# ==========================================================

def surface_condition(temp):

    if temp < 180:
        return "Surface expected to remain permanently frozen."

    elif temp < 273:
        return "Water ice would dominate the surface."

    elif temp < 330:
        return "Surface temperatures may permit stable liquid water under suitable atmospheric conditions."

    elif temp < 500:
        return "Liquid water is unlikely without exceptional atmospheric pressure."

    elif temp < 1000:
        return "Rocky terrain would experience intense thermal stress."

    elif temp < 1800:
        return "Silicate minerals may begin softening or partially melting."

    else:
        return "Surface conditions are consistent with molten rock and extreme stellar irradiation."


# ==========================================================
# HABITABILITY
# ==========================================================

def habitability(temp):

    if 273 <= temp <= 330:
        return " Temperature falls within the conventional terrestrial habitable range."

    elif 240 <= temp < 273:
        return " Below Earth's freezing point. Habitability depends strongly on atmospheric greenhouse effects."

    elif 330 < temp <= 380:
        return " Above Earth's average habitable range. Extreme greenhouse conditions are expected."

    else:
        return " Surface temperature is unlikely to support Earth-like life."


# ==========================================================
# STAR CLASSIFICATION
# ==========================================================

def stellar_class(teff):

    if teff >= 30000:
        return "O-type"

    elif teff >= 10000:
        return "B-type"

    elif teff >= 7500:
        return "A-type"

    elif teff >= 6000:
        return "F-type"

    elif teff >= 5200:
        return "G-type"

    elif teff >= 3700:
        return "K-type"

    else:
        return "M-type"


# ==========================================================
# PLANET SIZE
# ==========================================================

def planet_category(radius):

    if radius < 1.25:
        return "Earth-sized"

    elif radius < 2:
        return "Super-Earth"

    elif radius < 4:
        return "Mini-Neptune"

    elif radius < 10:
        return "Neptune-like"

    else:
        return "Gas Giant"


# ==========================================================
# ORBIT ANALYSIS
# ==========================================================

def orbit_analysis(distance, ecc):

    remarks = []

    if distance < 0.05:
        remarks.append(
            "Extremely close orbit. Strong tidal locking is probable."
        )

    elif distance < 0.5:
        remarks.append(
            "Planet orbits significantly closer to its host star than Earth."
        )

    elif distance > 5:
        remarks.append(
            "Planet occupies the outer regions of its planetary system."
        )

    if ecc > 0.6:
        remarks.append(
            "Highly eccentric orbit may produce substantial seasonal temperature variation."
        )

    elif ecc > 0.3:
        remarks.append(
            "Moderately eccentric orbit introduces noticeable orbital climate variation."
        )

    else:
        remarks.append(
            "Nearly circular orbit promotes relatively stable stellar heating."
        )

    return remarks


# ==========================================================
# STAR REMARKS
# ==========================================================

def stellar_remarks(teff, radius):

    remarks = []

    star = stellar_class(teff)

    remarks.append(f"Host star belongs approximately to the {star} spectral class.")

    if radius > 2:
        remarks.append(
            "Host star is considerably larger than the Sun."
        )

    elif radius < 0.5:
        remarks.append(
            "Host star is a compact low-mass dwarf."
        )

    return remarks


# ==========================================================
# SCIENTIFIC NOTES
# ==========================================================

def scientific_notes(temp):

    notes = []

    if temp > 1800:

        notes.append(
            "Equilibrium temperatures above ~1800 K are characteristic of ultra-hot exoplanets where atmospheric molecules may thermally dissociate."
        )

    elif temp > 1200:

        notes.append(
            "Atmospheric chemistry is expected to differ substantially from Solar System terrestrial planets."
        )

    elif temp < 200:

        notes.append(
            "Volatile compounds such as water and carbon dioxide are expected to remain predominantly frozen."
        )

    return notes

def atmospheric_analysis(temp):

    remarks = []

    if temp > 1800:

        remarks.append("Water cannot remain stable in liquid form under equilibrium conditions.")
        remarks.append("Silicate materials may partially vaporize in the upper atmosphere.")
        remarks.append("Extreme stellar irradiation is expected to dominate atmospheric chemistry.")
        remarks.append("Atmospheric escape processes are likely to be significant.")

    elif temp > 1200:

        remarks.append("High atmospheric temperatures favour molecular dissociation.")
        remarks.append("Intense stellar heating may substantially alter atmospheric composition.")
        remarks.append("Atmospheric escape may gradually deplete volatile compounds.")

    elif temp > 500:

        remarks.append("Surface water is unlikely to remain stable.")
        remarks.append("Greenhouse warming may significantly influence atmospheric temperatures.")
        remarks.append("Atmospheric composition would strongly influence surface conditions.")

    elif temp > 273:

        remarks.append("Equilibrium temperatures may permit liquid water under favourable atmospheric conditions.")
        remarks.append("Atmospheric composition cannot be reliably inferred from equilibrium temperature alone.")
        remarks.append("Follow-up spectroscopic observations would be required for atmospheric characterization.")

    else:

        remarks.append("Low equilibrium temperatures favour ice formation.")
        remarks.append("A stable atmosphere, if present, may support volatile ice deposition.")
        remarks.append("Atmospheric composition cannot be reliably inferred from equilibrium temperature alone.")

    return remarks

def composition_analysis(radius, mass):

    remarks = []

    density = mass / (radius ** 3)

    if density > 1.5:

        remarks.append("Estimated bulk density suggests a predominantly rocky composition.")

    elif density > 0.5:

        remarks.append("Estimated density is consistent with an ice-rich or mixed composition.")

    else:

        remarks.append("Low estimated density is characteristic of gaseous planets.")

    if mass > 100:

        remarks.append("Planetary mass is comparable to that of a gas giant.")

    elif mass > 10:

        remarks.append("Planet falls within the Neptune-like mass regime.")

    else:

        remarks.append("Planet lies within the terrestrial or Super-Earth mass regime.")

    return remarks

def thermal_analysis(temp, radius):

    remarks = []

    if temp > 1800:

        remarks.append("Predicted temperature exceeds the melting point of many silicate minerals.")

        if radius > 10:

          remarks.append(
        "The upper atmosphere is expected to experience extreme thermal expansion."
    )

        else:

          remarks.append(
        "Large-scale lava plains are physically plausible."
    )

    elif temp > 1000:

        remarks.append("Extreme thermal stress would dominate geological processes.")

    elif temp > 500:

        remarks.append("Rocky surfaces would experience persistent high-temperature conditions.")

    elif temp > 273:

        remarks.append("Moderate equilibrium temperatures are predicted.")

    else:

        remarks.append("Frozen surface conditions are expected.")

    return remarks

def solar_system_comparison(temp):

    if temp > 1800:

        return "Considerably hotter than Mercury."

    elif temp > 700:

        return "Hotter than Mercury."

    elif temp > 350:

        return "Comparable to Venus."

    elif temp > 250:

        return "Comparable to Earth."

    elif temp > 90:

        return "Comparable to Mars."

    else:

        return "Comparable to the outer Solar System."

def mission_summary(temp, radius):

    if radius > 10:

        if temp > 1800:

            return (
                "Overall, this object is best classified as an ultra-hot gas giant. "
                "Its extremely close orbit exposes the planet to intense stellar irradiation, "
                "likely producing an expanded atmosphere, extreme thermal gradients, and "
                "complex atmospheric chemistry."
            )

        elif temp > 1000:

            return (
                "Overall, this planet represents a hot gas giant subjected to significant "
                "stellar heating and strong atmospheric circulation."
            )

        else:

            return (
                "Overall, this object is consistent with a gas giant located outside the "
                "most intensely irradiated regions of its planetary system."
            )

    else:

        if temp > 1800:

            return (
                "Overall, this object is best classified as an ultra-hot rocky exoplanet. "
                "Extreme stellar irradiation likely produces molten surface materials and "
                "hostile environmental conditions."
            )

        elif temp > 500:

            return (
                "Overall, this planet represents a hot terrestrial or Super-Earth world "
                "experiencing substantial stellar heating."
            )

        else:

            return (
                "Overall, this planet occupies a comparatively temperate thermal regime "
                "and may warrant further investigation for atmospheric studies."
            )
# ==========================================================
# COMPLETE REPORT
# ==========================================================

def generate_report(inputs, predicted_temp):

    report = {}

    report["Planet Type"] = classify_planet(predicted_temp)

    report["Surface"] = surface_condition(predicted_temp)

    report["Habitability"] = habitability(predicted_temp)
    
    report["Solar Comparison"] = solar_system_comparison(
    predicted_temp)

    report["Star Class"] = stellar_class(inputs["st_teff"])

    report["Planet Category"] = planet_category(inputs["pl_rade"])

    remarks = []

    remarks.extend(
        stellar_remarks(
            inputs["st_teff"],
            inputs["st_rad"]
        )
    )

    remarks.extend(
        orbit_analysis(
            inputs["pl_orbsmax"],
            inputs["pl_orbeccen"]
        )
    )

    remarks.extend(
        scientific_notes(predicted_temp)
    )
    
    remarks.extend(
    atmospheric_analysis(
        predicted_temp
    )
)

    remarks.extend(
    composition_analysis(
        inputs["pl_rade"],
        inputs["pl_bmasse"]
    )
)

    remarks.extend(
    thermal_analysis(
        predicted_temp,
        inputs["pl_rade"]
    )
)

    report["Mission Summary"] = mission_summary(
    predicted_temp,
    inputs["pl_rade"]
)

    report["Remarks"] = remarks

    return report