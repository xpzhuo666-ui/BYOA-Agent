# DeepSeek Migration Prompt
Migrate this project from OpenAI API to DeepSeek API.

Requirements:

1. Keep the entire agent architecture unchanged.

2. Keep OpenAI Function Calling / Tool Calling logic unchanged.

3. Replace OpenAI API usage with DeepSeek's OpenAI-compatible API.

4. Configure the client as:

   base_url="https://api.deepseek.com"

5. Read API key from:

   DEEPSEEK_API_KEY

6. Change the default model to a current DeepSeek model that supports tool calling.

7. Update all environment variable checks from:
   OPENAI_API_KEY
   to:
   DEEPSEEK_API_KEY

8. Update README.md:

   * Remove OpenAI setup instructions.
   * Add DeepSeek setup instructions.
   * Add examples for setting DEEPSEEK_API_KEY in CMD and PowerShell.

9. Verify that tool calling still works for:

   * read_pdf
   * read_csv
   * search_web

10. Review the entire repository and fix any compatibility issues.

11. Show me every modified file and explain what was changed.

12. After modifications, provide the exact command needed to run the project.