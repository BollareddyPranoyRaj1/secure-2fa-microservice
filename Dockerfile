FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y cron tzdata && rm -rf /var/lib/apt/lists/*

ENV TZ=UTC

COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /data /cron

COPY cron_job.txt /etc/cron.d/totp_cron
RUN chmod 0644 /etc/cron.d/totp_cron && crontab /etc/cron.d/totp_cron

EXPOSE 8080

CMD cron && uvicorn app:app --host 0.0.0.0 --port 8080
