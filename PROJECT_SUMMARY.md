# RAN Log Analysis AI Agent - Project Summary

## 📋 Overview

This project is a complete AI-powered system for analyzing Radio Access Network (RAN) logs from OpenAirInterface-based systems (like IOS-MCN). It provides intelligent insights, anomaly detection, and recommendations based on logs from all RAN layers (PHY, MAC, RLC, PDCP).

## 🎯 Key Features

1. **AI-Powered Analysis**: Uses free and efficient LLM models (Transformers/Ollama) for generating insights
2. **Multi-Layer Support**: Analyzes logs from PHY, MAC, RLC, and PDCP layers
3. **Smart Log Parsing**: Automatically identifies patterns, errors, warnings, and metrics
4. **Performance Metrics**: Extracts throughput, latency, packet loss, signal quality, etc.
5. **Anomaly Detection**: Identifies unusual patterns and potential issues
6. **Interactive Frontend**: Beautiful, responsive web interface
7. **Fast & Efficient**: Optimized for quick analysis of large log files

## 🏗️ Architecture

```
┌─────────────────┐
│   Frontend      │  HTML/CSS/JavaScript
│   (Browser)     │  - Interactive UI
│                 │  - Log upload/input
│                 │  - Results visualization
└────────┬────────┘
         │ HTTP/REST API
         ▼
┌─────────────────┐
│   Backend       │  FastAPI (Python)
│   (Port 8000)   │  - REST API endpoints
│                 │  - Request handling
└────────┬────────┘
         │
         ├─────────────────┐
         │                 │
         ▼                 ▼
┌──────────────┐   ┌──────────────┐
│ Log Parser   │   │ LLM Service  │
│              │   │              │
│ - Pattern    │   │ - Transformers│
│   matching   │   │ - Ollama     │
│ - Extraction │   │ - Mock       │
│ - Metrics    │   │              │
└──────────────┘   └──────────────┘
         │                 │
         └────────┬────────┘
                  ▼
         ┌─────────────────┐
         │ RAN Log Analyzer│
         │                 │
         │ - Orchestration │
         │ - Insight Gen   │
         │ - Summary       │
         └─────────────────┘
```

## 📁 Project Structure

```
repo/
├── backend/                    # Backend API server
│   ├── main.py                # FastAPI application entry point
│   ├── agent/                  # AI agent modules
│   │   ├── __init__.py
│   │   ├── ran_log_analyzer.py    # Main analyzer orchestrator
│   │   ├── llm_service.py          # LLM integration (Transformers/Ollama)
│   │   └── log_parser.py           # Log parsing and pattern matching
│   └── requirements.txt       # Python dependencies
│
├── frontend/                   # Web interface
│   ├── index.html             # Main HTML page
│   ├── styles.css             # Styling
│   └── app.js                 # Frontend JavaScript logic
│
├── README.md                   # Full documentation
├── QUICK_START.md             # Quick start guide
├── SETUP.md                    # Detailed setup instructions
├── PROJECT_SUMMARY.md          # This file
└── requirements.txt            # Root requirements (same as backend)
```

## 🚀 Step-by-Step Setup Procedure

### Step 1: Prerequisites

