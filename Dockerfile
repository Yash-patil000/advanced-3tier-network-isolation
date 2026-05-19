FROM python:3.9-slim

WORKDIR /app

RUN apt update && \
apt install -y gcc libmariadb-dev

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python","app.py"]
