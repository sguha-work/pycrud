# PyCRUD Application

A full-stack CRUD application built with React, Vite, FastAPI, SQLAlchemy, and PostgreSQL.

| Component | Folder | Technology | Port | Details |
| --- | --- | --- | --- | --- |
| API | `api/` | Python, FastAPI, SQLAlchemy | `3001` | [`api/README.md`](api/README.md) |
| UI | `ui/` | React, Vite, Nginx | `3000` | [`ui/README.md`](ui/README.md) |
| Database | External PostgreSQL | PostgreSQL | Configured by environment | Database settings are in `api/app/.env` |

## Application overview

The UI provides two areas:

- `/` - Greeting page that sends a name to `POST /greet`.
- `/user` - User management page with a table, create and edit modals, and confirmed deletes.

The API is available at `http://localhost:3001`, and interactive documentation is available at `http://localhost:3001/docs`.

## API reference

All request and response bodies use JSON unless noted otherwise.

### Common data structures

#### User

```json
{
  "id": 1,
  "name": "Guha",
  "address": "Hyderabad"
}
```

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| `id` | integer | Response only | User identifier |
| `name` | string | Yes | 1-100 characters |
| `address` | string | Yes | 5-100 characters |

#### Error response

```json
{
  "detail": "error occurred: description"
}
```

Validation errors use FastAPI's standard `422` response structure and include fields such as `detail`, `loc`, `msg`, and `type`.

### POST /greet

Generates a greeting for a supplied name.

Request:

```json
{
  "name": "Guha"
}
```

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| `name` | string | Yes | 1-100 characters |

Success response, `200 OK`:

```json
{
  "message": "Hello Guha"
}
```

Example:

```bash
curl -X POST http://localhost:3001/greet \
  -H "Content-Type: application/json" \
  -d '{"name":"Guha"}'
```

### POST /user

Creates a user.

Request:

```json
{
  "name": "Guha",
  "address": "Hyderabad"
}
```

Success response, `201 Created`:

```json
{
  "status": 201,
  "data": {
    "id": 1,
    "name": "Guha",
    "address": "Hyderabad"
  }
}
```

Example:

```bash
curl -X POST http://localhost:3001/user \
  -H "Content-Type: application/json" \
  -d '{"name":"Guha","address":"Hyderabad"}'
```

### GET /user

Returns all users.

Request: No request body.

Success response, `200 OK`:

```json
{
  "status": 200,
  "data": [
    {
      "id": 1,
      "name": "Guha",
      "address": "Hyderabad"
    }
  ]
}
```

An empty database returns:

```json
{
  "status": 200,
  "data": []
}
```

Example:

```bash
curl http://localhost:3001/user
```

### GET /user/name/{name}

Returns users whose names match the supplied name using a case-insensitive database search.

Path parameter:

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | string | Yes | Name or partial search text |

Request: No request body.

Success response, `200 OK`:

```json
{
  "status": 200,
  "data": [
    {
      "id": 1,
      "name": "Guha",
      "address": "Hyderabad"
    }
  ]
}
```

If no names match, `data` is an empty array.

Example:

```bash
curl http://localhost:3001/user/name/guha
```

### GET /user/id/{id}

Returns the user with the supplied ID.

Path parameter:

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | integer | Yes | Existing user identifier |

Request: No request body.

User found, `200 OK`:

```json
{
  "status": 200,
  "data": {
    "id": 1,
    "name": "Guha",
    "address": "Hyderabad"
  }
}
```

User not found, `200 OK`:

```json
{
  "status": 200,
  "data": null
}
```

Example:

```bash
curl http://localhost:3001/user/id/1
```

### PATCH /user/id/{id}

Partially updates a user's name, address, or both.

Path parameter:

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | integer | Yes | Existing user identifier |

Request: At least one optional field must be provided.

```json
{
  "name": "Updated Guha",
  "address": "Bangalore"
}
```

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| `name` | string or `null` | No | 1-100 characters when present |
| `address` | string or `null` | No | 5-100 characters when present |

Name-only request:

```json
{
  "name": "Updated Guha"
}
```

Address-only request:

```json
{
  "address": "Bangalore"
}
```

Success response, `200 OK`:

```json
{
  "status": 200,
  "data": {
    "id": 1,
    "name": "Updated Guha",
    "address": "Bangalore"
  }
}
```

Empty request error, `400 Bad Request`:

```json
{
  "detail": "At least one field (name or address) must be provided"
}
```

User not found, `404 Not Found`:

```json
{
  "detail": "User with id 1 not found"
}
```

Example:

```bash
curl -X PATCH http://localhost:3001/user/id/1 \
  -H "Content-Type: application/json" \
  -d '{"address":"Bangalore"}'
```

