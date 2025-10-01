# Use an official Python runtime as the base image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy only the requirements file first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port if the bot uses webhooks (optional)
# EXPOSE 8443

# Set environment variables (if needed)
ENV PYTHONUNBUFFERED=1

# Command to run the bot
CMD ["python", "main.py"]
