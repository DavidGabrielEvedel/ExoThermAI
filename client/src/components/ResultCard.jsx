function ResultCard({ result }) {

    if (!result) return null;

    const orbitalRemarks = [];
    const thermalRemarks = [];
    const atmosphereRemarks = [];
    const geologyRemarks = [];
    const stellarRemarks = [];
    const otherRemarks = [];

    result.remarks.forEach((remark) => {

        const r = remark.toLowerCase();

        if (r.includes("star"))
            stellarRemarks.push(remark);

        else if (
            r.includes("orbit") ||
            r.includes("tidal") ||
            r.includes("eccentric")
        )
            orbitalRemarks.push(remark);

        else if (
            r.includes("temperature") ||
            r.includes("thermal") ||
            r.includes("water")
        )
            thermalRemarks.push(remark);

        else if (
            r.includes("atmosphere") ||
            r.includes("chemistry") ||
            r.includes("vapori")
        )
            atmosphereRemarks.push(remark);

        else if (
            r.includes("lava") ||
            r.includes("silicate") ||
            r.includes("rock") ||
            r.includes("density")
        )
            geologyRemarks.push(remark);

        else
            otherRemarks.push(remark);

    });

    return (

        <div className="result-card">
            <div className="prediction-badge">

            Prediction Complete

            </div>

            <h2>Scientific Report</h2>

            <div className="result-item">
                <span>Temperature</span>
                <h2

style={{

color:

result.temperature>1800

?"#EF4444"

:result.temperature>900

?"#F59E0B"

:"#22C55E"

}}

>

{result.temperature} K

</h2>
            </div>

            <div className="result-item">
                <span>Celsius</span>
                <strong>{result.celsius} °C</strong>
            </div>

            <div className="result-item">
                <span>Planet Type</span>
                <strong>{result.planetType}</strong>
            </div>

            <div className="result-item">
                <span>Planet Category</span>
                <strong>{result.planetCategory}</strong>
            </div>

            <div className="result-item">
                <span>Host Star</span>
                <strong>{result.starClass}</strong>
            </div>

            <div className="result-item">
                <span>Habitability</span>
                <strong>{result.habitability}</strong>
            </div>

            <div className="analysis-section">

                <h3>Stellar Analysis</h3>

                <ul>

                    {stellarRemarks.map((r, i) => (
                        <li key={i}>{r}</li>
                    ))}

                </ul>

            </div>

            <div className="analysis-section">

                <h3>Orbital Dynamics</h3>

                <ul>

                    {orbitalRemarks.map((r, i) => (
                        <li key={i}>{r}</li>
                    ))}

                </ul>

            </div>

            <div className="analysis-section">

                <h3>Thermal Environment</h3>

                <ul>

                    {thermalRemarks.map((r, i) => (
                        <li key={i}>{r}</li>
                    ))}

                </ul>

            </div>

            <div className="analysis-section">

                <h3>Geological Interpretation</h3>

                <ul>

                    {geologyRemarks.map((r, i) => (
                        <li key={i}>{r}</li>
                    ))}

                </ul>

            </div>

            <div className="analysis-section">

                <h3>Atmospheric Behaviour</h3>

                <ul>

                    {atmosphereRemarks.map((r, i) => (
                        <li key={i}>{r}</li>
                    ))}

                </ul>

            </div>

            {otherRemarks.length > 0 && (

                <div className="analysis-section">

                    <h3>Additional Observations</h3>

                    <ul>

                        {otherRemarks.map((r, i) => (
                            <li key={i}>{r}</li>
                        ))}

                    </ul>

                </div>

            )}

            <div className="mission-summary">

                <h3>Mission Conclusion</h3>

                <p>{result.missionSummary}</p>

            </div>

        </div>

    );

}

export default ResultCard;