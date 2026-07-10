const { predictPlanet } = require("../services/pythonService");

const predict = async (req, res) => {

    try {

        const prediction = await predictPlanet(req.body);

        res.json(prediction);

    }

    catch (err) {

        console.error(err);

        res.status(500).json({

            success:false,

            error:err.message

        });

    }

};

module.exports = { predict };