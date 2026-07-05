# Tech News Agent using LangGraph

A production-style AI workflow project built with LangGraph that demonstrates how stateful agent workflows, conditional routing, retry mechanisms, and orchestration patterns work in real-world systems.

The application:

* Fetches the latest technology news
* Summarizes the news using Google Gemini
* Generates an email body
* Sends the summary via Gmail SMTP
* Retries failed summarization workflows automatically

---

# Architecture

```text
User
  ↓
LangGraph
  ↓
search_news
  ↓
route_news
  ↓
summarize_news
  ↓
route_summary
  ↓
create_email
  ↓
send_email
  ↓
Gmail
```

---

# Workflow Graph

```text
START
   ↓
search_news
   ↓
route_news
   ↓
summarize_news
        |
        |
        V
  route_summary
       /      \
      /        \
success      failure
     |            |
     V            V
create_email  retry_summary
     |            |
     V            |
send_email        |
     |            |
     V            |
    END <---------+
```

---

# Features

* Fetch latest technology news using Google News RSS
* Generate AI-powered summaries using Gemini
* Create email content dynamically
* Send emails using Gmail SMTP
* Conditional workflow routing
* Automatic retry workflows
* Self-healing orchestration patterns
* Structured logging
* Stateful workflow execution

---

# Tech Stack

* Python
* LangGraph
* Google Gemini
* Google News RSS
* Gmail SMTP
* python-dotenv
* Logging
* TypedDict State Management

---

# Project Structure

```text
tech-news-agent/

├── config/
│   └── logger.py
│
├── nodes/
│   ├── search_news.py
│   ├── summarize_news.py
│   ├── retry_summary.py
│   ├── create_email.py
│   └── send_email.py
│
├── routers/
│   ├── news_router.py
│   └── summary_router.py
│
├── services/
│   ├── news_service.py
│   ├── gemini_service.py
│   └── email_service.py
│
├── graph.py
├── state.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

# State Design

```python
from typing import TypedDict

class AgentState(TypedDict):
    query: str
    articles: list
    summary: str
    email_body: str
    email_sent: bool
    error: str
    retry_count: int
```

---

# Workflow Concepts Implemented

This project demonstrates:

* State Management
* State Propagation
* State Merging
* Sequential Workflows
* Conditional Edges
* Routing Functions
* Retry Workflows
* Cyclic Graphs
* Orchestration Nodes
* Self-Healing Workflows
* Logging
* Service Layer Architecture
* LLM Integration
* External API Integration
* Email Automation

---

# Retry Workflow

The summarization workflow automatically retries failed operations.

```text
summarize_news
       |
       |
       V
route_summary
      /      \
     /        \
success      failure
    |            |
    V            V
create_email  retry_summary
                   |
                   |
                   V
             summarize_news
```

The workflow:

* Retries up to 3 times
* Clears previous errors before retrying
* Ends gracefully after maximum retries

---

# Setup

## Clone Repository

```bash
git clone <repository-url>
cd tech-news-agent
```

---

## Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

---

# Run Application

```bash
python main.py
```

---

# Example Execution

```text
Starting search news node
Found 5 articles

Starting summarize news node
Error found, retrying

Starting retry summary node
Retry attempt: 1

Starting summarize news node
Error found, retrying

Starting retry summary node
Retry attempt: 2

Starting summarize news node
Summary generated

Creating email body

Sending email

Email sent successfully
```

---

# Logging

The application uses structured logging for workflow execution tracking.

Example:

```text
2026-07-05 08:57:44 | INFO | search_news | Found 5 articles
2026-07-05 08:57:44 | INFO | summarize_news | Starting summarize news node
2026-07-05 08:57:44 | INFO | retry_summary | Retry attempt: 1
```

---

# Future Enhancements

* Fan-Out / Fan-In
* Parallel Execution
* Reducers
* Human-in-the-Loop
* Memory & Checkpointing
* Subgraphs
* Multi-Agent Systems
* Agent Supervisor Pattern
* Tool Calling Agents

---

# Learning Outcomes

By building this project, you gain hands-on experience with:

* LangGraph Fundamentals
* Stateful Agent Design
* Workflow Orchestration
* Retry Patterns
* Conditional Routing
* Agent Loops
* Self-Healing Systems
* Production-Style AI Workflows

---

# License

This project is intended for educational and learning purposes.
