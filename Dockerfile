FROM mcr.microsoft.com/playwright/python:v1.58.0-jammy


WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN mkdir -p logs

CMD ["python", "main.py"]
