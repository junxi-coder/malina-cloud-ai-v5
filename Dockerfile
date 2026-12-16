FROM python:3.11-slim

# 1️⃣ Install system‑level tools (like cleaning the counters)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 2️⃣ Copy the shopping list and install the Python packages
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3️⃣ Bring in the chef’s code
COPY main.py .

# 4️⃣ Serve the dish (run the API)
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]