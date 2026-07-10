import { Rocket, Cpu, Database } from "lucide-react";

function Header() {

  return (

    <header className="header">

      <div className="hero-badge">

        <Rocket size={16}/>

        AI Powered Exoplanet Analysis

      </div>

      <h1>

        EXOTHERM AI

      </h1>

      <p>

        Predict exoplanet equilibrium temperatures using a Random Forest
        machine learning model trained on NASA Exoplanet Archive data.

      </p>

      <div className="hero-stats">

        <div>

          <Cpu size={18}/>

          <span>Random Forest</span>

        </div>

        <div>

          <Database size={18}/>

          <span>NASA Dataset</span>

        </div>

        <div>

          <Rocket size={18}/>

          <span>Real-Time Prediction</span>

        </div>

      </div>

    </header>

  );

}

export default Header;