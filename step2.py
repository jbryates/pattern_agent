from openai import OpenAI
import os
from dotenv import load_dotenv

# Step 2 creates the memory or "context window" of the agent. This is where the agent will store its previous interactions and use them to inform its future responses.

# Load the API key from the stored environment variables (.env file)
load_dotenv()

# Set OpenAI as the default client
# OpenAI SDK will automatically recognize the API key from the environment variable OPENAI_API_KEY
client = OpenAI()

messages = [] 

while True:
    user_input = input("User: ")
    if user_input.strip().lower() in ("exit", "quit"):
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-5-mini", 
        messages=messages,
    )
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print(f"Bot: {reply}")
    