# Greeting Application

A small full-stack application: enter a name in the web page and the backend responds with a greeting.

| Component | Folder | Tech                | Port   | Details                      |
| --------- | ------ | ------------------- | ------ | ---------------------------- |
| API       | `api/` | Python, FastAPI     | `3001` | [`api/README.md`](api/README.md) |
| UI        | `ui/`  | React, Vite, Nginx  | `3000` | [`ui/README.md`](ui/README.md)   |

```
Browser ──> UI  (http://localhost:3000)
   │
   └──────> API (http://localhost:3001/greet)   {"name":"Guha"} -> {"message":"Hello Guha"}
```

## Project structure

```
.
├── api/                  # FastAPI backend (with its own Dockerfile)
├── ui/                   # React + Vite frontend (with its own Dockerfile)
├── docker-compose.yml    # Runs both containers together
└── README.md
```

## Run everything with Docker Compose (recommended)

Prerequisite: [Docker](https://docs.docker.com/get-docker/) with Docker Compose v2 (included in Docker Desktop).

Run from the repository root:

```bash
# Build the images and start both containers
docker compose up --build
```

Then open:

- UI: <http://localhost:3000>
- API docs (Swagger): <http://localhost:3001/docs>

Useful commands:

```bash
docker compose up --build -d   # Start in the background
docker compose logs -f         # Follow logs of both services
docker compose ps              # Show status (the api should be "healthy")
docker compose down            # Stop and remove the containers
```

The UI container starts only after the API passes its health check.

### Configuration

| Setting                      | Where                                | Default                                         |
| ---------------------------- | ------------------------------------ | ----------------------------------------------- |
| API URL used by the browser  | `ui` build arg `VITE_API_BASE_URL`   | `http://localhost:3001`                         |
| Origins allowed by the API   | `api` env var `CORS_ALLOWED_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000`   |

Both are set in `docker-compose.yml`. The API URL is baked into the UI at build time, so after changing it run `docker compose up --build` again. It must be an address reachable from your **browser**, not an internal Docker hostname.

## Run without Docker

Open two terminals. Start the API first.

**Terminal 1 – API** (Python 3.10+):

```powershell
cd api
python -m venv .venv
.\.venv\Scripts\Activate.ps1      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

**Terminal 2 – UI** (Node.js 18+):

```bash
cd ui
npm install
npm run dev
```

Open <http://localhost:3000>.

## Test the API directly

```bash
curl -X POST http://localhost:3001/greet \
  -H "Content-Type: application/json" \
  -d '{"name": "Guha"}'
```

Expected output: `{"message":"Hello Guha"}`

## Troubleshooting

| Symptom                                           | Likely cause and fix                                                                                              |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| "port is already allocated" / address in use      | Another process uses port 3000 or 3001. Stop it, or change the host side of the `ports` mapping in the compose file. |
| UI shows "Unable to get a greeting..."            | The API is not running, or the UI was opened from an origin not listed in `CORS_ALLOWED_ORIGINS`.                 |
| Changed `VITE_API_BASE_URL` but nothing changed   | It is applied at build time; rebuild with `docker compose up --build`.                                            |
