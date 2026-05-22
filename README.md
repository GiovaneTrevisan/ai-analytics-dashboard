# AI Analytics Dashboard

## Project Overview
The AI Analytics Dashboard is a full-stack data analytics and AI automation platform. It is designed to automatically collect financial data from external APIs (such as Yahoo Finance), process the data using Python and Pandas, store the historical and analytical data in PostgreSQL, and present the insights using a Power BI dashboard. Additionally, the project utilizes the OpenAI API to automatically generate business insights and summaries based on the processed data.

## Technologies Used
- **Backend:** Python 3.12+, FastAPI, SQLAlchemy, Pydantic, Pandas, Requests, Psycopg2
- **Database:** PostgreSQL
- **Automation:** APScheduler
- **AI Integration:** OpenAI API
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
AI Insight Generator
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
   Copy `.env.example` to `.env` (or create a `.env` file) and fill in your credentials.

3. **Start the Database:**
   ```bash
   docker-compose up -d db
   ```

4. **Set up Python Virtual Environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

5. **Run the Backend Server:**
   ```bash
   uvicorn main:app --reload
   ```

## Environment Variables
The application requires a `.env` file at the root of the project with the following keys:
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DB`
- `POSTGRES_HOST`
- `POSTGRES_PORT`
- `DATABASE_URL`
- `OPENAI_API_KEY`

## API Documentation
Once the FastAPI backend is running, the interactive API documentation (Swagger UI) can be accessed at:
- http://localhost:8000/docs

## Features
- **ETL Pipeline:** Fetches raw financial data, processes it with Pandas, and stores it in a structured format in PostgreSQL.
- **REST APIs:** Structured endpoints to interact with the analytics data.
- **AI Automation:** Uses LLMs to explain trends and generate actionable business insights.
- **Data Visualization:** Ready to be connected to Power BI for rich dashboards.

## Deployment
The backend and database are fully containerized and can be deployed easily on platforms like Render, Railway, AWS ECS, or DigitalOcean.

### Suggested Platforms
- **Database:** Render, Supabase, or AWS RDS for managed PostgreSQL.
- **Backend:** Railway or Render using Docker deployment.

### Deployment Steps (Railway Example)
1. Fork and push this repository to GitHub.
2. Log into [Railway](https://railway.app/).
3. Create a new PostgreSQL Database service.
4. Create a new GitHub repo service and select this project.
5. In the service settings, add the required environment variables:
   - `DATABASE_URL` (Use the internal connection string provided by Railway's DB service)
   - `OPENAI_API_KEY`
6. Railway will automatically build the `Dockerfile` in the `backend` directory and deploy the API.

## Future Improvements
- Add an interactive web frontend using React.
- Implement more advanced ML models for anomaly detection.
- Containerize the entire backend using Docker.
