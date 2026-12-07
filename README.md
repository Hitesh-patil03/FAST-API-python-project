# Mini To-Do App

A small Python web application for beginner DevOps practice.

## What does it do?

- Opens a simple web page in your browser.
- Adds, displays and deletes tasks.
- Provides a health-check endpoint.
- Provides Swagger API documentation.

No database, authentication or complicated folder structure is required.
Tasks are stored in a Python list. They reset when the application restarts.
This is a learning app for a single process, not a production service.

## Technology

- Python 3.12
- FastAPI (web framework)
- Uvicorn (application server)
- HTML, CSS and JavaScript (frontend)

## Files

```text
mini-todo/
├── main.py          # Python application
├── index.html       # Web interface
├── requirements.txt
├── .gitignore
└── README.md
```

## Run on Ubuntu / Linux

```bash
cd mini-todo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## Run on Windows PowerShell

```powershell
cd mini-todo
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Open http://localhost:8000 in your browser. Press Ctrl+C to stop.

For Docker, use host 0.0.0.0 inside the container so published ports can work.
For local practice outside Docker, use 127.0.0.1.

## API endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | / | To-do web page |
| GET | /health | Health check |
| GET | /tasks | Show tasks |
| POST | /tasks | Add task |
| DELETE | /tasks/{id} | Delete task |
| GET | /docs | Swagger UI |

## Test using curl (Linux)

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn Docker"}'
curl http://localhost:8000/tasks
curl -X DELETE http://localhost:8000/tasks/1
```

Use the actual ID returned when creating the task. Windows users can use
Swagger at http://localhost:8000/docs.

## How it works

Browser -> Uvicorn -> FastAPI (main.py) -> Python list

- Uvicorn accepts HTTP requests and passes them to FastAPI.
- FastAPI selects the correct route, such as GET /health.
- The application returns the HTML page or a JSON response.
- The Python list stores tasks temporarily.

## Your DevOps assignments

### 1. Dockerfile
- Use a Python 3.12 base image.
- Copy requirements.txt and install the dependencies.
- Copy main.py and index.html.
- Run Uvicorn on 0.0.0.0:8000.
- Build your image and run a container with a published port.
- Test /health and create a task from your browser.

### 2. Docker Hub
- Tag your image.
- Push your image to your Docker Hub repository.
- Pull and run it on another machine.

### 3. Docker Compose (optional)
- Create a compose.yaml with one application service.
- Publish port 8000.
- Check logs using docker compose logs.

### 4. Nginx (optional, after Docker)
- Configure Nginx as a reverse proxy to the Python app on port 8000.
- Remember that Nginx does not execute Python itself.
- If both are containers, connect them to the same Docker network and use the app container/service name as upstream.

No Dockerfile or pipeline is included: write these yourself for practice.

## Troubleshooting

- ModuleNotFoundError: install requirements in the correct Python environment.
- Port already in use: choose another host port.
- Container cannot be accessed: check port mapping and bind Uvicorn to 0.0.0.0.
- 404 for a deleted task: check the task ID.
- Empty list after restart: expected; no permanent database.

Keep this unauthenticated demo on your local machine or a restricted test network.
