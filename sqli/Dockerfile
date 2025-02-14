FROM python:3.9

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Set up a script to initialize the database
RUN echo "#!/bin/bash\npython3 -c 'from app import init_db; init_db()'\nflask run --host=0.0.0.0 --port=5000 --debug" > /app/start.sh
RUN chmod +x /app/start.sh

ENV FLASK_ENV=development

CMD ["/app/start.sh"]