FROM python:3.9-slim

WORKDIR /app

# Copy project files
COPY data.csv .
COPY config.yaml .
COPY run.py .
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "run.py"]
