"""
Bring Your Own Agent (BYOA)

A beginner-friendly command-line AI agent that uses OpenAI-compatible
tool/function calling to decide when to read PDFs, search the web, or
analyze CSV files.
"""

import json
import os
from typing import Any, Dict, List

from openai import OpenAI, OpenAIError

from tools import read_csv, read_pdf, search_web


MODEL_NAME = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"


TOOL_SCHEMAS: List[Dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "read_pdf",
            "description": "Read a local PDF file, extract all text, and return the text content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "pdf_path": {
                        "type": "string",
                        "description": "Path or filename of the PDF. If only a filename is given, test_data/ is checked automatically.",
                    }
                },
                "required": ["pdf_path"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the internet using a free public API and return concise results.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to look up online.",
                    }
                },
                "required": ["query"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_csv",
            "description": "Read a local CSV file and return contents plus simple statistics for numeric columns.",
            "parameters": {
                "type": "object",
                "properties": {
                    "csv_path": {
                        "type": "string",
                        "description": "Path or filename of the CSV. If only a filename is given, test_data/ is checked automatically.",
                    }
                },
                "required": ["csv_path"],
                "additionalProperties": False,
            },
        },
    },
]


AVAILABLE_FUNCTIONS = {
    "read_pdf": read_pdf,
    "search_web": search_web,
    "read_csv": read_csv,
}


SYSTEM_PROMPT = """
You are BYOA, a helpful university assignment AI agent.

Use tools whenever the user asks about local PDFs, local CSV files, web search,
current information, or tasks that combine local files with online context.

When you receive tool results, explain the answer clearly and cite which tool
was used. If a file contains enough information, summarize it in your own words
instead of copying large blocks of text.
"""


def call_tool(function_name: str, arguments: Dict[str, Any]) -> str:
    """Run one local Python tool safely and return a string for the model."""
    tool_function = AVAILABLE_FUNCTIONS.get(function_name)
    if tool_function is None:
        return f"Error: Unknown tool '{function_name}'."

    try:
        return tool_function(**arguments)
    except TypeError as error:
        return f"Error: Invalid arguments for {function_name}: {error}"
    except Exception as error:  # Keeps the CLI friendly for assignment demos.
        return f"Error while running {function_name}: {error}"


def ask_agent(client: OpenAI, user_message: str) -> str:
    """Send a user request to DeepSeek and process any requested tool calls."""
    messages: List[Dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    # Multiple rounds allow the model to use more than one tool in a task.
    for _ in range(5):
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                tools=TOOL_SCHEMAS,
                tool_choice="auto",
            )
        except OpenAIError as error:
            return f"DeepSeek API error: {error}"

        assistant_message = response.choices[0].message
        messages.append(assistant_message.model_dump(exclude_none=True))

        if not assistant_message.tool_calls:
            return assistant_message.content or "No response was returned."

        for tool_call in assistant_message.tool_calls:
            function_name = tool_call.function.name

            try:
                arguments = json.loads(tool_call.function.arguments or "{}")
            except json.JSONDecodeError:
                arguments = {}

            print(f"\n[Tool call] {function_name}({arguments})")
            tool_result = call_tool(function_name, arguments)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_result,
                }
            )

    return "The agent used several tool steps but did not finish. Try a simpler request."


def main() -> None:
    """Start the interactive command-line agent."""
    deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_api_key:
        print("Missing DEEPSEEK_API_KEY.")
        print("Set it first, then run this program again.")
        print("PowerShell example: $env:DEEPSEEK_API_KEY='your_api_key_here'")
        return

    client = OpenAI(api_key=deepseek_api_key, base_url=DEEPSEEK_BASE_URL)

    print("BYOA Agent - Bring Your Own Agent")
    print("Type a request, or type 'exit' to quit.")
    print("Examples:")
    print("- Summarize sample.pdf")
    print("- Analyze grades.csv and calculate the average score")
    print("- Read chapter3.pdf and search related information online\n")

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not user_message:
            continue

        answer = ask_agent(client, user_message)
        print(f"\nBYOA: {answer}\n")


if __name__ == "__main__":
    main()
