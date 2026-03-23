from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import GeminiAgent
import uvicorn

# Initialize the FastAPI app
app = FastAPI(
    title="Gemini Summarizer Agent",
    description="A simple AI agent that summarizes text using Google Gemini API.",
    version="1.0.0"
)

# Initialize the Gemini Agent
# This will raise a ValueError if GEMINI_API_KEY is missing, crashing the app early (fail-fast)
try:
    agent = GeminiAgent()
except ValueError as e:
    print(f"Configuration Error: {e}")
    agent = None

# Request Model
class SummarizeRequest(BaseModel):
    text: str

# Response Model
class SummarizeResponse(BaseModel):
    summary: str

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "online", "message": "Gemini Summarizer API is running."}

@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest):
    """
    Endpoint to summarize text.
    Expects JSON: {"text": "..."}
    """
    if not agent:
        raise HTTPException(status_code=500, detail="Gemini API is not configured. Please set GEMINI_API_KEY.")
    
    if not request.text:
        raise HTTPException(status_code=400, detail="Text for summarization cannot be empty.")

    try:
        summary = await agent.summarize(request.text)
        return SummarizeResponse(summary=summary)
    except Exception as e:
        # Log the error (could use a logger in a more complex app)
        print(f"Summarization failed: {e}")
        raise HTTPException(status_code=500, detail="An error occurred during summarization.")

if __name__ == "__main__":
    # Local run usage (optional, usually run via uvicorn command)
    uvicorn.run(app, host="0.0.0.0", port=8080)
