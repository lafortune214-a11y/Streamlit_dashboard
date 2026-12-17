# Use a lightweight Python base image
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

# Expose Streamlit default port
EXPOSE 8501

# Start Streamlit application
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
