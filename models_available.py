import google.generativeai as genai

genai.configure(api_key="AIzaSyC4V4SkaoZYTaXBodfyL5KhYtei8diajDE")

print("Available models for your API key:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"- {m.name}")