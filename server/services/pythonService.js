const { PythonShell } = require("python-shell");
const path = require("path");

async function predictPlanet(data) {

    const options = {

        mode: "text",

        pythonPath: "python",

        scriptPath: path.join(__dirname, "../../src"),

        args: [

            data.st_teff,
            data.st_rad,
            data.st_mass,
            data.pl_orbsmax,
            data.pl_orbper,
            data.pl_rade,
            data.pl_bmasse,
            data.pl_orbeccen

        ]

    };

    const result = await PythonShell.run("predict.py", options);

    return JSON.parse(result[0]);

}

module.exports = { predictPlanet };