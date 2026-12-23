
let trendChart = null;
let topicsChart = null;

export function drawTrend(rows) {

    if (trendChart) trendChart.destroy();

    const lowest = rows.reduce((min, row) =>
        row.class_average_percentage < min.class_average_percentage
            ? row
            : min
    );

    const first = rows[0];
    const latest = rows[rows.length - 1];

    const finding = document.getElementById("trend-finding");

    finding.textContent =
        `From ${Math.round(first.class_average_percentage)}% in ${first.title} ` +
        `to ${Math.round(latest.class_average_percentage)}% in ${latest.title}. ` +
        `The lowest average was ${Math.round(lowest.class_average_percentage)}% ` +
        `in ${lowest.title}.`;

    trendChart = new Chart(document.getElementById("trend-chart"), {
        type: "line",

        data: {
            labels: rows.map((r) => [r.title, r.held_on]),

            datasets: [{
                label: "Class average",
                data: rows.map((r) => r.class_average_percentage),
                borderColor: "#1d1f23",
                tension: 0.25,

                pointBackgroundColor: rows.map((r) =>
                    r === lowest ? "#e8590c" : "#1d1f23"
                ),

                pointRadius: 5,
            }],
        },

        options: {
            maintainAspectRatio: false,

            plugins: {
                legend: { display: false }
            },

            scales: {
                y: {
                    min: 0,
                    max: 100,
                    ticks: {
                        callback: (v) => v + "%"
                    }
                }
            }
        }
    });
}

export function drawTopics(rows) {

    // Destroy the previous chart
    if (topicsChart) topicsChart.destroy();

    // Create the topics chart
    topicsChart = new Chart(document.getElementById("topics-chart"), {
        type: "bar",

        data: {
            labels: rows.map((r) => r.topic_name),

            datasets: [{
                label: "Topic average",

                data: rows.map((r) => r.average_percentage),

                // Orange below 60%, grey otherwise
                backgroundColor: rows.map((r) =>
                    r.average_percentage < 60 ? "#e8590c" : "#555a62"
                ),
            }],
        },

        options: {
            indexAxis: "y",

            maintainAspectRatio: false,

            plugins: {
                legend: { display: false }
            },

            scales: {
                x: {
                    min: 0,
                    max: 100,
                    ticks: {
                        callback: (v) => v + "%"
                    }
                }
            }
        }
    });
}

let distributionChart = null;

export function drawDistribution(rows) {

    if (distributionChart) distributionChart.destroy();

    const bands = ["0-39%", "40-59%", "60-79%", "80-100%"];

    const counts = bands.map((band) => {
        const found = rows.find((r) => r.score_range === band);
        return found ? found.student_count : 0;
    });

    const colors = bands.map((band) =>
        band === "0-39%" ? "#e8590c" : "#555a62"
    );

    distributionChart = new Chart(
        document.getElementById("distribution-chart"),
        {
            type: "bar",

            data: {
                labels: bands,

                datasets: [{
                    label: "Number of students",
                    data: counts,
                    backgroundColor: colors,
                }],
            },

            options: {
                maintainAspectRatio: false,

                plugins: {
                    legend: { display: false }
                },

                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0
                        }
                    }
                }
            }
        }
    );
}
