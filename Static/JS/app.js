import { getJSON } from "./api.js";
import { loadPanel, formatPct } from "./ui.js";

let currentClassId = null;

async function init() {
    const select = document.getElementById("class-select");
    const classes = await getJSON("/classes");

for (const c of classes) {
    const option = document.createElement("option");
    option.value = c.id;
    const summary = await getJSON(`/classes/${c.id}/summary`);
    option.textContent = `${c.name} (${summary.student_count})`; // textContent, never innerHTML, for data
    select.append(option);
    
}

currentClassId = classes[0].id;
select.addEventListener("change", () => {
    currentClassId = Number(select.value);
    loadClass();
   });

   loadClass();
}
function loadClass() {
    console.log("Loading class", currentClassId);
// You will add one line here per panel in the next steps
}
init();