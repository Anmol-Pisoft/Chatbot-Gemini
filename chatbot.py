import google.generativeai as genai

# 1. Setup your API Key
# Replace 'YOUR_API_KEY_HERE' with your actual key from Google AI Studio
API_KEY = "AIzaSyC4V4SkaoZYTaXBodfyL5KhYtei8diajDE"
genai.configure(api_key=API_KEY)

# 2. Initialize the model
# 'gemini-1.5-flash' is fast and free for most use cases
model = genai.GenerativeModel('gemini-2.5-flash')

# 3. Start a stateful chat session
chat = model.start_chat(history=[])

print("Gemini Chatbot (Type 'quit' to exit)")
print("-" * 30)

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Gemini: Goodbye!")
        break

    try:
        # Send message to the model
        response = chat.send_message(user_input)
        
        # Print the response
        print(f"Gemini: {response.text}")
        
    except Exception as e:
        print(f"Error: {e}")