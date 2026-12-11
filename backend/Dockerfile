FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
# Deployment mode: every run of this image must provide DJANGO_SECRET_KEY -
# config.settings fails closed without it (even when DJANGO_DEBUG is
# omitted), so the development fallback can never serve a deployment.
ENV DJANGO_DEPLOYED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
