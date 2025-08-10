FROM python:3.13.5-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    FLASK_APP=app.py \
    FLASK_ENV=production

WORKDIR /app

# Installer dépendances
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt

# Copier le code source
COPY . .

EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
