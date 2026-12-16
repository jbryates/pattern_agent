import os
import json
import subprocess 
from openai import OpenAI
from dotenv import load_dotenv

# To make this an agent, we will need these 4 tools: list_files, read_file, write_file, and run_command

# Load the API key from the stored environment variables (.env file)
load_dotenv()

# Set OpenAI as the default client
# OpenAI SDK will automatically recognize the API key from the environment variable OPENAI_API_KEY
client = OpenAI()
model = "gpt-6-luna"

SYSTEM_PROMPT = """You are an AI agent that can perform tasks on the local machine. You can list files, read files, write files, and run commands. Use your tools to complete the user's tasks, then briefly summarize what you did. The working directory is the folder the user launched you from. """ 

def list_files(path="."):
    entries = []
    for entry in os.scandir(path):
        entries.append(entry.name +("/" if entry.is_dir() else ""))
    return "\n".join(sorted(entries)) or "(empty directory)"

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Wrote {len(content)} bytes to {path}"

def run_command(command):
    answer = input(f"Run command: {command}? (y/n): ")
    if answer.lower() != "y":
        return "The user declined to run this command."
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=120)
    output = (result.stdout + result.stderr).strip()
    return output or f"(no output, exit code: {result.returncode})"

# Make a list of the tools so they are easier to call later 
TOOLS = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
    "run_command": run_command
}

TOOL_SCHEMAS = [
    {"type": "function",
     "function": {
        "name": "list_files",
        "description": "List all files and directories in a given path",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The path to list files in"
                }
            },
            "required": ["path"]
            }
        }
    },
    {"type": "function",
     "function": {
        "name": "read_file",
        "description": "Read the contents of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The path of the file to read"
                }
            },
            "required": ["path"]
            }
        }
    },
    {"type": "function",
     "function": {
        "name": "write_file",
        "description": "Write content to a file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "the path of the file to write to"
                },
                "content": {
                    "type": "string",
                    "description": "The content to write to the file"
                }
            },
            "required": ["path", "content"]
            }
        }
    },
    {"type": "function",
     "function": {
        "name": "run_command",
        "description": "Run a command on the local machine",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The command to run"
                }
            },
            "required": ["command"]
        }
    }
}
]