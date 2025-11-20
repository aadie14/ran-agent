import google.generativeai as genai
import os

# --- PASTE YOUR KEY BELOW ---
API_KEY = "YOUR_GOOGLE_API_KEY_HERE" 

try:
    genai.configure(api_key=API_KEY)
    
    print("🔍 Checking available models for your API Key...")
    print("-" * 40)
    
    found_any = False
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ AVAILABLE: {m.name}")
            found_any = True
            
    if not found_any:
        print("❌ No text generation models found. Check if the API is enabled in Google Cloud Console.")
    print("-" * 40)

except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTip: Make sure you ran 'pip install -U google-generativeai'")