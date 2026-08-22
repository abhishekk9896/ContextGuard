FROM python:3.10-slim

# Install system dependencies & Git
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependency manifests and install packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt checkov

# Copy project source code
COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]