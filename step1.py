from openai import OpenAI
import os
from dotenv import load_dotenv

# Step 1 creates the large language model (LLM) agent. This is the core of the agent that will process user input and generate responses.

# Load the API key from the stored environment variables (.env file)
load_dotenv()

# Set OpenAI as the default client
# OpenAI SDK will automatically recognize the API key from the environment variable OPENAI_API_KEY
client = OpenAI()

# Define the chat agent's role
response = client.chat.completions.create(
    model="gpt-5-mini", 
    messages=[
        {"role": "user", "content": "Explain what an AI agent is in five words."}
        ],
    )

# Display the assistant's response
print(response.choices[0].message.content)
