FROM python:3.10-slim AS build
COPY . .

WORKDIR /app

COPY requirements.txt .



# Final Stage
FROM python:3.10-slim

WORKDIR /app

RUN pip install streamlit

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "streamlit_app.py"]