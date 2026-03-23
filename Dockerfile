# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose port (Cloud Run uses 8080 by default)
EXPOSE 8080

# Start the application using uvicorn
# main:app refers to app = FastAPI() in main.py
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
