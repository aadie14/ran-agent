import google.generativeai as genai
import os

# I have inserted the key you provided earlier:
API_KEY = "AIzaSyC97MPIEW5CxNnMzC9udbTQ0fyXC-PeV-k" 

try:
    genai.configure(api_key=API_KEY)
    
    print(f"🔍 Checking key ending in ...{API_KEY[-5:]}")
    print("-" * 40)
    
    found_any = False
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ AVAILABLE: {m.name}")
            found_any = True
            
    if not found_any:
        print("❌ No text generation models found. API Key works, but no models are enabled.")
    else:
        print("-" * 40)
        print("🎉 SUCCESS! Your API Key is valid.")
        print("Please update 'backend/agent/llm_service.py' with the model name above.")

except Exception as e:
    print(f"❌ Error: {e}")