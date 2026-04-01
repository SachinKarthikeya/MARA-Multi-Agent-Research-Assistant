# 📄 MARA - Multi-Agent Research Assistant

An intelligent AI agent-based system which searches the web, analyzes extracted information and generates a research report in a clear and structured format, based on any given topic by the user. This helps users gather information and work on their research topics quicker. 

## 🚀 Features

- **SerpAPI**: To search the web for raw information
- **Llama3.2:1b / Llama 3.1:8b**: To analyze data and create a structured report 
- **Streamlit**: For an interactive dashboard
- Provides citations for the report generated
- Users can download the generated report in the form of either PDf or DOCX (Word Documnet)

## 📄 Workflow

- User enter a research topic of his choice
- The **Research Agent** searches for the raw information like titles, snippets and links in the web using SerpAPI
- The raw information is passed onto the **Analyzer Agent**, which extracts insights, trends, contradictions for the report
- The extracted and analyzed information is then passed onto the **Writer Agent**, which generates a clear and structured report with required title, findings, conclusion, etc.
- Along with the report, the sources from where the information is extracted is also provided with links.
- Users can download the generated report in PDF format for final draft or DOCX (Word Document) format for any additional manual changes.

## 📁 Versions
For this project, there are two versions which work separately:

Version 1:
- Changed the LLM from locally running Ollama model to API-based OpenAI model
- Containerized the project using Docker and hosted using Render

Version 2:
- Original local Ollama model integrated
- Docker containerization and Render hosting not performed.

## 🧰 Tech Stack

- **Frontend**: Streamlit
- **Backend**: SerpAPI, Reportlab, docx
- **LLM**: Llama3.2:1b / Llama3.1:8b(production)
- **Deployment**: Docker and Render

## 📢 Future Enhancements

- Add Graphical representations into the dashboard and downloaded formats
- Extract and include any image data if present into the dashboard and downloaded formats
