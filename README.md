# health-app

A small Flask app used to practise Docker and CI/CD. Practice code only.

## Endpoints
- `GET /health` returns `{"status": "ok"}`
- `POST /add` with JSON `{"a": 2, "b": 3}` returns `{"result": 5}`. If a or b is not a number it returns 400.

## Run locally
    py -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    py app.py

Open http://localhost:5000/health

## Run the tests
    pytest -v

There are 3 tests: health check, valid add, and a negative test (text instead of a number returns 400).

## Run in Docker
    docker build -t health-app .
    docker run -d -p 8080:5000 --name health-app health-app

Open http://localhost:8080/health (host port 8080 maps to container port 5000).
Stop it with `docker rm -f health-app`.
