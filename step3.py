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

# Define the schema for the tools that the agent can use. In this case, we have a single tool called "read_file" that takes a path as input and returns the contents of the file at that path.

# This needs to be defined because we are not using a prebuilt framework like LangChain, which would handle this for us. Instead, we are defining the tools and their schemas manually so that the agent knows how to use them.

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
                            "description": "Path of the file to read"
                        }
                    },
                    "required": ["path"]
                }
            }
        }
    ]

    messages = [
        {role: "user", content: "Read the file at path 'example.txt' and return its contents."}
    ]

    while True: 
        response = client.chat.completions.create(
            model="gpt-5-mini", 
            messages=messages,
            tools=TOOL_SCHEMAS, 
        )
        messae = response.choices[0].message
        messages.append(message)

        # No tool call means the agent has finished its task and we can print the final response and exit the loop
        if not message.tool_calls: 
            print(message.content)
            break

        for tool_call in message.tool_calls:
            args = json.loads(tool_call.function.arguments)
            print(f"Model wants to run: read_file({args})")

            result = read_file(**args)
            print(f"Result: {result}")

            ## WORK IN PROGRESS -------------------------------- 