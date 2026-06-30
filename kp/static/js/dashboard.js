document.addEventListener("DOMContentLoaded", function () {

    const data = window.DASHBOARD_DATA;

    if (!data) {
        console.error("DASHBOARD_DATA not found");
        return;
    }

    const atpData = data.atp;
    const onairData = data.onair;

    function createChart(id, type, labels, values, extraOptions = {}) {

        const el = document.getElementById(id);
        if (!el) return;

        new Chart(el, {
            type: type,
            data: {
                labels: labels,
                datasets: [{
                    data: values,
                    borderWidth: 2,
                    backgroundColor: type === 'bar'
                        ? 'rgba(8,145,178,0.7)'
                        : 'rgba(37,99,235,0.15)',
                    borderColor: type === 'bar'
                        ? '#0891b2'
                        : '#2563eb',
                    ...(type === 'line'
                        ? { tension: 0.4, fill: true }
                        : {})
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                ...extraOptions
            }
        });
    }

    // ATP LINE CHART
    createChart(
        "atpChart",
        "line",
        atpData.labels,
        atpData.totals
    );

    // ONAIR BAR CHART
    createChart(
        "onairChart",
        "bar",
        onairData.labels,
        onairData.totals,
        {
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: { stepSize: 1 }
                }
            }
        }
    );

});