import {

Activity,

Brain,

Database,

Satellite

} from "lucide-react";

function MissionPanel({ formData }) {

const starTemp = Number(formData.st_teff);

let starClass="--";

if(starTemp>=30000) starClass="O-type";
else if(starTemp>=10000) starClass="B-type";
else if(starTemp>=7500) starClass="A-type";
else if(starTemp>=6000) starClass="F-type";
else if(starTemp>=5200) starClass="G-type";
else if(starTemp>=3700) starClass="K-type";
else if(starTemp>0) starClass="M-type";

return(

<div className="mission-card">

<h2>

Mission Telemetry

</h2>

<div className="mission-item">

<Database size={18}/>

<span>Dataset</span>

<strong>NASA</strong>

</div>

<div className="mission-item">

<Brain size={18}/>

<span>Model</span>

<strong>Random Forest</strong>

</div>

<div className="mission-item">

<Satellite size={18}/>

<span>Host Star</span>

<strong>{starClass}</strong>

</div>

<div className="mission-item">

<Activity size={18}/>

<span>Status</span>

<strong>

{starTemp?"ONLINE":"WAITING"}

</strong>

</div>

</div>

);

}

export default MissionPanel;