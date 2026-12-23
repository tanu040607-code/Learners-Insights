
import { getJSON } from "./api.js";
import { loadPanel, formatPct } from "./ui.js";
import { drawTrend } from "./charts.js";

let currentClassId = null;

async function init() {
    const select = document.getElementById("class-select");
    const classes = await getJSON("/classes");

    for (const c of classes) {
        const option = document.createElement("option");
        option.value = c.id;

        const summary = await getJSON(`/classes/${c.id}/summary`);
        option.textContent = `${c.name} (${summary.student_count})`;

        select.append(option);
    }

    currentClassId = classes[0].id;

    select.addEventListener("change", () => {
        currentClassId = Number(select.value);
        loadClass();
    });

    loadClass();
}

function renderSummary(s) {
    const finding = document.getElementById("class-finding");
    finding.textContent = `Class ${s.class_id} averages ${formatPct(s.class_average_percentage)}`;

    const cards = [
        ["Students", s.student_count],
        ["Class average", formatPct(s.class_average_percentage)],
        ["Pass rate", formatPct(s.pass_rate_percentage)],
        ["Attendance", formatPct(s.attendance_rate_percentage)],
    ];

    const box = document.getElementById("summary");
    box.innerHTML = "";

    for (const [label, value] of cards) {
        const card = document.createElement("div");
        card.className = "card";

        const number = document.createElement("strong");
        number.textContent = value;

        const text = document.createElement("span");
        text.textContent = label;

        card.append(number, text);
        box.append(card);
    }
}

function loadClass() {
    loadPanel(
        "summary-panel",
        () => getJSON(`/classes/${currentClassId}/summary`),
        renderSummary
    );

    loadPanel(
        "trend-panel",
        () => getJSON(`/classes/${currentClassId}/trend`),
        drawTrend
    );
}

init();
