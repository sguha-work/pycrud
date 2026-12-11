# Greeting UI

A single-page React application (built with [Vite](https://vitejs.dev/)) with a form and a label. Enter a name, click **Submit**, and the UI calls `POST /greet` on the Greeting API and shows the returned message (e.g. `Hello Guha`) in the label.

The UI runs on **port 3000** and expects the API on **port 3001**.

> **Start the API first** (see `../api/README.md`), otherwise the UI will show an error message.

## Project structure

```
ui/
├── src/
│   ├── api/greetingApi.js  # Function that calls POST /greet
│   ├── App.jsx             # Page with the form and result label
│   ├── App.css             # Styles
│   └── main.jsx            # React entry point
├── index.html              # HTML shell used by Vite
├── vite.config.js          # Vite configuration (port 3000)
├── nginx.conf              # Nginx config used in the Docker image
├── Dockerfile
├── .dockerignore
├── .env.example            # Example of the API URL setting
└── package.json
```

## Configuration

| Variable            | Default                 | Description                                                                      |
| ------------------- | ----------------------- | -------------------------------------------------------------------------------- |
| `VITE_API_BASE_URL` | `http://localhost:3001` | URL of the API **as reachable from your browser**. It is fixed at build time.    |

The API allows browser requests from `http://localhost:3000` by default (CORS). If you serve the UI from a different origin, set `CORS_ALLOWED_ORIGINS` (comma-separated) on the API.

## Run with Docker

Prerequisite: [Docker](https://docs.docker.com/get-docker/) installed and running.

Run all commands from the `ui` folder.

```bash
# 1. Build the image (the API URL is optional; shown here with its default value)
docker build -t greeting-ui --build-arg VITE_API_BASE_URL=http://localhost:3001 .

# 2. Run the container, mapping host port 3000 to container port 3000
docker run --rm -p 3000:3000 --name greeting-ui greeting-ui
```

Open <http://localhost:3000>. Stop with `Ctrl+C` (or `docker stop greeting-ui` if running detached with `-d`).

If the API is hosted elsewhere, rebuild with a different `--build-arg VITE_API_BASE_URL=<url>`.

## Run without Docker

Prerequisite: [Node.js](https://nodejs.org/) 18 or newer (includes npm).

Run all commands from the `ui` folder.

```bash
# 1. Install dependencies
npm install

# 2. (Optional) override the API URL
#    Copy .env.example to .env and edit VITE_API_BASE_URL

# 3. Start the development server
npm run dev
```

Open <http://localhost:3000>.

To create and preview a production build:

```bash
npm run build     # outputs static files to dist/
npm run preview   # serves dist/ on http://localhost:3000
```

## Usage

1. Type a name, for example `Guha`, into the **Name** field.
2. Click **Submit** (or press Enter).
3. The label below the form displays `Hello Guha`.
