
let allTickets = [];
let charts = {};

const colors = [
    "#3b82f6",
    "#22c55e",
    "#f97316",
    "#ef4444",
    "#a855f7",
    "#eab308",
    "#06b6d4",
    "#ec4899"
];

function escapeHTML(value) {
    const div = document.createElement("div");
    div.textContent = String(value ?? "");
    return div.innerHTML;
}

async function request(url, options = {}) {

    const response = await fetch(url, options);
    const data = await response.json();

    if (!response.ok) {
        throw new Error(
            typeof data.detail === "string"
                ? data.detail
                : "Request failed"
        );
    }

    return data;
}

document.getElementById("ticketForm")
    .addEventListener("submit", async function(event) {

    event.preventDefault();

    const subject = document.getElementById("subject").value;
    const body = document.getElementById("body").value;

    const status = document.getElementById("status");
    const button = document.getElementById("analyzeButton");

    status.textContent = "Analyzing ticket using Gemini AI...";
    button.disabled = true;

    try {

        const result = await request("/classify", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ subject, body })
        });

        showResult(result);

        status.textContent = "Ticket classified successfully!";

        await refreshDashboard();

    } catch (error) {

        status.textContent = error.message;

    } finally {

        button.disabled = false;
    }
});

function showResult(ticket) {

    document.getElementById("result").innerHTML = `

        <div class="result-row">
            <strong>Category:</strong>
            ${escapeHTML(ticket.category)}
        </div>

        <div class="result-row">
            <strong>Priority:</strong>
            <span class="priority ${escapeHTML(ticket.priority)}">
                ${escapeHTML(ticket.priority)}
            </span>
        </div>

        <div class="result-row">
            <strong>Sentiment:</strong>
            ${escapeHTML(ticket.sentiment)}
        </div>

        <div class="result-row">
            <strong>Assigned Team:</strong>
            ${escapeHTML(ticket.team)}
        </div>

        <div class="reply-box">
            <strong>AI Draft Reply</strong>
            <p>${escapeHTML(ticket.reply)}</p>
        </div>
    `;
}

async function uploadCSV() {

    const file = document.getElementById("csvFile").files[0];
    const status = document.getElementById("uploadStatus");
    const button = document.getElementById("uploadButton");

    if (!file) {
        status.textContent = "Please select a CSV file.";
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    status.textContent = "Processing tickets. Please wait...";
    button.disabled = true;

    try {

        const result = await request("/upload", {
            method: "POST",
            body: formData
        });

        status.textContent =
            `Processed: ${result.total_processed} | Failed: ${result.failed}`;

        await refreshDashboard();

    } catch (error) {

        status.textContent = error.message;

    } finally {

        button.disabled = false;
    }
}

function createChart(id, type, data) {

    if (charts[id]) {
        charts[id].destroy();
    }

    charts[id] = new Chart(
        document.getElementById(id),
        {
            type: type,

            data: {
                labels: Object.keys(data),

                datasets: [{
                    label: "Tickets",
                    data: Object.values(data),
                    backgroundColor: colors,
                    borderWidth: 0
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: type !== "bar",
                        labels: {
                            color: "#e2e8f0"
                        }
                    }
                },

                ...(type === "bar" ? {
                    scales: {
                        x: {
                            ticks: { color: "#94a3b8" },
                            grid: { color: "#334155" }
                        },
                        y: {
                            beginAtZero: true,
                            ticks: {
                                color: "#94a3b8",
                                precision: 0
                            },
                            grid: { color: "#334155" }
                        }
                    }
                } : {})
            }
        }
    );
}

async function refreshDashboard() {

    const stats = await request("/statistics");

    document.getElementById("totalTickets").textContent =
        stats.total_tickets;

    document.getElementById("criticalTickets").textContent =
        stats.critical_tickets;

    document.getElementById("highPriority").textContent =
        stats.high_priority;

    document.getElementById("classifiedTickets").textContent =
        stats.total_tickets;

    allTickets = await request("/tickets");

    renderTickets();

    if (typeof Chart !== "undefined") {

        createChart("categoryChart", "bar", stats.categories);

        createChart("priorityChart", "doughnut", stats.priorities);

        createChart("sentimentChart", "pie", stats.sentiments);

        createChart("teamChart", "bar", stats.teams);

    } else {

        document.getElementById("status").textContent =
            "Chart library unavailable. Check internet connection.";
    }
}

function renderTickets() {

    const search = document.getElementById("search")
        .value.toLowerCase();

    const category = document.getElementById("categoryFilter").value;

    const priority = document.getElementById("priorityFilter").value;

    const filtered = allTickets.filter(ticket => {

        const matchesSearch =
            ticket.subject.toLowerCase().includes(search) ||
            ticket.body.toLowerCase().includes(search);

        const matchesCategory =
            !category || ticket.category === category;

        const matchesPriority =
            !priority || ticket.priority === priority;

        return matchesSearch &&
               matchesCategory &&
               matchesPriority;
    });

    document.getElementById("ticketTable").innerHTML =
        filtered.map(ticket => `

            <tr>
                <td>${escapeHTML(ticket.subject)}</td>
                <td>${escapeHTML(ticket.category)}</td>

                <td>
                    <span class="priority ${escapeHTML(ticket.priority)}">
                        ${escapeHTML(ticket.priority)}
                    </span>
                </td>

                <td>${escapeHTML(ticket.sentiment)}</td>
                <td>${escapeHTML(ticket.team)}</td>
                <td>${escapeHTML(ticket.reply)}</td>
            </tr>

        `).join("") ||
        '<tr><td colspan="6">No matching tickets found.</td></tr>';
}

refreshDashboard().catch(error => {
    document.getElementById("status").textContent =
        "Dashboard loading failed: " + error.message;
});
