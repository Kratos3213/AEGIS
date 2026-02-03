# AEGIS Enterprise Dockerfile
# Multi-stage build for AEGIS Enterprise penetration testing framework

# Build stage
FROM python:3.11-slim as builder

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libffi-dev \
    libssl-dev \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Production stage
FROM python:3.11-slim

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    nmap \
    netcat-openbsd \
    iputils-ping \
    dnsutils \
    curl \
    postgresql-client \
    redis-tools \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd --create-home --shell /bin/bash aegis
USER aegis

# Set working directory
WORKDIR /home/aegis

# Copy virtual environment from builder
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy application code
COPY --chown=aegis:aegis . .

# Create necessary directories
RUN mkdir -p logs reports data evidence

# Set environment variables
ENV PYTHONPATH=/home/aegis/src
ENV AEGIS_LOG_LEVEL=INFO

# Enterprise environment variables
ENV ENTERPRISE_MODE=multi_tenant
ENV MAX_TENANTS=100
ENV COMPLIANCE_ENABLED=true
ENV API_ENABLED=true
ENV STORAGE_BACKEND=minio
ENV CACHE_BACKEND=redis

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expose ports
EXPOSE 8000 8001

# Default command - run enterprise API
CMD ["python", "-m", "uvicorn", "src.enterprise.integration_api:app", "--host", "0.0.0.0", "--port", "8000"]