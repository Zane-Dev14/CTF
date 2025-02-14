# Use official Python 3.9 image
FROM python:3.9

# Set working directory
WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Create the startup script properly
RUN printf '#!/bin/bash\npython3 -c "from app import init_db; init_db()"\nexec python -m flask run --host=0.0.0.0 --port=5000' > /app/start.sh
RUN chmod +x /app/start.sh

# Set environment variables for production
ENV FLASK_ENV=production
ENV FLASK_APP=app.py

# Use CMD instead of ENTRYPOINT for easier overrides
CMD ["/bin/bash", "/app/start.sh"]
