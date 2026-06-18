# Bring Your Own Agent (BYOA)

BYOA is a beginner-friendly command-line AI agent for a university assignment. It demonstrates how an AI agent can use OpenAI-compatible Function Calling through the DeepSeek API to connect a language model with external tools and local files.

The agent can read PDFs, search the web, analyze CSV files, and combine multiple tools in one request.

## Project Overview

This project contains a Python CLI agent that accepts natural-language requests such as:

- `Summarize sample.pdf`
- `Search information about large language models`
- `Analyze grades.csv and calculate the average score`
- `Read sample.pdf and search related information online`

The DeepSeek model decides which tool to call. Python executes the selected tool, returns the result to the model, and the model writes the final answer.

## Architecture

The project is organized into a small number of files:

- `main.py` starts the command-line app, defines OpenAI-compatible tool schemas, sends messages to DeepSeek, and handles tool calls.
- `tools.py` contains the local Python functions that read PDFs, search the web, and read CSV files.
- `requirements.txt` lists the dependencies.
- `test_data/` contains sample files used for demonstrations.

Basic flow:

1. The user enters a request.
2. `main.py` sends the request and tool schemas to DeepSeek using its OpenAI-compatible API.
3. The model chooses a tool automatically when needed.
4. Python runs the selected function from `tools.py`.
5. The tool result is sent back to DeepSeek.
6. The model creates a final answer for the user.

## Function Calling Explanation

OpenAI Function Calling, also called tool calling, lets the model request a structured function call instead of only writing text. DeepSeek supports this same OpenAI-compatible tool-calling format, so the agent architecture stays the same while the API provider changes.

For example, if the user asks:

```text
Analyze grades.csv and calculate the average score
```

The model can choose the `read_csv` tool and send JSON arguments:

```json
{
  "csv_path": "grades.csv"
}
```

The Python program then runs:

```python
read_csv(csv_path="grades.csv")
```

The result is sent back to the model, and the model uses that context to answer the user.

## Tools

### `read_pdf(pdf_path)`

Reads a local PDF file, extracts all text, and returns the text content. If the user only provides a filename, the program checks `./test_data/`.

### `search_web(query)`

Searches the internet using the free DuckDuckGo Instant Answer API. It returns concise results and does not require a separate search API key.

### `read_csv(csv_path)`

Reads a local CSV file and returns its contents. It also calculates simple statistics for numeric columns, including average, minimum, maximum, and count.

If the user only provides a filename, the program checks `./test_data/`.

## Installation

Install Python 3.10 or newer, then install dependencies:

```bash
pip install -r requirements.txt
```

## Configure `DEEPSEEK_API_KEY`

Create a DeepSeek API key from your DeepSeek account, then set it as an environment variable.

PowerShell:

```powershell
$env:DEEPSEEK_API_KEY="your_api_key_here"
```

Windows CMD:

```cmd
set DEEPSEEK_API_KEY=your_api_key_here
```

macOS or Linux:

```bash
export DEEPSEEK_API_KEY="your_api_key_here"
```

Optional: choose a model with `DEEPSEEK_MODEL`. The default model is `deepseek-v4-flash`, a current DeepSeek model that supports tool calling.

PowerShell:

```powershell
$env:DEEPSEEK_MODEL="deepseek-v4-flash"
```

Windows CMD:

```cmd
set DEEPSEEK_MODEL=deepseek-v4-flash
```

## How To Run

Start the command-line agent:

```bash
python main.py
```

Then type a request:

```text
Summarize sample.pdf
```

Type `exit` to quit.

## Example Commands

```text
Summarize sample.pdf
```

```text
Search the latest news about AI
```

```text
Analyze grades.csv and calculate the average score
```

```text
Read sample.pdf and search related information online
```

```text
Read grades.csv and tell me which subject has the lowest score
```

## Example Screenshots

Add your own screenshots here after running the project:

- Screenshot 1: Starting the BYOA command-line agent
- Screenshot 2: PDF summarization result
- Screenshot 3: CSV analysis result
- Screenshot 4: Web search result
- Screenshot 5: Multi-tool request result

## How This Project Satisfies The Assignment

### Tool Use / Skills

The agent includes three tools:

- `read_pdf` for PDF reading and text extraction
- `search_web` for internet search
- `read_csv` for CSV reading and statistics

These tools give the agent practical skills beyond normal text generation.

### Context Integration

The project uses OpenAI-compatible Function Calling through DeepSeek as the context integration mechanism. The model does not directly access local files or the internet. Instead, it asks Python to call a tool, receives the result, and uses that result as context for the final answer.

### Vibe Coding

This project was created in a clear, iterative coding style: define the goal, build the core agent, add tools, generate sample data, validate the code, and document how everything works. The code is intentionally simple, readable, and easy for a beginner to explain during a university demo.

## Test Data

The `test_data/` folder contains:

- `grades.csv`: realistic course scores
- `sample_text.txt`: paragraphs about artificial intelligence
- `sample.pdf`: educational PDF content about AI, Machine Learning, and Large Language Models

These files allow the tools to be tested immediately after installation.

## AI Development Records

This project was developed using AI-assisted coding techniques.

Development prompts and related documentation are stored in the `prompts` directory.

Files:

- prompts/initial_prompt.md
- prompts/migration_prompt.md
- prompts/AI_USAGE_REPORT.md

These files document the development process and the prompts used during project generation and migration.