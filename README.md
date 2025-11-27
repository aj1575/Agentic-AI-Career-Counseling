# Career Counseling AI Agent

### *An intelligent, tool-powered career assistant built with Streamlit, LangChain, and Ollama.*

------------------------------------------------------------------------

## Overview

The **Career Counseling AI Agent** is an interactive web application
that helps users with career planning through a conversational
interface. It uses:

-   **LangChain** for tool-based reasoning

-   **Ollama (LLaMA 3.x)** for local LLM inference

-   **Streamlit** for a clean chat-driven UI

-   **Custom tools** for:

    -   Skills gap analysis
    -   Resume scoring
    -   Salary estimation
    -   Interview question generation

This project simulates a realistic AI career coach that can evaluate
your skills, score resumes, estimate market salaries, and generate
interview prep material.

------------------------------------------------------------------------

##  Features

### AI-Powered Tools

-   **Skills Gap Analyzer** Compares user skills with role requirements
    and suggests a learning roadmap.

-   **Resume Scorer** Evaluates resume content and returns feedback + a
    score out of 10.

-   **Salary Estimator** Predicts realistic salary ranges based on job
    title, location, and experience.

-   **Interview Question Generator** Produces technical & behavioral
    interview questions across roles and difficulty levels.

------------------------------------------------------------------------

###  Smart Chat Interface

-   Real-time chat UI built with Streamlit
-   Local inference using Ollama --- *no OpenAI keys required*
-   Supports memory for multi-turn conversations
-   Automatically selects the correct tool based on user queries

------------------------------------------------------------------------

###  Custom Prompting + Tool Routing

-   Uses `create_openai_tools_agent` for stable structured-tool calling
-   Avoids JSON/dict input issues by using Pydantic schemas
-   Works with **langchain==0.1.10** and **langchain-ollama==0.0.1**

------------------------------------------------------------------------

## Architecture

    Streamlit UI
          │
          ▼
    User Input → LangChain Agent → Ollama LLM
                          │
                          ├── Skills_Gap_Analyzer
                          ├── Resume_Scorer
                          ├── Salary_Estimator
                          └── Interview_Question_Generator
          ▼
     Response Rendered in Chat

------------------------------------------------------------------------

## Tech Stack

  Component          Technology
  ------------------ ---------------------------
  UI                 Streamlit
  LLM Runtime        Ollama (LLaMA 3.2)
  Agent Framework    LangChain
  Tool Definitions   Pydantic + StructuredTool
  Memory             ConversationBufferMemory
  Language           Python 3.9+

------------------------------------------------------------------------

## Project Structure

    career-counseling-agent/
    │
    ├── app.py                      # Main Streamlit application
    ├── tools.py                    # All tool definitions (StructuredTool)
    ├── README.md                   # Project documentation
    └── /assets                     # Screenshots (optional)

------------------------------------------------------------------------

##  Installation & Setup

### 1️ Clone Repository

``` bash
git clone https://github.com/<your-username>/career-counseling-agent.git
cd career-counseling-agent
```

### 2️ Create Virtual Environment

``` bash
python3 -m venv .venv
source .venv/bin/activate       # macOS/Linux
# or
.venv\Scriptsctivate          # Windows
```

### 3️Install Dependencies

``` bash
pip install streamlit==1.31.0
pip install langchain==0.1.10
pip install langchain-ollama==0.0.1
pip install ollama==0.1.7
pip install langchain-community
pip install pydantic==1.10.14
```

### 4️ Install Ollama & Pull Model

Install from: https://ollama.com/download

``` bash
ollama pull llama3.2
ollama serve
```

------------------------------------------------------------------------

## Running the App

``` bash
streamlit run app.py
```

The app will open at:\
👉 http://localhost:8501

------------------------------------------------------------------------

##  Screenshots (Add These Later)

    /assets
      ├── chat-interface.png
      ├── skills-gap.png
      ├── salary-estimation.png
      └── interview-questions.png

------------------------------------------------------------------------

##  Example Prompts

### Skills Gap Analyzer

    I want to become a Data Scientist. My skills are Python, SQL, Statistics.
    What am I missing?

### Resume Scoring

    Score my resume: I have experience, education, skills, and projects sections with quantifiable achievements.

### Salary Estimation

    Estimate salary for a senior software engineer in Bangalore with 5 years of experience.

### Interview Questions

    Generate 10 medium-difficulty interview questions for a backend developer.

------------------------------------------------------------------------

##  Testing the Tools Directly

    {"user_skills": ["python", "sql"], "target_job": "data scientist"}

------------------------------------------------------------------------

##  Troubleshooting

###  "address already in use :11434"

    lsof -i :11434
    kill -9 <PID>
    ollama serve

###  "Prompt missing required variables: agent_scratchpad"

Your prompt must include `{agent_scratchpad}`.

###  LLM not calling tools

Ensure you are using:

    create_openai_tools_agent

------------------------------------------------------------------------

##  Future Improvements

-   Resume PDF upload + text extraction
-   On-campus job recommender
-   Downloadable skill reports
-   Exporting results to PDF
-   UI theming & dark mode

------------------------------------------------------------------------

