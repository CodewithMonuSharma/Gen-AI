# Gemini Summarizer Agent

A production-ready AI agent built with FastAPI and Google Gemini API for text summarization.

## Features
- **FastAPI**: High performance, easy to use.
- **Google Gemini**: State-of-the-art AI for text generation.
- **Dockerized**: Ready for deployment on Google Cloud Run.
- **Clean Architecture**: Simple and modular code.

## Prerequisites
- Python 3.9+
- A Google Gemini API Key. Get it from [AI Studio](https://aistudio.google.com/app/apikey).

## Local Setup

1. **Clone/Move to project directory**:
   ```bash
   cd gemini-summarizer
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variable**:
   - Create a `.env` file (optional if using `python-dotenv`) or set it in your terminal:
     ```bash
     export GEMINI_API_KEY="your-api-key-here"
     # On Windows (PowerShell):
     # $env:GEMINI_API_KEY="your-api-key-here"
     ```

5. **Run the application**:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8080 --reload
   ```

## Usage
Send a POST request to `/summarize`:

```bash
curl -X POST "http://localhost:8080/summarize" \
     -H "Content-Type: application/json" \
     -d '{"text": "Python is a high-level, interpreted, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation. Python is dynamically typed and garbage-collected. It supports multiple programming paradigms, including structured, object-oriented and functional programming."}'
```

---

## Deployment to Google Cloud Run

1. **Enable the necessary Google Cloud APIs**:
   ```bash
   gcloud services enable run.googleapis.com containerregistry.googleapis.com
   ```

2. **Deploy directly from source**:
   Replace `PROJECT_ID` with your Google Cloud Project ID.
   ```bash
   gcloud run deploy gemini-summarizer \
     --source . \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars GEMINI_API_KEY=your-api-key-here \
     --port 8080
   ```

---

## Project Structure
- `main.py`: FastAPI application and API endpoints.
- `agent.py`: Google Gemini integration logic.
- `requirements.txt`: Project dependencies.
- `Dockerfile`: Containerization setup.
