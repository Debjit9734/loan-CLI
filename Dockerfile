#A Dockerfile is a set of instructions that tells Docker how to package your Python application, including
#- Which Python version to use.
#- Which dependencies to install.
#- Which application files to copy.
#- Which command to execute when the container starts.

# Use an official Python image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ ./app/

# Copy CSV files
COPY data/ ./data/

# Run the CLI application
CMD ["python", "-m", "app.main"]
