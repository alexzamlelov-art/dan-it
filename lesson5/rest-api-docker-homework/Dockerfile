FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# CSV database is stored in a separate directory so it can use a named volume.
RUN mkdir -p /data
ENV CSV_FILE=/data/students.csv

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:app"]