### DELETE /user/id/{id}

Deletes a user and returns the deleted record.

Path parameter:

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | integer | Yes | Existing user identifier |

Request: No request body.

Success response, `200 OK`:

```json
{
  "status": 200,
  "data": {
    "id": 1,
    "name": "Guha",
    "address": "Hyderabad"
  }
}
```

User not found, `404 Not Found`:

```json
{
  "detail": "User with id 1 not found"
}
```

Example:

```bash
curl -X DELETE http://localhost:3001/user/id/1
```

## UI routes and behaviour

### `/`

- Displays a name form.
- Calls `POST /greet`.
- Shows the returned greeting or an inline error message.

### `/user`

- Calls `GET /user` to list existing users.
- `Create User` opens a blank modal and calls `POST /user` on commit.
- `Edit` opens a modal populated with the selected user's existing values and calls `PATCH /user/id/{id}` on commit.
- `Delete` asks for browser confirmation, then calls `DELETE /user/id/{id}`.
- Create, edit, and delete actions reload the user list immediately after success.
- Validation prevents blank names and addresses shorter than five characters.
- API failures are shown as an inline error message.

## Project structure

```text
.
├── api/
│   ├── app/
│   │   ├── main.py       # FastAPI application and Greeting endpoint
│   │   ├── user_api.py   # User CRUD routes
│   │   ├── schemas.py    # Request and response models
│   │   ├── db.py         # Database session configuration
│   │   └── .env          # Database environment configuration
│   ├── Dockerfile
│   └── requirements.txt
├── ui/
│   ├── src/
│   │   ├── App.jsx       # Greeting page and /user route selection
│   │   ├── UserPage.jsx  # User CRUD table and modals
│   │   ├── App.css
│   │   ├── main.jsx
│   │   └── api/
│   │       ├── greetingApi.js
│   │       └── userApi.js
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Run everything with Docker Compose (recommended)

Prerequisite: [Docker](https://docs.docker.com/get-docker/) with Docker Compose v2 (included in Docker Desktop).

Run from the repository root:

```bash
# Build the images and start both containers
docker compose up --build
```


```bash
# Force recreation and clean up orphaned containers when rebuilding
docker compose up -d --build --force-recreate --remove-orphans
```

Then open:

- Greeting UI: <http://localhost:3000>
- User UI: <http://localhost:3000/user>
- API docs (Swagger): <http://localhost:3001/docs>
- OpenAPI JSON: <http://localhost:3001/openapi.json>

Useful commands:

```bash
# Start in the background
docker compose up --build -d

# Follow logs for all services
docker compose logs -f

# Show service status
docker compose ps

# Stop and remove containers
docker compose down
```

The UI container starts only after the API reports healthy.

### Docker configuration

| Setting | Where | Default |
| --- | --- | --- |
| API URL used by the browser | `ui` build argument `VITE_API_BASE_URL` | `http://localhost:3001` |
| Origins allowed by the API | `api` environment variable `CORS_ALLOWED_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000` |

Both Docker values are set in `docker-compose.yml`. The API URL is baked into the UI at build time, so after changing it run `docker compose up --build` again. It must be an address reachable from the browser, not an internal Docker hostname.

## Run without Docker

Open two terminals. Start the API first.

### Terminal 1 - API

Python 3.10+ is required.

macOS/Linux:

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

Windows PowerShell:

```powershell
cd api
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m app.main
```

Configure the PostgreSQL connection in `api/app/.env` before starting the API.

### Terminal 2 - UI

Node.js 18+ is required.

```bash
cd ui
npm install
npm run dev
```

Open:

- <http://localhost:3000>
- <http://localhost:3000/user>

To override the API URL for local development, copy `ui/.env.example` to `ui/.env` and set:

```dotenv
VITE_API_BASE_URL=http://localhost:3001
```

## Building the UI

```bash
cd ui
npm install
npm run build
npm run preview
```

The production build is written to `ui/dist`.

## Troubleshooting

| Symptom | Likely cause and fix |
| --- | --- |
| Port 3000 or 3001 is already allocated | Another process uses the port. Stop it, or change the host-side port mapping in `docker-compose.yml`. |
| UI cannot call the API | Verify the API is running at `http://localhost:3001` and the UI origin is listed in `CORS_ALLOWED_ORIGINS`. |
| `/user` is not loading | Check PostgreSQL configuration, API logs, and that `GET /user` succeeds. |
| `VITE_API_BASE_URL` appears unchanged | Vite bakes this value into the UI at build time. Rebuild with `docker compose up --build`. |
| Database connection fails | Verify `api/app/.env`, PostgreSQL availability, and the database/table configuration. |
| A Docker service remains unhealthy | Run `docker compose ps` and `docker compose logs api` for startup or database errors. |
