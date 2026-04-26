FROM python:3.9-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Tambahkan user non-root agar aman
RUN adduser -D myuser
USER myuser
COPY . .
CMD ["python", "app.py"]
