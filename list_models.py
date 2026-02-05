import google.generativeai as genai

genai.configure(api_key="your_gemini_api_key_here")

models = genai.list_models()

print("Available Gemini Models:\n")
for m in models:
    print(f"- {m.name}")
