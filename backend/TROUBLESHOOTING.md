# Troubleshooting Guide

## HTTP 500 Error Fixed! ✅

**Issue:** The `analyze` method was incorrectly marked as `async` but didn't use `await`.

**Fix Applied:** Removed `async` from the method and all `await` calls.

**Action Required:** Restart the backend server to apply the fix.

## Common Issues and Solutions

### Error 500: Internal Server Error

**Solution:**
1. Stop the backend server (Ctrl+C in the terminal)
2. Restart it: `python main.py`
3. Try the analysis again

### Error: Cannot connect to backend

**Check:**
1. Is backend running? Look for "Uvicorn running on http://0.0.0.0:8000"
2. Is frontend using HTTP? Must use `http://localhost:8080`, not `file://`
3. Check firewall isn't blocking ports 8000 and 8080

### Mock Mode Warnings

**These are normal!** The system works fine with mock insights. To enable AI:
1. Install Ollama
2. Edit `backend/agent/llm_service.py`: Change to `model_type="ollama"`

### Port Already in Use

**If port 8000 is busy:**
```python
# Edit backend/main.py, change:
uvicorn.run(app, host="0.0.0.0", port=8001)  # Use different port
```

**Then update frontend/app.js:**
```javascript
const API_BASE_URL = 'http://localhost:8001';  // Match the port
```

### Python Import Errors

**If you see import errors:**
1. Make sure virtual environment is activated
2. Reinstall: `pip install -r requirements-minimal.txt`
3. Check Python version: `python --version` (need 3.8+)

## Getting Help

1. Check backend terminal for error messages
2. Open browser console (F12) for frontend errors
3. Verify both servers are running:
   - Backend: http://localhost:8000/
   - Frontend: http://localhost:8080/

## Restart Instructions

After any code changes, always restart the backend:

1. Stop backend (Ctrl+C)
2. Start again: `python main.py`
3. Refresh frontend browser page

