FROM python:3.11-slim
WORKDIR /app
COPY Requirements.txt .
RUN pip install --no-cache-dir -r Requirements.txt
COPY . .
ENV FLASK_APP=api-rest.py

EXPOSE 8080
CMD ["flask", "run", "--host=0.0.0.0", "--port=8080"]