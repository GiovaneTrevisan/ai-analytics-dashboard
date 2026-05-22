# AI Analytics Dashboard

## Project Overview
The AI Analytics Dashboard is a full-stack data analytics and AI automation platform. It is designed to automatically collect financial data from external APIs (Yahoo Finance), process the data using Python and Pandas, store the historical and analytical data in PostgreSQL, and present the insights using a Power BI dashboard. Additionally, the project utilizes **Google Gemini AI** to automatically generate business insights and summaries based on the processed data.

## Technologies Used
- **Backend:** Python 3.12+, FastAPI, SQLAlchemy, Pydantic, Pandas, Requests, Psycopg2
- **Database:** PostgreSQL
- **Automation:** APScheduler
- **AI Integration:** Google Gemini API
- **Dashboard:** Power BI
- **Infrastructure:** Docker, Docker Compose, Git

## Architecture Diagram
```text
External APIs (Yahoo Finance)
      ↓
Python Data Collector
      ↓
Data Processing (Pandas)
      ↓
PostgreSQL Database
      ↓
Power BI Dashboard
      ↓
AI Insight Generator (Gemini)
      ↓
Reports / APIs
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd "AI Analytics Dashboard"
   ```

2. **Set up Environment Variables:**
   Create a `.env` file at the root of the project (or modify the existing one) with the following keys:
   ```env
   # API Settings
   API_ENV=development

   # PostgreSQL Database
   POSTGRES_USER=analytics_user
   POSTGRES_PASSWORD=analytics_password
   POSTGRES_DB=analytics_db
   POSTGRES_HOST=db
   POSTGRES_PORT=5432
   DATABASE_URL=postgresql://${POSTGRES_USER}:${POSTGRES_PASSWORD}@${POSTGRES_HOST}:${POSTGRES_PORT}/${POSTGRES_DB}

   # Gemini Settings
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Start the Application using Docker:**
   We use Docker Compose to spin up both the database and the backend simultaneously.
   ```bash
   docker-compose up -d --build
   ```

## Using the Application

### 1. Manual Data Collection Trigger
By default, the automation scheduler fetches data and generates insights every day at 18:00. However, you can force an immediate update by calling the API endpoint:
```bash
curl -X 'POST' 'http://localhost:8000/api/v1/trigger-update'
```
*(You can also test this via Swagger UI)*

### 2. Connecting to Power BI
The PostgreSQL database is exposed on your local machine on port **5433** to avoid conflicts with local database installations.
To connect Power BI:
- **Server:** `localhost:5433`
- **Database:** `analytics_db`
- **User:** `analytics_user`
- **Password:** `analytics_password`

### 3. API Documentation
Once the FastAPI backend is running, the interactive API documentation (Swagger UI) can be accessed at:
- http://localhost:8000/docs

## Features
- **ETL Pipeline:** Fetches raw financial data, processes it with Pandas, and stores it in a structured format in PostgreSQL.
- **REST APIs:** Structured endpoints to interact with the analytics data and trigger pipelines.
- **AI Automation:** Uses Google Gemini to explain trends and generate actionable business insights.
- **Data Visualization:** Ready to be connected to Power BI for rich dashboards.
- **Dockerized Environment:** The entire application runs isolated in containers.

## Future Improvements
- Add an interactive web frontend using React.
- Implement more advanced ML models for anomaly detection.
- Add user authentication to the API endpoints.
