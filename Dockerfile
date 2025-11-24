FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY functions.py .
#port, (also change in app.py)
EXPOSE 2000
CMD ["python", "app.py"]

