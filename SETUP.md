# Quick Setup Guide

## Windows Setup

### 1. Install Python
- Download Python 3.8+ from [python.org](https://www.python.org/downloads/)
- During installation, check "Add Python to PATH"

### 2. Setup Backend

Open PowerShell or Command Prompt:

```powershell
# Navigate to project directory
cd C:\Users\adity\Downloads\repo

# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
python main.py
```

The backend will start on `http://localhost:8000`

### 3. Open Frontend

Simply double-click `frontend/index.html` or open it in your browser.

**Or** use Python HTTP server:
```powershell
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## Linux/Mac Setup

### 1. Install Python
```bash
# Most systems already have Python 3
python3 --version  # Should be 3.8+
```

### 2. Setup Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
python main.py
```

### 3. Open Frontend

```bash
# Option 1: Direct file
cd frontend
xdg-open index.html  # Linux
# or
open index.html  # Mac

# Option 2: HTTP server
cd frontend
python3 -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## Optional: Using Ollama (Better Performance)

### 1. Install Ollama
- Download from [ollama.ai](https://ollama.ai)
- Install and start Ollama service

### 2. Pull a Model
```bash
# Small and fast (recommended)
ollama pull phi

# Or for better quality
ollama pull llama2
```

### 3. Update Configuration

Edit `backend/agent/llm_service.py` and change:
```python
llm_service = LLMService(model_type="ollama")  # Instead of "transformers"
```

## First Run

1. Start the backend server (see above)
2. Open `frontend/index.html` in your browser
3. Click "Load Sample Logs" to test
4. Click "Analyze Logs" to see results

## Troubleshooting

### Import Errors
If you see import errors, make sure:
- Virtual environment is activated
- Dependencies are installed: `pip install -r requirements.txt`
- Python version is 3.8+

### Port Already in Use
If port 8000 is busy:
- Edit `backend/main.py`
- Change `port=8000` to another port (e.g., `port=8001`)
- Update `API_BASE_URL` in `frontend/app.js`

### Slow Performance
- Use Ollama instead of Transformers
- Use smaller models (phi, tinyllama)
- Select "Quick Analysis" mode
- Process smaller log files

## Next Steps

- Upload your own RAN log files
- Experiment with different analysis types
- Review the generated insights
- Export results (feature coming soon)

