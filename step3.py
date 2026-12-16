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
    try: 
        with open(path, 'r', encoding="utf-8") as f: 
            return f.read()
    except FileNotFoundError:
        return "File not found"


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

# The agent will use the tools defined above to perform tasks. In this case, we are asking the agent to read the contents of a file called "notes.txt" and summarize it in one line.
messages = [
    {"role": "user", 
     "content": "What is inside note.txt? Summarize it in one line."
     }
]

# The agent will continue to call the tools until it has finished its task. Each time the agent calls a tool, we will execute the tool and send the result back to the agent so it can continue its reasoning process.
while True: 
    response = client.chat.completions.create(
    model="gpt-6-luna",
    messages=messages,
    tools=TOOL_SCHEMAS,
    reasoning_effort="none",
)
    
    message = response.choices[0].message
    
    messages.append({
    "role": "assistant",
    "content": message.content,
    "tool_calls": message.tool_calls
})

    # No tool call means the agent has finished its task and we can print the final response and exit the loop
    if not message.tool_calls: 
        print(message.content)
        break

    # If there is a tool call, we need to execute the tool and send the result back to the agent so it can continue its reasoning process
    for tool_call in message.tool_calls:
        args = json.loads(tool_call.function.arguments)
        print(f"Model wants to run: read_file({args})")

        result = read_file(**args)

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
})
