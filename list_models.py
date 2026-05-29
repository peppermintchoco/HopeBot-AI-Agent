"""
List all available Gemini models for your API key
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
print(f"Checking models for API key: {api_key[:20]}...\n")

try:
    genai.configure(api_key=api_key)
    
    print("="*60)
    print("AVAILABLE MODELS FOR YOUR API KEY")
    print("="*60)
    
    available_models = []
    
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            available_models.append(model.name)
            print(f"\n✅ {model.name}")
            print(f"   Display name: {model.display_name}")
            print(f"   Description: {model.description[:80]}...")
    
    print("\n" + "="*60)
    print(f"Total models available: {len(available_models)}")
    print("="*60)
    
    if available_models:
        print(f"\n📋 Use one of these in your code:")
        for model in available_models:
            # Extract just the model name without 'models/' prefix
            model_name = model.replace('models/', '')
            print(f"   model=\"{model_name}\"")
    else:
        print("\n❌ No models available!")
        print("This might be an API access issue.")
    
except Exception as e:
    print(f"❌ Error: {e}")