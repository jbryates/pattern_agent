from openai import OpenAI
import json
from dotenv import load_dotenv

# Step 3 calls the tools our agent will need to perform certain tasks, like read a file

# Load the API key from the stored environment variables (.env file)
load_dotenv()

# Set OpenAI as the default client
# OpenAI SDK will automatically recognize the API key from the environment variable OPENAI_API_KEY
client = OpenAI()
