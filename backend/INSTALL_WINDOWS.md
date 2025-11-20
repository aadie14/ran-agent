# Windows Installation Guide

## Option 1: Minimal Setup (Recommended for Quick Start) ✅

This option installs only the essential packages and uses mock insights (perfect for testing):

```powershell
pip install -r requirements-minimal.txt
```

**Pros:**
- Fast installation
- No build tools needed
- System works immediately
- Good for testing UI and functionality

**Cons:**
- Uses structured mock insights instead of AI-generated insights

## Option 2: Use Ollama (Recommended for Best Experience) 🚀

Ollama is easier to install and provides better AI insights:

### Step 1: Install Ollama
1. Download from https://ollama.ai/download
2. Install Ollama (it handles all dependencies)

### Step 2: Pull a Model
```powershell
ollama pull phi
# or for better quality:
ollama pull llama2
```

### Step 3: Install Backend (without transformers)
```powershell
pip install -r requirements-minimal.txt
pip install requests  # Uncomment this line in requirements-minimal.txt
```

### Step 4: Configure Backend
Edit `backend/agent/llm_service.py`:
```python
# Change this line in main.py (around line 28):
llm_service = LLMService(model_type="ollama")
```

**Pros:**
- Better AI insights
- No build tools needed
- Fast and efficient
- Works offline after initial setup

## Option 3: Full Installation with Transformers ⚠️

**Warning**: This requires C++ build tools on Windows.

### Step 1: Install Build Tools
1. Install Visual Studio Build Tools: https://visualstudio.microsoft.com/downloads/
2. Select "Desktop development with C++" workload
3. Or install the standalone Build Tools

### Step 2: Install Requirements
```powershell
pip install -r requirements.txt

# If sentencepiece fails, try:
pip install sentencepiece --no-build-isolation

# Or install pre-built wheels:
pip install torch transformers accelerate
pip install sentencepiece --no-build-isolation
```

**Pros:**
- Works offline after download
- Full control over models

**Cons:**
- Slow installation
- Requires build tools
- Large download (~2GB)

## Troubleshooting

### "Failed to build sentencepiece"
**Solution**: Use Option 1 (minimal) or Option 2 (Ollama)

### "No module named 'torch'"
**Solution**: You're using minimal setup. This is fine - the system will use mock mode.

### "Connection refused" with Ollama
**Solution**: Make sure Ollama is running:
```powershell
ollama list  # Should show installed models
```

## Recommended Approach

For Windows, I **strongly recommend Option 2 (Ollama)**:
1. ✅ Easy installation
2. ✅ Better AI insights
3. ✅ No build tool issues
4. ✅ Fast and efficient

Start with Option 1 if you just want to test quickly!

