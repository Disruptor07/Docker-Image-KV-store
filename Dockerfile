FROM python:3.9-slim

WORKDIR /KV_store

COPY . .

RUN pip install flask

CMD ["python","KV.py"]