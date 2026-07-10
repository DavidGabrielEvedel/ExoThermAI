import { useState } from "react";
import InputField from "./InputField";
import MissionPanel from "./MissionPanel";
import ResultCard from "./ResultCard";
import axios from "axios";
import {

Sun,

Circle,

Weight,

Orbit,

Clock3,

Globe,

Atom,

Activity

} from "lucide-react";
function PredictionForm() {
  const [formData, setFormData] = useState({
  st_teff: "",
  st_rad: "",
  st_mass: "",
  pl_orbsmax: "",
  pl_orbper: "",
  pl_rade: "",
  pl_bmasse: "",
  pl_orbeccen: "",
});

  const [result, setResult] = useState(null);

const [loading, setLoading] = useState(false);

  const handleChange = (e) => {

  setFormData({

    ...formData,

    [e.target.name]: e.target.value,

  });

};
const handlePredict = async () => {

    try{

        setLoading(true);

        const response = await axios.post(

            "http://localhost:5000/api/predict",

            {

                st_teff:Number(formData.st_teff),

                st_rad:Number(formData.st_rad),

                st_mass:Number(formData.st_mass),

                pl_orbsmax:Number(formData.pl_orbsmax),

                pl_orbper:Number(formData.pl_orbper),

                pl_rade:Number(formData.pl_rade),

                pl_bmasse:Number(formData.pl_bmasse),

                pl_orbeccen:Number(formData.pl_orbeccen)

            }

        );

        setResult(response.data);

    }

    catch(err){

        alert("Prediction Failed");

        console.log(err);

    }

    finally{

        setLoading(false);

    }

};
 return (

  <div className="dashboard">

    <div>

      <div className="form-card">

        <h2>Host Star Parameters</h2>

        <div className="input-grid">

          <InputField
            label="Star Temperature (K)"
            name="st_teff"
            placeholder="5778"
            icon={Sun}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Star Radius (Solar Radius)"
            name="st_rad"
            placeholder="1.0"
            icon={Circle}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Star Mass (Solar Mass)"
            name="st_mass"
            placeholder="1.0"
            icon={Weight}
            formData={formData}
            handleChange={handleChange}
          />

        </div>

      </div>

      <div className="form-card">

        <h2>Planet Parameters</h2>

        <div className="input-grid">

          <InputField
            label="Orbital Distance (AU)"
            name="pl_orbsmax"
            placeholder="0.01544"
            icon={Orbit}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Orbital Period (Days)"
            name="pl_orbper"
            placeholder="0.7365"
            icon={Clock3}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Planet Radius (Earth Radius)"
            name="pl_rade"
            placeholder="1.875"
            icon={Globe}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Planet Mass (Earth Mass)"
            name="pl_bmasse"
            placeholder="7.99"
            icon={Atom}
            formData={formData}
            handleChange={handleChange}
          />

          <InputField
            label="Orbital Eccentricity"
            name="pl_orbeccen"
            placeholder="0.05"
            icon={Activity}
            formData={formData}
            handleChange={handleChange}
          />

        </div>

      </div>

      <button

className="predict-btn"

onClick={handlePredict}

>

{loading ? "Predicting..." : "Predict Exoplanet"}

</button>

      <ResultCard result={result} />

    </div>

    <MissionPanel formData={formData} />

  </div>

);
}
export default PredictionForm;