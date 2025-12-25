# --- Stage 1: Build stage ---
FROM python:3.9-slim AS builder

WORKDIR /app

# Install build dependencies for psutil (requires GCC)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Install packages directly to the system (instead of --user) to avoid path issues
RUN pip install --no-cache-dir -r requirements.txt

# --- Stage 2: Production stage ---
FROM python:3.9-slim

WORKDIR /app

# Copy the installed packages from the builder stage to the same location
COPY --from=builder /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

COPY . .

# Expose the API port
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]