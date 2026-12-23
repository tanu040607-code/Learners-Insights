
let trendChart = null;

export function drawTrend(rows) {

    // Destroy the previous chart
    if (trendChart) trendChart.destroy();

    // Find the lowest average
    const lowest = rows.reduce((min, row) =>
        row.class_average_percentage < min.class_average_percentage
            ? row
            : min
    );

    // Display the trend explanation
    const first = rows[0];
    const latest = rows[rows.length - 1];

    const finding = document.getElementById("trend-finding");

    finding.textContent =
        `From ${Math.round(first.class_average_percentage)}% in ${first.title} ` +
        `to ${Math.round(latest.class_average_percentage)}% in ${latest.title}. ` +
        `The lowest average was ${Math.round(lowest.class_average_percentage)}% ` +
        `in ${lowest.title}.`;

    // Create the chart
    trendChart = new Chart(document.getElementById("trend-chart"), {
        type: "line",

        data: {
            labels: rows.map((r) => [r.title, r.held_on]),

            datasets: [{
                label: "Class average",

                data: rows.map((r) => r.class_average_percentage),

                borderColor: "#1d1f23",
                tension: 0.25,

                // Highlight the lowest point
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
