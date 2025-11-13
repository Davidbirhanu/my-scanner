 
# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy all project files into the container
COPY . /app

# Install the Python libraries needed by the script
RUN pip install --no-cache-dir -r requirements.txt

# Run scanner.py when the container launches
CMD ["python", "scanner.py", "urls.txt"]

