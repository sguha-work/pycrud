# Greeting API

A small FastAPI service that accepts a name and returns a greeting. It listens on **port 3001**.

## Endpoint

`POST /greet`

Request body:

```json
{ "name": "Guha" }
```

Response body:

```json
{ "message": "Hello Guha" }
```

Validation: `name` is required and must be a string of 1-100 characters; otherwise the API returns `422 Unprocessable Entity`.

Interactive documentation is available at <http://localhost:3001/docs> once the service is running.

## Project structure

```
api/
├── app/
│   ├── __init__.py     # Package marker
│   ├── main.py         # FastAPI application and endpoint
│   └── schemas.py      # Request/response models
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

## Run with Docker

Prerequisite: [Docker](https://docs.docker.com/get-docker/) installed and running.

Run all commands from the `api` folder.

```bash
# 1. Build the image
docker build -t greeting-api .

# 2. Run the container, mapping host port 3001 to container port 3001
docker run --rm -p 3001:3001 --name greeting-api greeting-api
```

Stop the container with `Ctrl+C` (or `docker stop greeting-api` if running detached with `-d`).

## Run without Docker

Prerequisite: Python 3.10 or newer.

Run all commands from the `api` folder.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m app.main
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

Alternatively, start the server directly with Uvicorn:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 3001
```

## Test the API

**curl**

```bash
curl -X POST http://localhost:3001/greet \
  -H "Content-Type: application/json" \
  -d '{"name": "Guha"}'
```

**PowerShell**

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:3001/greet `
  -ContentType "application/json" -Body '{"name": "Guha"}'
```

Expected output:

```json
{"message":"Hello Guha"}
```
