const predictRoutes = require("./routes/predictRoutes");

const express = require("express");

const cors = require("cors");

const app = express();

const PORT = 5000;

app.use(cors());

app.use(express.json());
app.use("/api/predict", predictRoutes);

app.get("/", (req, res) => {

    res.send("ExoTherm API is running.");

});

app.listen(PORT, () => {

    console.log(`Server running on port ${PORT}`);

});