FROM python:3.10-slim

WORKDIR /app

RUN pip install --upgrade pip
RUN pip install "gpt4all>=2.7.0"

COPY app.py .

CMD ["python", "app.py"]