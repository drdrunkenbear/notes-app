# 1. Use the official, lightweight Python image
FROM python:3.9-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the rest of the application files into the container
COPY app.py .

# 5. Expose port 5000 so the host can communicate with the app
EXPOSE 5000

# 6. Command to start the Flask application
CMD ["python", "app.py"]