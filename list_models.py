import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("Available Models:\n")

for model in genai.list_models():
    print(model.name, "→", model.supported_generation_methods)