const API_URL = "http://127.0.0.1:8000";


// Fetch data from backend
async function fetchAPI(endpoint) {
    const response = await fetch(`${API_URL}${endpoint}`);

    if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
}


// Load dashboard statistics
async function loadStats() {
    try {
        const result = await fetchAPI("/crawler-stats");
        const stats = result.statistics;

        document.getElementById("totalRuns").textContent =
            stats.total_runs ?? 0;

        document.getElementById("successfulRuns").textContent =
            stats.successful_runs ?? 0;

        document.getElementById("failedRuns").textContent =
            stats.failed_runs ?? 0;

        document.getElementById("successRate").textContent =
            `${stats.success_rate_percentage ?? 0}%`;

        document.getElementById("bandwidth").textContent =
            `${stats.total_bandwidth_mb ?? 0} MB`;

    } catch (error) {
        console.error("Statistics error:", error);
    }
}


// Load proxy status
async function loadProxyStatus() {
    try {
        const proxy = await fetchAPI("/proxy-status");

        document.getElementById("proxyStatus").textContent =
            proxy.status;

    } catch (error) {
        document.getElementById("proxyStatus").textContent =
            "Unavailable";
    }
}


// Load scheduled crawlers
async function loadScheduledJobs() {
    const container = document.getElementById("scheduledJobs");

    try {
        const result = await fetchAPI("/schedule");

        const jobs = Array.isArray(result)
            ? result
            : result.scheduled_jobs || result.jobs || [];

        if (jobs.length === 0) {
            container.textContent = "No scheduled crawlers found.";
            return;
        }

        let html = `
            <table>
                <tr>
                    <th>Job ID</th>
                    <th>URL</th>
                    <th>Interval</th>
                    <th>Next Run</th>
                </tr>
        `;

        jobs.forEach(job => {
            html += `
                <tr>
                    <td>${job.job_id ?? "--"}</td>
                    <td>${job.url ?? "--"}</td>
                    <td>${job.interval_minutes ?? "--"} minutes</td>
                    <td>${job.next_run_time ?? "--"}</td>
                </tr>
            `;
        });

        container.innerHTML = html + "</table>";

    } catch (error) {
        container.textContent = "Unable to load scheduled crawlers.";
        console.error(error);
    }
}


// Load recent crawler runs
async function loadRecentRuns() {
    const container = document.getElementById("recentRuns");

    try {
        const result = await fetchAPI(
            "/crawler-runs?page=1&limit=5"
        );

        const runs = result.crawler_runs || [];

        if (runs.length === 0) {
            container.textContent = "No crawler runs found.";
            return;
        }

        let html = `
            <table>
                <tr>
                    <th>Run ID</th>
                    <th>URL</th>
                    <th>Status</th>
                    <th>Downloaded Bytes</th>
                </tr>
        `;

        runs.forEach(run => {
            html += `
                <tr>
                    <td>${run.id ?? "--"}</td>
                    <td>${run.url ?? "--"}</td>
                    <td>
                        <span class="status ${
                            run.status === "Success"
                                ? "status-success"
                                : run.status === "Failed"
                                    ? "status-failed"
                                    : run.status === "Running"
                                        ? "status-running"
                                        : "status-unknown"
                        }">
                            ${run.status ?? "Unknown"}
                        </span>
                    </td>
                    <td>${run.bytes_downloaded ?? 0}</td>
                </tr>
            `;
        });

        container.innerHTML = html + "</table>";

    } catch (error) {
        container.textContent = "Unable to load crawler history.";
        console.error(error);
    }
}


// Refresh all dashboard information
async function loadDashboard() {
    await Promise.all([
        loadStats(),
        loadProxyStatus(),
        loadScheduledJobs(),
        loadRecentRuns()
    ]);
}


// Load dashboard when page opens
loadDashboard();