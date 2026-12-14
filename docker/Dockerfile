
FROM python:3.14-slim

WORKDIR /app

# Update Debian security packages
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies
COPY requirements.txt .

# Upgrade pip and setuptools, then install dependencies
RUN python -m pip install --no-cache-dir --upgrade pip setuptools \
    && python -m pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/

EXPOSE 5000

CMD ["python", "app/app.py"]
