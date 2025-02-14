# Use a lightweight Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy only requirements first (for caching layers)
COPY requirements.txt .

# Install dependencies with no cache to reduce image size
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose the application port (optional, but useful for documentation)
EXPOSE 5000  

# Run the app using Gunicorn with a fixed port (to remove `${PORT}`)
CMD gunicorn --bind 0.0.0.0:$PORT app:app
