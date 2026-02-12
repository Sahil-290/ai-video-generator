# 1. Base image
FROM python:3.9-slim

# 2. Set working directory
WORKDIR /app

# 3. Copy only requirements first
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the code
COPY . .

# 6. Expose FastAPI port
EXPOSE 8000

# 6. Run the app
CMD ["uvicorn", "api:app","--host","0.0.0.0","--port","8000"]
