FROM python:3.11-slim

WORKDIR /app

# System deps for scipy/numpy compilation
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc g++ && rm -rf /var/lib/apt/lists/*

# Install Python deps (cached layer)
COPY requirements_combined.txt .
RUN pip install --no-cache-dir -r requirements_combined.txt

# Copy combined backend entry point
COPY combined_backend.py .

# Copy sector backends
COPY sector-backends/ ./sector-backends/

# Copy steel model (webapp package)
COPY steel-transition-model/ ./steel-transition-model/

EXPOSE 7860

CMD ["uvicorn", "combined_backend:app", "--host", "0.0.0.0", "--port", "7860"]
