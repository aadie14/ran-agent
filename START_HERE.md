# 🚀 Quick Start - RAN Log Analysis AI Agent

## ✅ Installation Complete!

Your backend is installed and ready. Follow these steps:

## Step 1: Start Backend Server

In your terminal (PowerShell), make sure you're in the `backend` directory:

```powershell
cd backend
python main.py
```

**You should see:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Note:** The warnings about "mock responses" are **normal** - the system will use structured insights. This is fine for testing!

**Keep this terminal window open!** The server must keep running.

## Step 2: Start Frontend HTTP Server

**IMPORTANT:** You MUST use an HTTP server, not open the HTML file directly!

### Option A: Use the startup script (Easiest)

1. In File Explorer, navigate to the `frontend` folder
2. **Double-click** `start_server.bat`
   - This will start a local HTTP server
   - Keep this window open!

3. Open your browser and go to: **http://localhost:8080**

### Option B: Manual HTTP server

Open a **NEW** terminal/PowerShell window:

```powershell
cd frontend
python -m http.server 8080
```

Then open your browser and go to: **http://localhost:8080**

**Note:** If you open `index.html` directly (double-click), the browser will block API requests due to security restrictions. You MUST use the HTTP server!

## Step 3: Test the System

1. In the web interface, click **"Load Sample Logs"** button
2. Sample RAN logs will appear in the text area
3. Click **"Analyze Logs"** button
4. Wait a few seconds for analysis
5. View the generated insights, metrics, and recommendations!

## 📊 What You'll See

- **Summary**: Overview of the log analysis
- **Metrics**: Error counts, throughput, latency, etc.
- **AI Insights**: Structured insights (mock mode - still useful!)
- **Key Findings**: Important issues identified
- **Recommendations**: Actionable suggestions
- **Anomalies**: Unusual patterns detected
- **Charts**: Visual representation of data

## 🎯 Current Setup: Mock Mode

Your system is running in **mock mode**, which means:
- ✅ All features work perfectly
- ✅ Structured insights are generated
- ✅ Log parsing and metrics extraction work
- ⚠️ Insights are structured/templated (not AI-generated)

**This is perfect for testing and development!**

## 🔧 Want Real AI Insights Later?

To enable AI-powered insights, install Ollama:

1. Download from https://ollama.ai/download
2. Install Ollama
3. Run: `ollama pull phi` (or `ollama pull llama2`)
4. Edit `backend/agent/llm_service.py`:
   - Change line ~28 to: `llm_service = LLMService(model_type="ollama")`
5. Restart the backend server

## 🐛 Troubleshooting

### Backend won't start?
- Make sure you're in the `backend` directory
- Check Python version: `python --version` (need 3.8+)
- Make sure virtual environment is activated (if using one)

### Frontend can't connect?
- Verify backend is running (check terminal)
- Look for "Uvicorn running on http://0.0.0.0:8000"
- Open browser console (F12) to see errors
- Make sure both are on the same machine

### Port 8000 already in use?
- Close other applications using port 8000
- Or edit `backend/main.py`: change `port=8000` to `port=8001`
- Then update `frontend/app.js`: change `API_BASE_URL` to `http://localhost:8001`

## 📝 Next Steps

1. ✅ Start backend (already done if you see it running)
2. ✅ Open frontend (`frontend/index.html`)
3. ✅ Test with sample logs
4. 📤 Upload your own RAN log files
5. 🔍 Experiment with different analysis types

## 🎉 You're Ready!

The system is working! Open the frontend and start analyzing logs.

---

**Status:** ✅ Backend installed | ✅ Ready to use | ⚠️ Running in mock mode (still fully functional!)

