# AI Analytics Dashboard - Full Project Prompt

## Objective

Develop a complete full-stack data analytics and AI automation platform capable of:

- Collecting data automatically from external APIs
- Processing and transforming data using Python
- Storing data in PostgreSQL
- Generating dashboards with Power BI
- Using AI (LLMs) to automatically generate insights and summaries
- Automating workflows and scheduled tasks
- Optionally exposing APIs and frontend interfaces

The goal of this project is to simulate a real-world data engineering + AI analytics environment suitable for portfolio, internships and junior software engineering/data engineering positions.

---

# Main Technologies

## Backend
- Python 3.12+
- FastAPI
- SQLAlchemy
- Pydantic
- Pandas
- Requests
- Psycopg2

## Database
- PostgreSQL

## Automation
- APScheduler or Cron
- Optional: Apache Airflow

## AI Integration
- OpenAI API
- Optional: Claude API / Gemini API

## Frontend (Optional)
- React
- TypeScript
- TailwindCSS

## Dashboard
- Power BI

## Infrastructure
- Docker
- Docker Compose
- Git/GitHub

---

# Functional Requirements

## Data Collection
The system must:
- Consume external REST APIs
- Fetch data periodically
- Validate API responses
- Handle API failures gracefully

Examples:
- Financial APIs
- Weather APIs
- E-commerce APIs
- Public datasets

---

## Data Processing
The backend must:
- Clean data
- Normalize fields
- Remove invalid values
- Generate aggregated metrics
- Convert data into analytics-ready format

Use:
- Pandas
- Python scripts

---

## Database
The system must:
- Persist all collected data
- Store historical records
- Maintain analytics tables
- Support efficient querying

Use:
- PostgreSQL

Example tables:
- raw_data
- analytics
- reports
- ai_insights

---

## Dashboard
Power BI must:
- Connect directly to PostgreSQL
- Display KPIs
- Generate charts
- Show trends
- Provide filters and drill-downs

Suggested dashboards:
- Revenue overview
- Data trends
- Top categories
- Performance analytics
- AI-generated insights

---

## AI Insights
The system must:
- Send analytics summaries to an LLM
- Receive natural language insights
- Generate automated reports

Examples:
- Trend explanations
- Growth analysis
- Anomaly detection
- Business summaries

Use:
- OpenAI GPT API

---

## Automation
The system must:
- Execute periodic jobs
- Automatically update data
- Refresh metrics
- Generate scheduled reports

Use:
- APScheduler
- Cron jobs
- Optional: Airflow DAGs

---

# Suggested Architecture

```text
External APIs
      ↓
Python Data Collector
      ↓
Data Processing (Pandas)
      ↓
PostgreSQL Database
      ↓
Power BI Dashboard
      ↓
AI Insight Generator
      ↓
Reports / APIs / Frontend