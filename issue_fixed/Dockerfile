FROM python:3.14-slim

# working directory
WORKDIR /app

# copy source
COPY . /app

# create virtual environment and install dependencies
RUN python -m venv .venv \
    && . .venv/bin/activate \
    && pip install --upgrade pip setuptools wheel \
    && pip install -r requirements.txt

EXPOSE 8000

# default command to start the API
CMD [".venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
