FROM python:3.11-alpine
WORKDIR /app
COPY . .
RUN pip3 install -r requirements.txt pandas requests flask

ENV FLASK_RUN app.py
ENV FLASK_ENV development
ENV FLASK_RUN_PORT 8080
ENV FLASK_RUN_HOST 0.0.0.0

EXPOSE 8080
CMD ["flask", "run"]
