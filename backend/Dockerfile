FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create models directory
RUN mkdir -p models

# Expose port
EXPOSE 8000

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Command to run training and then start the server
# In a real production environment, you might pre-train the model, 
# but for this portfolio piece, we'll ensure the model is trained on startup if it doesn't exist.
CMD ["sh", "-c", "python scripts/train_model.py && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