- **Python 3.8+**: Download from [python.org](https://www.python.org/downloads/)
- **4GB+ RAM**: For LLM models (optional if using Ollama)
- **Web Browser**: Chrome, Firefox, Edge, or Safari

### Step 2: Setup Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Note**: Installing `transformers` and `torch` can take time and requires ~2GB disk space. For faster setup:
- Comment out `transformers` and `torch` in `requirements.txt` to use mock mode
- Or use Ollama instead (see Step 4)

### Step 3: Start Backend Server

```bash
# Make sure you're in backend directory with venv activated
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Keep this terminal open!**

### Step 4: (Optional) Configure LLM

#### Option A: Use Ollama (Recommended)

1. Install Ollama from [ollama.ai](https://ollama.ai)
2. Pull a model:
   ```bash
   ollama pull phi        # Small and fast (recommended)
   # or
   ollama pull llama2     # Better quality
   ```
3. Edit `backend/agent/llm_service.py`:
   ```python
   llm_service = LLMService(model_type="ollama")
   ```

#### Option B: Use Transformers (Default)

- Already configured by default
- Downloads model on first use (~500MB for distilgpt2)
- Works offline once downloaded

#### Option C: Mock Mode (Testing)

- Works without any LLM
- Provides structured mock insights
- Good for testing the system

### Step 5: Open Frontend

**Option 1: Direct File (Simplest)**
- Navigate to `frontend/` folder
- Double-click `index.html`
- It will open in your default browser

**Option 2: HTTP Server (Recommended)**
```bash
# In a new terminal
cd frontend
python -m http.server 8080
```
Then open `http://localhost:8080` in your browser.

### Step 6: Test the System

1. In the web interface, click **"Load Sample Logs"**
2. Sample RAN logs will populate the text area
3. Click **"Analyze Logs"**
4. Wait for analysis (a few seconds)
5. Review the generated insights!

## 📖 Usage Guide

### Analyzing Logs

1. **Upload File**: Click "Upload Log File" and select your `.log` or `.txt` file
   - Or paste logs directly into the text area

2. **Select Options**:
   - **RAN Layer**: Choose specific layer (PHY, MAC, RLC, PDCP) or "All Layers"
   - **Analysis Type**: 
     - Quick: Fast analysis with basic insights
     - Comprehensive: Detailed analysis (default)
     - Deep: Most thorough analysis (slower)

3. **Analyze**: Click "Analyze Logs" button

4. **Review Results**:
   - **Summary**: Overview of analysis
   - **Metrics**: Performance metrics (throughput, latency, etc.)
   - **AI Insights**: LLM-generated analysis
   - **Key Findings**: Important issues identified
   - **Recommendations**: Actionable suggestions
   - **Anomalies**: Unusual patterns detected
   - **Charts**: Visual representation

### Supported Log Formats

The system supports various log formats, including:

```
[2024-01-15 10:30:15.123] [PHY] [INFO] Initializing physical layer
[2024-01-15 10:30:16.201] [MAC] [INFO] Scheduling UE 1
[2024-01-15 10:30:17.100] [PHY] [ERROR] CRC failure detected
[2024-01-15 10:30:17.500] [PHY] [INFO] Throughput: 450 Mbps, Latency: 2.3 ms
```

## 🔧 API Endpoints

The backend provides these REST API endpoints:

- `GET /` - Health check
- `POST /api/analyze` - Analyze logs (JSON body)
- `POST /api/analyze/upload` - Upload and analyze log file
- `GET /api/layers` - Get supported RAN layers
- `GET /api/sample-logs` - Get sample logs for testing

### Example API Call

```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "logs": "[2024-01-15] [PHY] [INFO] Sample log entry",
    "layer_type": "all",
    "analysis_type": "comprehensive"
  }'
```

## 🎨 Frontend Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Analysis**: Instant feedback during processing
- **Visual Charts**: Interactive charts using Chart.js
- **Error Handling**: Clear error messages and validation
- **Sample Data**: Built-in sample logs for testing

## 🔍 What the AI Agent Does

1. **Log Parsing**:
   - Identifies log entries by layer (PHY, MAC, RLC, PDCP)
   - Extracts timestamps, log levels, and messages
   - Detects errors and warnings
   - Counts log entries per layer

2. **Metrics Extraction**:
   - Throughput (Mbps, Gbps)
   - Latency (ms, us)
   - Packet loss percentage
   - Signal quality (SNR, SINR, RSRP)
   - Connection counts

3. **AI Analysis**:
   - Generates insights using LLM
   - Identifies patterns and trends
   - Detects anomalies
   - Provides recommendations

4. **Results Aggregation**:
   - Creates human-readable summary
   - Structures findings and recommendations
   - Calculates health scores
   - Formats data for visualization

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use?**
- Change port in `backend/main.py`: `port=8001`
- Update `API_BASE_URL` in `frontend/app.js`

**Import errors?**
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

**LLM not working?**
- For Transformers: Check internet connection (first download)
- For Ollama: Verify it's running: `ollama list`
- Use mock mode for testing

### Frontend Issues

**Can't connect to backend?**
- Verify backend is running on port 8000
- Check browser console (F12) for errors
- Verify CORS is enabled (it is by default)

**Page not loading?**
- Try using an HTTP server instead of opening file directly
- Check browser console for errors

## 🚀 Performance Tips

1. **For Speed**:
   - Use "Quick Analysis" mode
   - Use Ollama with small models (phi, tinyllama)
   - Process smaller log files

2. **For Quality**:
   - Use "Deep Analysis" mode
   - Use Ollama with larger models (llama2, mistral)
   - Enable GPU acceleration (if available)

3. **For Testing**:
   - Use mock mode (comment out transformers/torch)
   - Use sample logs
   - Process small log files

## 📚 Additional Resources

- **Full Documentation**: See [README.md](README.md)
- **Quick Start**: See [QUICK_START.md](QUICK_START.md)
- **Detailed Setup**: See [SETUP.md](SETUP.md)
- **OpenAirInterface**: [GitLab](https://gitlab.eurecom.fr/oai/openairinterface5g)
- **IOS-MCN**: [GitHub](https://github.com/ios-mcn/ios-mcn-releases)

## 🎯 Next Steps

1. ✅ Set up the system (Steps 1-6 above)
2. ✅ Test with sample logs
3. 📤 Upload your own RAN logs
4. 🔍 Experiment with different analysis types
5. 📊 Export results (feature coming soon)
6. 🔧 Customize for your specific needs

## 📝 Notes

- The system is designed to work with logs from OpenAirInterface-based systems
- It can handle logs from any RAN layer (PHY, MAC, RLC, PDCP)
- LLM insights improve with more context (longer logs)
- Performance depends on log size and LLM model choice

## 🎉 You're Ready!

Follow the steps above to get started. The system is ready to analyze your RAN logs and provide intelligent insights!

---

**Built for analyzing RAN logs from OpenAirInterface-based systems** 📡🤖

