FROM python:3.12-slim

# Munkakonyvtar beallitasa a konteneren belul
WORKDIR /app

# Fajlok bemasolasa a kontenerbe
COPY app.py .
COPY test_app.py .

# Alapertelmezett parancs az alkalmazas inditasakor
CMD ["python", "app.py"]
