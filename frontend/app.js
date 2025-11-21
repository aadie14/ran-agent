// RAN Log Analysis Frontend Application

// Update this if your backend runs on a different port
const API_BASE_URL = 'http://localhost:8000';

// DOM Elements
const logTextArea = document.getElementById('log-text');
const fileInput = document.getElementById('file-input');
const layerTypeSelect = document.getElementById('layer-type');
const analysisTypeSelect = document.getElementById('analysis-type');
const analyzeBtn = document.getElementById('analyze-btn');
const sampleBtn = document.getElementById('sample-btn');
const clearBtn = document.getElementById('clear-btn');
const loadingDiv = document.getElementById('loading');
const resultsDiv = document.getElementById('results');
const userQueryInput = document.getElementById('user-query'); // Added reference

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
});

function setupEventListeners() {
    // Analyze button
    document.getElementById('simulate-btn').addEventListener('click', handleSimulation);

    analyzeBtn.addEventListener('click', handleAnalyze);
    
    // Sample logs button
    sampleBtn.addEventListener('click', loadSampleLogs);
    
    // Clear button
    clearBtn.addEventListener('click', clearAll);
    
    // File input
    fileInput.addEventListener('change', handleFileUpload);
    
    // Allow Enter key to analyze (Ctrl+Enter)
    logTextArea.addEventListener('keydown', (e) => {
        if (e.ctrlKey && e.key === 'Enter') {
            handleAnalyze();
        }
    });
}

async function handleAnalyze() {
    const logs = logTextArea.value.trim();
    // Get the user query (Handle case where element might not exist yet)
    const userQueryElement = document.getElementById('user-query');
    const userQuery = userQueryElement ? userQueryElement.value.trim() : null;
    
    if (!logs) {
        alert('Please enter or upload log data first.');
        return;
    }
    
    // Show loading
    loadingDiv.classList.remove('hidden');
    resultsDiv.classList.add('hidden');
    analyzeBtn.disabled = true;
    
    try {
        const layerType = layerTypeSelect.value;
        const analysisType = analysisTypeSelect.value;
        
        const response = await fetch(`${API_BASE_URL}/api/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                logs: logs,
                layer_type: layerType,
                analysis_type: analysisType,
                user_query: userQuery // Sending the user question
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        displayResults(data);
        
    } catch (error) {
        console.error('Error analyzing logs:', error);
        console.error('Error details:', error.message);
        
        // More helpful error message
        if (error.message.includes('fetch')) {
            alert('Cannot connect to backend server.\n\n' +
                  'Please make sure:\n' +
                  '1. Backend is running (check terminal)\n' +
                  '2. Open frontend via HTTP server (not file://)\n' +
                  '   Run: cd frontend && python -m http.server 8080');
        } else {
            alert('Error analyzing logs. Make sure the backend server is running on port 8000.\n\n' +
                  'Error: ' + error.message);
        }
    } finally {
        loadingDiv.classList.add('hidden');
        analyzeBtn.disabled = false;
    }
}

async function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    try {
        const text = await file.text();
        logTextArea.value = text;
        
        // Auto-analyze if there's content
        if (text.trim()) {
            handleAnalyze();
        }
    } catch (error) {
        console.error('Error reading file:', error);
        alert('Error reading file. Please try again.');
    }
}

async function loadSampleLogs() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/sample-logs`);
        const data = await response.json();
        
        logTextArea.value = data.sample_logs;
        
        // Optionally auto-analyze
        setTimeout(() => handleAnalyze(), 500);
    } catch (error) {
        console.error('Error loading sample logs:', error);
        // Use hardcoded sample if API fails
        logTextArea.value = getDefaultSampleLogs();
    }
}

