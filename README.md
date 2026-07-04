# Tech News Agent using LangGraph

A simple end-to-end LangGraph project that demonstrates how real-world AI workflows are built using stateful orchestration.

The application:

- Fetches the latest technology news
- Summarizes the news using Gemini
- Generates an email body
- Sends the summary to Gmail using SMTP

---

## Architecture

```text
User
  ↓
LangGraph
  ↓
search_news
  ↓
summarize_news
  ↓
create_email
  ↓
send_email
  ↓
Gmail
```

---

## Workflow Graph

```text
START
   ↓
search_news
   ↓
summarize_news
   ↓
create_email
   ↓
send_email
   ↓
END
```

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Google Gemini
- Google News RSS
- Gmail SMTP
- dotenv

---

## Project Structure

```text
tech-news-agent/

services/
├── news_service.py
├── gemini_service.py
└── email_service.py

nodes/
├── search_news.py
├── summarize_news.py
├── create_email.py
└── send_email.py

graph.py
state.py
main.py
requirements.txt
```

---

## State Design

```python
class AgentState(TypedDict):
    query: str
    articles: list
    summary: str
    email_body: str
    email_sent: bool
    error: str
```

---

## Setup

### Clone

```bash
git clone <repo-url>
cd tech-news-agent
```

### Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create `.env`

```env
GEMINI_API_KEY=your_key

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

---

## Run

```bash
python main.py
```

---

## Concepts Learned

This project demonstrates:

- LangGraph State
- Nodes
- State Merging
- Sequential Workflows
- Service Layer Architecture
- LLM Integration
- External API Integration
- Email Automation
- Agent Workflow Design

---

## Future Enhancements

- Conditional Edges
- Parallel Execution
- Fan-Out / Fan-In
- Reducers
- Human-in-the-loop
- Multi-Agent Systems
- Memory & Checkpointing

---

## Sample Workflow

```text
Fetch News
    ↓
Generate Summary
    ↓
Create Email
    ↓
Send Email
```