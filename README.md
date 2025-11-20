# RAN Log Analysis AI Agent

An intelligent AI-powered system for analyzing Radio Access Network (RAN) logs from OpenAirInterface-based systems. This tool provides comprehensive insights, anomaly detection, and recommendations based on logs from PHY, MAC, RLC, and PDCP layers.

## Features

- 🤖 **AI-Powered Analysis**: Uses free and efficient LLM models for generating insights
- 📊 **Multi-Layer Support**: Analyzes logs from all RAN layers (PHY, MAC, RLC, PDCP)
- 🔍 **Smart Parsing**: Automatically identifies log patterns, errors, and warnings
- 📈 **Performance Metrics**: Extracts throughput, latency, packet loss, and more
- ⚠️ **Anomaly Detection**: Identifies unusual patterns and potential issues
- 💡 **Actionable Insights**: Provides recommendations based on log analysis
- 🎨 **Interactive Frontend**: Beautiful, responsive web interface
- ⚡ **Fast & Efficient**: Optimized for quick analysis of large log files

## Architecture

```
┌─────────────┐
│   Frontend  │ (HTML/CSS/JS)
│  (Browser)  │
└──────┬──────┘
       │ HTTP/REST
       ▼
┌─────────────┐
│   Backend   │ (FastAPI)
│     API     │
└──────┬──────┘
       │
       ├──► Log Parser (Pattern matching & extraction)
       │
       └──► LLM Service (AI insights generation)
            ├──► Transformers (Hugging Face)
            └──► Ollama (Alternative)
```

## Step-by-Step Setup Procedure

### Prerequisites

- Python 3.8 or higher
- Node.js (optional, for serving frontend)
- 4GB+ RAM (for local LLM models)
- Git

### Step 1: Clone and Navigate

```bash
cd backend
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: The `transformers` and `torch` packages are large. For faster setup, you can:

1. **Option A**: Use Ollama (recommended for faster startup)
   ```bash
   # Install Ollama from https://ollama.ai
   # Then run: ollama pull llama2
   # Edit backend/agent/llm_service.py to use model_type="ollama"
   ```

2. **Option B**: Install minimal dependencies (for testing without LLM)
   - Comment out `transformers` and `torch` in `requirements.txt`
   - The system will use mock insights

### Step 4: Start Backend Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Step 5: Open Frontend

1. **Option A**: Open `frontend/index.html` directly in your browser
   - File path: `frontend/index.html`
   - Double-click or use: `start frontend/index.html` (Windows)

2. **Option B**: Use a simple HTTP server
   ```bash
   # Python
   cd frontend
   python -m http.server 8080
   
   # Node.js
   npx http-server frontend -p 8080
   ```

3. Navigate to `http://localhost:8080` (or open the HTML file directly)

### Step 6: Test the System

1. Click "Load Sample Logs" to see example RAN logs
2. Click "Analyze Logs" to process them
3. Review the generated insights, metrics, and recommendations

## Usage

### Via Web Interface

1. **Upload Log File**: Click "Upload Log File" and select your log file
2. **Or Paste Logs**: Copy and paste logs into the text area
3. **Select Layer**: Choose the RAN layer to analyze (or "All Layers")
4. **Choose Analysis Type**: Quick, Comprehensive, or Deep
5. **Click Analyze**: Review the generated insights

### Via API

```bash
# Analyze logs via API
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "logs": "[2024-01-15] [PHY] [INFO] Sample log entry",
    "layer_type": "all",
    "analysis_type": "comprehensive"
  }'
```

## Project Structure

```
.
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── ran_log_analyzer.py # Main analyzer agent
│   │   ├── llm_service.py      # LLM integration
│   │   └── log_parser.py       # Log parsing logic
│   └── requirements.txt
├── frontend/
│   ├── index.html              # Main UI
│   ├── styles.css              # Styling
│   └── app.js                  # Frontend logic
└── README.md
```

## LLM Configuration

### Option 1: Hugging Face Transformers (Local)

- **Model**: `distilgpt2` (default, fast and small)
- **Pros**: Works offline, free, no API keys
- **Cons**: Lower quality insights, requires GPU for best performance
- **Setup**: Automatically downloads on first use

### Option 2: Ollama (Recommended)

1. Install Ollama from https://ollama.ai
2. Pull a model: `ollama pull llama2` (or `mistral`, `phi`)
3. Set environment variable: `export OLLAMA_BASE_URL=http://localhost:11434`
4. Edit `backend/agent/llm_service.py`: Change `model_type="ollama"`

### Option 3: Mock Mode (Testing)

- Works without LLM
- Provides structured mock insights
- Good for testing the system

## Sample RAN Log Format

The system supports various log formats. Example:

```
[2024-01-15 10:30:15.123] [PHY] [INFO] Initializing physical layer
[2024-01-15 10:30:16.201] [MAC] [INFO] Scheduling UE 1 on RB 10-20
[2024-01-15 10:30:17.100] [PHY] [ERROR] CRC failure detected
[2024-01-15 10:30:17.500] [PHY] [INFO] Throughput: 450 Mbps, Latency: 2.3 ms
```

## API Endpoints

- `GET /` - Health check
- `POST /api/analyze` - Analyze logs (JSON)
- `POST /api/analyze/upload` - Upload and analyze log file
- `GET /api/layers` - Get supported RAN layers
- `GET /api/sample-logs` - Get sample logs for testing

## Troubleshooting

### Backend won't start

- Check Python version: `python --version` (need 3.8+)
- Verify dependencies: `pip list`
- Check port 8000 is available

### LLM not working

- For Transformers: Check internet connection (first download)
- For Ollama: Verify Ollama is running: `ollama list`
- Use mock mode for testing without LLM

### Frontend can't connect to backend

- Verify backend is running on port 8000
- Check CORS settings in `backend/main.py`
- Update `API_BASE_URL` in `frontend/app.js` if needed

### Slow performance

- Use smaller models (distilgpt2)
- Use Ollama with smaller models (phi, tinyllama)
- Reduce log file size
- Use "Quick Analysis" mode

## Performance Tips

1. **For Production**: Use Ollama with optimized models
2. **For Development**: Use mock mode or small models
3. **For Large Logs**: Process in batches or filter by layer
4. **For Speed**: Use "Quick Analysis" mode

## Contributing

Contributions welcome! Areas for improvement:

- Support for more log formats
- Additional LLM providers
- Real-time log streaming
- Advanced visualization
- Export capabilities

## License

This project is provided as-is for educational and research purposes.

## References

- [OpenAirInterface Documentation](https://gitlab.eurecom.fr/oai/openairinterface5g)
- [IOS-MCN Releases](https://github.com/ios-mcn/ios-mcn-releases)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama](https://ollama.ai/)

## Support

For issues related to:
- **This tool**: Open an issue in this repository
- **IOS-MCN**: Visit [IOS-MCN Releases Issues](https://github.com/ios-mcn/ios-mcn-releases/issues)
- **OpenAirInterface**: Refer to [OAI GitLab](https://gitlab.eurecom.fr/oai/openairinterface5g)

---

**Built for analyzing RAN logs from OpenAirInterface-based systems** 📡🤖

