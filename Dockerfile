# Start with a Python image
FROM python:3.11-slim

# Create the working folder inside the container
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install the required Python libraries
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project files
COPY . .

# Tell Docker that the app uses port 5000
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
