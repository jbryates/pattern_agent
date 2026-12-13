from openai import OpenAI
import json
from dotenv import load_dotenv

# Step 3 calls the tools our agent will need to perform certain tasks, like read a file

# Load the API key from the stored environment variables (.env file)
load_dotenv()

# Set OpenAI as the default client
# OpenAI SDK will automatically recognize the API key from the environment variable OPENAI_API_KEY
client = OpenAI()

def read_file(path): 
    with open(path, 'r', encoding="utf-8") as f: 
        return f.read()

    TOOL_SCHEMAS = [
        {
            "type": "function",
            "function": {
                "name": "read_file",
                "description": "Read a text file and return its contents",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "path": {
                            "type": "string",
                            "description": "The path to the file to read"
                        }
                    },
                    "required": ["path"]
                }
            }
        }
    ]