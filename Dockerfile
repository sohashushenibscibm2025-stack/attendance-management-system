FROM python:3.1
WORKDIR /app
COPY . .
CMD ["python", "main.py"]