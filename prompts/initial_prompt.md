# Initial Project Generation Prompt
Create a complete Python project for a university assignment called "Bring Your Own Agent (BYOA)".

The goal is to demonstrate an AI Agent that uses OpenAI Function Calling to interact with external tools and local files.

====================
ASSIGNMENT REQUIREMENTS
=======================

1. Build a command-line AI Agent in Python.

2. The agent must use OpenAI Function Calling (Tool Calling) as the context integration mechanism.

3. The agent must automatically decide which tool to use based on the user's request.

4. Implement the following THREE tools:

Tool 1:
read_pdf(pdf_path)

* Read a local PDF file
* Extract all text
* Return the text content

Tool 2:
search_web(query)

* Search information from the internet using a free public API
* Return concise search results

Tool 3:
read_csv(csv_path)

* Read a local CSV file
* Return its contents
* Support simple statistics such as averages, minimums, maximums, and summaries

====================
AGENT CAPABILITIES
==================

The agent should be able to:

* Summarize a PDF
* Search information online
* Analyze CSV files
* Use multiple tools in one task when necessary

Example requests:

"Summarize sample.pdf"

"Search the latest news about AI"

"Analyze grades.csv and calculate the average score"

"Read chapter3.pdf and search related information online"

"Read grades.csv and tell me which subject has the lowest score"

====================
PROJECT STRUCTURE
=================

Create all files directly in the current folder.

Required files:

main.py
tools.py
requirements.txt
README.md

Create a subfolder:

test_data/

====================
TEST FILES
==========

Inside test_data/, generate the following files automatically:

1. grades.csv

Include realistic student grades such as:

Course,Score
Operating Systems,92
Database Systems,88
Computer Networks,95
Artificial Intelligence,90
Machine Learning,85

2. sample_text.txt

Include several paragraphs about artificial intelligence.

3. sample.pdf

Generate a PDF file containing educational content about Artificial Intelligence, Machine Learning, and Large Language Models.

The PDF should contain enough text to demonstrate summarization.

====================
USABILITY
=========

If the user only provides a filename such as:

sample.pdf
grades.csv

the agent should automatically search for the file inside:

./test_data/

before asking for a full path.

====================
CODE REQUIREMENTS
=================

* Beginner-friendly
* Well commented
* Clear structure
* No unnecessary complexity
* Use modern OpenAI Python SDK
* Include error handling
* Include clear tool schemas

====================
README REQUIREMENTS
===================

README.md must contain:

1. Project overview

2. Architecture explanation

3. Function Calling explanation

4. Tool descriptions

5. Installation instructions

6. OPENAI_API_KEY configuration instructions

7. How to run the project

8. Example commands

9. Example screenshots section placeholders

10. Explanation of how this project satisfies:

* Tool Use / Skills
* Context Integration
* Vibe Coding

====================
FINAL VALIDATION
================

After generating all files:

1. Review the entire repository.

2. Check imports.

3. Check dependencies.

4. Check requirements.txt.

5. Check tool schemas.

6. Check execution flow.

7. Check for runtime errors.

8. Fix any issues automatically.

9. Ensure the project can run successfully without manual code edits.

10. Provide a final summary of all generated files and how to test each tool.