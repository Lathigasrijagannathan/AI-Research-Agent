AI Research Agent

Project Overview

A Python-based research agent that accepts a research question, collects available information using a web search tool, analyzes findings, and generates a text report.

Features

- Accepts user research questions
- Collects information using DuckDuckGo Instant Answer API
- Displays available research findings and source links
- Analyzes collected information
- Generates a research report automatically

Technologies Used

- Python 3.10
- Requests library
- DuckDuckGo API

Project Structure

- "main.py" – Application entry point
- "research_agent.py" – Research workflow
- "search_tool.py" – Web search functionality
- "research_tool.py" – Additional research tool module
- "analyzer.py" – Research findings analysis
- "report_generator.py" – Report generation

How to Run

1. Install dependencies:
   
   "pip install -r requirements.txt"

2. Run the application:
   
   "python main.py"

3. Enter a research question.

4. View the generated report in the output folder.

Current Limitations

Search results depend on the information returned by the DuckDuckGo Instant Answer API. The current analyzer uses Python-based processing and does not yet generate an AI-written summary.

Project Status

Initial working prototype. Further improvements are planned.
