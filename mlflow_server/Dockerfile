FROM python:3.11-slim

WORKDIR /mlflow
RUN mkdir -p /C && ln -s /C /C:

RUN pip install --no-cache-dir --default-timeout=120 --retries 10 --upgrade pip
RUN pip install --no-cache-dir --default-timeout=120 --retries 10 numpy==2.2.6 mlflow==3.17.2

EXPOSE 5000

CMD ["mlflow", "server", "--host", "0.0.0.0", "--port", "5000"]

