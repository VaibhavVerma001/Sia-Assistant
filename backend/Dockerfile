# =========================
# Dockerfile for SIA PHASE 1
# =========================
FROM python:3.10-slim

# Install system dependencies for sound + TTS
RUN apt-get update && apt-get install -y \
    build-essential \
    portaudio19-dev \
    espeak \
    alsa-utils \
    pulseaudio \
    libasound-dev \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy code
COPY . .

# Set environment variables for audio
ENV PYTHONUNBUFFERED=1
ENV AUDIODEV=hw:0,0

# Default command
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