function getDefaultSampleLogs() {
    return `[2024-01-15 10:30:15.123] [PHY] [INFO] Initializing physical layer with bandwidth 100 MHz
[2024-01-15 10:30:15.145] [PHY] [INFO] Signal strength: -85 dBm, SNR: 25.3 dB
[2024-01-15 10:30:16.201] [MAC] [INFO] Scheduling UE 1 on RB 10-20 with MCS 15
[2024-01-15 10:30:16.203] [MAC] [INFO] HARQ ACK received for TB 1234
[2024-01-15 10:30:16.450] [RLC] [INFO] RLC AM mode: SDU received, SN: 5678
[2024-01-15 10:30:16.455] [RLC] [WARN] RLC retransmission timeout for SN: 5679
[2024-01-15 10:30:16.600] [PDCP] [INFO] PDCP header compression: ratio 0.75
[2024-01-15 10:30:17.100] [PHY] [ERROR] CRC failure detected on TB 1234
[2024-01-15 10:30:17.150] [MAC] [INFO] Scheduling retransmission for TB 1234
[2024-01-15 10:30:17.500] [PHY] [INFO] Throughput: 450 Mbps, Latency: 2.3 ms
[2024-01-15 10:30:18.000] [MAC] [INFO] Active connections: 15 UEs
[2024-01-15 10:30:18.200] [PHY] [INFO] Signal quality degraded: SINR 18.5 dB (threshold: 20 dB)
[2024-01-15 10:30:19.100] [RLC] [INFO] RLC status report received
[2024-01-15 10:30:19.500] [PDCP] [INFO] Sequence number wrap-around handled
[2024-01-15 10:30:20.000] [PHY] [INFO] Frequency offset correction: -125 Hz
[2024-01-15 10:30:20.500] [MAC] [WARN] Buffer overflow detected in queue 3
[2024-01-15 10:30:21.000] [PHY] [INFO] Packet loss: 0.05%
[2024-01-15 10:30:21.500] [RLC] [INFO] RLC reordering window updated
[2024-01-15 10:30:22.000] [MAC] [INFO] CQI feedback received: CQI 12`;
}

function clearAll() {
    logTextArea.value = '';
    // Clear query if exists
    const queryInput = document.getElementById('user-query');
    if (queryInput) queryInput.value = '';
    
    resultsDiv.classList.add('hidden');
    fileInput.value = '';
}

