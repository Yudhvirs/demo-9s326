FROM python:3.14.6-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
# CMD ["gunicorn", "app:app"]docker build -t demo-9s326 .
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
