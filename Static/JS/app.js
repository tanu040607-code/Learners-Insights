
import { getJSON } from "./api.js";
import { loadPanel, formatPct } from "./ui.js";
import { drawTrend, drawTopics, drawDistribution } from "./charts.js";

let currentClassId = null;
let currentSubjectId = null;

async function init() {
    const select = document.getElementById("class-select");
    const classes = await getJSON("/classes");
    const subjects = await getJSON("/subjects");

    for (const c of classes) {
        const option = document.createElement("option");
        option.value = c.id;

        const summary = await getJSON(`/classes/${c.id}/summary`);
        option.textContent = `${c.name} (${summary.student_count})`;

        select.append(option);
    }

    currentClassId = classes[0].id;

    createSubjectButtons(subjects);

    select.addEventListener("change", () => {
        currentClassId = Number(select.value);
        loadClass();
    });

    loadClass();
}

function createSubjectButtons(subjects) {
    const filter = document.getElementById("subject-filter");

    filter.innerHTML = "";

    const allButton = document.createElement("button");
    allButton.textContent = "All";
    allButton.dataset.subjectId = "all";
    allButton.setAttribute("aria-pressed", "true");
    filter.append(allButton);

    for (const subject of subjects) {
        const button = document.createElement("button");

        button.textContent = subject.name;
        button.dataset.subjectId = subject.id;
        button.setAttribute("aria-pressed", "false");

        filter.append(button);
    }

    filter.addEventListener("click", (event) => {
        const button = event.target.closest("button");

        if (!button) return;

        const subjectId = button.dataset.subjectId;

        currentSubjectId = subjectId === "all"
            ? null
            : Number(subjectId);

        filter.querySelectorAll("button").forEach((btn) => {
            btn.setAttribute(
                "aria-pressed",
                btn === button ? "true" : "false"
            );
        });

        loadTopics();
    });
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

function loadTopics() {
    let url = `/classes/${currentClassId}/topics`;

    if (currentSubjectId !== null) {
        url += `?subject_id=${currentSubjectId}`;
    }

    loadPanel("topics-panel", () => getJSON(url), drawTopics);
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

    loadTopics();

    loadPanel(
        "distribution-panel",
        () => getJSON(`/classes/${currentClassId}/distribution`),
        drawDistribution
);
}

init();