function displayResults(data) {
    resultsDiv.classList.remove('hidden');
    
    // Summary
    document.getElementById('summary-text').textContent = data.summary;
    
    // Metrics Grid
    displayMetrics(data.insights.performance_metrics, data.parsed_data);
    
    // Insights
    displayInsights(data.insights);
    
    // Findings
    displayFindings(data.insights.key_findings);
    
    // Recommendations
    displayRecommendations(data.insights.recommendations);
    
    // Anomalies
    displayAnomalies(data.insights.anomalies);
    
    // Chart
    displayChart(data.insights.performance_metrics, data.parsed_data);
    
    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

function displayMetrics(metrics, parsedData) {
    const grid = document.getElementById('metrics-grid');
    grid.innerHTML = '';
    
    const metricItems = [
        {
            label: 'Total Logs',
            value: parsedData?.total_logs || 0,
            class: ''
        },
        {
            label: 'Errors',
            value: parsedData?.errors || 0,
            class: 'error'
        },
        {
            label: 'Warnings',
            value: parsedData?.warnings || 0,
            class: 'warning'
        },
        {
            label: 'Health Score',
            value: metrics?.health_score ? `${metrics.health_score.toFixed(1)}%` : 'N/A',
            class: metrics?.health_score > 80 ? 'success' : metrics?.health_score > 60 ? 'warning' : 'error'
        },
        {
            label: 'Throughput',
            value: metrics?.throughput ? `${metrics.throughput.toFixed(2)} Mbps` : 'N/A',
            class: ''
        },
        {
            label: 'Latency',
            value: metrics?.latency ? `${metrics.latency.toFixed(2)} ms` : 'N/A',
            class: ''
        }
    ];
    
    metricItems.forEach(item => {
        const div = document.createElement('div');
        div.className = 'metric-item';
        div.innerHTML = `
            <div class="metric-label">${item.label}</div>
            <div class="metric-value ${item.class}">${item.value}</div>
        `;
        grid.appendChild(div);
    });
}

function displayInsights(insights) {
    const content = document.getElementById('insights-content');
    content.textContent = insights.raw_analysis || 'No insights generated.';
}

function displayFindings(findings) {
    const list = document.getElementById('findings-list');
    list.innerHTML = '';
    
    if (!findings || findings.length === 0) {
        list.innerHTML = '<li>No specific findings identified.</li>';
        return;
    }
    
    findings.forEach(finding => {
        const li = document.createElement('li');
        li.textContent = finding;
        list.appendChild(li);
    });
}

function displayRecommendations(recommendations) {
    const list = document.getElementById('recommendations-list');
    list.innerHTML = '';
    
    if (!recommendations || recommendations.length === 0) {
        list.innerHTML = '<li>Continue monitoring network performance.</li>';
        return;
    }
    
    recommendations.forEach(rec => {
        const li = document.createElement('li');
        li.textContent = rec;
        list.appendChild(li);
    });
}

function displayAnomalies(anomalies) {
    const content = document.getElementById('anomalies-content');
    content.innerHTML = '';
    
    if (!anomalies || anomalies.length === 0) {
        content.innerHTML = '<p>No anomalies detected. Network is operating normally.</p>';
        return;
    }
    
    anomalies.forEach(anomaly => {
        const div = document.createElement('div');
        div.className = 'anomaly-item';
        div.innerHTML = `
            <div class="anomaly-severity ${anomaly.severity}">${anomaly.severity.toUpperCase()}</div>
            <div><strong>${anomaly.type}:</strong> ${anomaly.description}</div>
        `;
        content.appendChild(div);
    });
}

function displayChart(metrics, parsedData) {
    const ctx = document.getElementById('metrics-chart').getContext('2d');
    
    // Destroy existing chart if it exists
    if (window.metricsChart) {
        window.metricsChart.destroy();
    }
    
    const layerCounts = parsedData?.layer_distribution || {};
    
    window.metricsChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(layerCounts).map(k => k.toUpperCase()),
            datasets: [{
                label: 'Log Entries per Layer',
                data: Object.values(layerCounts),
                backgroundColor: [
                    'rgba(37, 99, 235, 0.8)',
                    'rgba(16, 185, 129, 0.8)',
                    'rgba(245, 158, 11, 0.8)',
                    'rgba(139, 92, 246, 0.8)'
                ],
                borderColor: [
                    'rgba(37, 99, 235, 1)',
                    'rgba(16, 185, 129, 1)',
                    'rgba(245, 158, 11, 1)',
                    'rgba(139, 92, 246, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                title: {
                    display: true,
                    text: 'Log Distribution by RAN Layer'
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}
async function handleSimulation() {
    const loadingDiv = document.getElementById('loading');
    const logTextArea = document.getElementById('log-text');

    // Show loading
    loadingDiv.classList.remove('hidden');

    try {
        const response = await fetch(`${API_BASE_URL}/api/simulate`, {
            method: 'POST'
        });

        if (!response.ok) throw new Error("Simulation failed");

        const data = await response.json();

        // 1. Populate the text area with the simulated logs
        logTextArea.value = data.logs;

        // 2. Show the results section so we can see the chart
        document.getElementById('results').classList.remove('hidden');

        // 3. Render the Line Chart
        renderSimulationChart(data.chart_data);

        // 4. Automatically analyze these new logs after a short delay
        setTimeout(() => {
            document.getElementById('analyze-btn').click();
        }, 1000);

    } catch (error) {
        alert("Error running simulation: " + error.message);
    } finally {
        loadingDiv.classList.add('hidden');
    }
}

function renderSimulationChart(chartData) {
    const ctx = document.getElementById('simulation-chart').getContext('2d');

    // Destroy old chart if exists
    if (window.simChart) {
        window.simChart.destroy();
    }

    window.simChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: chartData.labels,
            datasets: [
                {
                    label: 'Throughput (Mbps)',
                    data: chartData.throughput,
                    borderColor: '#2563eb', // Blue
                    backgroundColor: 'rgba(37, 99, 235, 0.1)',
                    yAxisID: 'y',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'SNR (dB)',
                    data: chartData.snr,
                    borderColor: '#10b981', // Green
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    yAxisID: 'y1',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            scales: {
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    title: { display: true, text: 'Throughput (Mbps)' }
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    title: { display: true, text: 'SNR (dB)' },
                    grid: {
                        drawOnChartArea: false,
                    },
                }
            }
        }
    });
}