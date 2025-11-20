# Quick Start Guide - RAN Log Analysis AI Agent

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

**Note**: If you don't want to install the large transformers/torch packages, you can:
- Edit `requirements.txt` and comment out `transformers` and `torch`
- The system will use mock insights (good for testing)

### Step 2: Start Backend

```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 3: Open Frontend

Simply open `frontend/index.html` in your web browser.

**Or** use a local server:
```bash
cd frontend
python -m http.server 8080
# Then open http://localhost:8080
```


### Step 4: Test It!

1. Click **"Load Sample Logs"** button
2. Click **"Analyze Logs"** button
3. View the generated insights!

## 📋 What You'll See

- **Summary**: Overview of log analysis
- **Metrics**: Error counts, throughput, latency, etc.
- **AI Insights**: Generated analysis from LLM
- **Key Findings**: Important issues identified
- **Recommendations**: Actionable suggestions
- **Anomalies**: Unusual patterns detected
- **Charts**: Visual representation of metrics

## 🔧 Configuration

### Use Ollama (Recommended for Better Insights)

1. Install Ollama from https://ollama.ai
2. Pull a model: `ollama pull llama2`
3. Edit `backend/agent/llm_service.py`:
   ```python
   llm_service = LLMService(model_type="ollama")
   ```

### Change Port

If port 8000 is busy, edit `backend/main.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Change port
```

Then update `frontend/app.js`:
```javascript
const API_BASE_URL = 'http://localhost:8001';
```

## 📁 Project Structure

```
.
├── backend/              # FastAPI backend
│   ├── main.py          # Main API server
│   ├── agent/           # AI agent modules
│   └── requirements.txt
├── frontend/            # Web interface
│   ├── index.html
│   ├── styles.css
│   └── app.js
└── README.md
```

## 🐛 Troubleshooting

**Backend won't start?**
- Check Python version: `python --version` (need 3.8+)
- Install dependencies: `pip install -r requirements.txt`
- Check if port 8000 is available

**Frontend can't connect?**
- Make sure backend is running
- Check browser console for errors
- Verify `API_BASE_URL` in `frontend/app.js`

**Slow performance?**
- Use Ollama instead of Transformers
- Use "Quick Analysis" mode
- Process smaller log files

## 📖 Next Steps

- Read [README.md](README.md) for detailed documentation
- Read [SETUP.md](SETUP.md) for advanced setup
- Upload your own RAN log files
- Experiment with different analysis types

## 🎯 Features

✅ Multi-layer RAN log analysis (PHY, MAC, RLC, PDCP)  
✅ AI-powered insight generation  
✅ Automatic error and anomaly detection  
✅ Performance metrics extraction  
✅ Interactive web interface  
✅ Free and open-source  

Enjoy analyzing your RAN logs! 📡🤖

