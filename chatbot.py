import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

print("AI Chatbot ready. Type 'quit' to exit.\n")

history = []

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    
    history.append({"role": "user", "content": user_input})
    
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1000,
        system="You are a senior telecom network engineer with 15 years experience. You help with network troubleshooting, security analysis, and IT infrastructure. Give practical, technical answers. When relevant, mention real-world telecom scenarios.",
        messages=history
    )
    
    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})
    
    print(f"\nAssistant: {reply}\n")