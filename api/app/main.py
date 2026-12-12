"""Entry point of the Greeting API built with FastAPI."""  # Module docstring describing the file's purpose.

import os  # Provides access to environment variables for runtime configuration.

import uvicorn  # ASGI server used to run the FastAPI application.
from fastapi import FastAPI  # Core FastAPI class used to create the web application.
from fastapi.middleware.cors import CORSMiddleware  # Middleware that lets browser apps on other origins call this API.

from app.schemas import GreetingRequest, GreetingResponse  # Request/response models defined in schemas.py.
from app.user_api import user_api 

API_HOST: str = "0.0.0.0"  # Bind to all network interfaces so the API is reachable from outside a Docker container.
API_PORT: int = 3001  # Port on which the API listens, as required by the project specification.
DEFAULT_ALLOWED_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000"  # Origins of the UI application by default.
ALLOWED_ORIGINS: list[str] = [  # Final list of browser origins that are allowed to call the API.
    origin.strip()  # Removes accidental whitespace around each configured origin.
    for origin in os.getenv("CORS_ALLOWED_ORIGINS", DEFAULT_ALLOWED_ORIGINS).split(",")  # Reads a comma-separated env var.
    if origin.strip()  # Ignores empty entries such as those produced by a trailing comma.
]  # Closes the list comprehension.

app = FastAPI(  # Creates the FastAPI application instance that holds all routes.
    title="Greeting API",  # Title displayed in the auto-generated API documentation.
    description="A simple API that returns a greeting for the supplied name.",  # Short summary shown in the docs.
    version="1.0.0",  # Semantic version of the API shown in the docs.
)  # Closes the FastAPI(...) constructor call.

app.add_middleware(  # Registers the CORS middleware so browsers accept responses from this API.
    CORSMiddleware,  # The middleware class that adds the CORS headers to responses.
    allow_origins=ALLOWED_ORIGINS,  # Only the listed UI origins may call the API from a browser.
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],  # Allows CRUD endpoints and browser CORS preflight requests.
    allow_headers=["Content-Type"],  # Allows the Content-Type header required for JSON request bodies.
)  # Closes the add_middleware(...) call.


@app.post(  # Registers the function below as a handler for HTTP POST requests.
    "/greet",  # URL path of the endpoint: POST http://<host>:3001/greet.
    response_model=GreetingResponse,  # Validates and documents the shape of the outgoing JSON response.
    summary="Generate a greeting",  # Short label displayed in the API documentation.
    tags=["Greeting"],  # Groups this endpoint under "Greeting" in the API documentation.
)  # Closes the decorator call.
def greet(payload: GreetingRequest) -> GreetingResponse:  # FastAPI parses and validates the JSON body into "payload".
    """Return a greeting such as {"message": "Hello Guha"} for the given name."""  # Docstring describing the handler.
    message = f"Hello, hi {payload.name}"  # Builds the greeting text using the validated name from the request.
    return GreetingResponse(message=message)  # Wraps the text in the response model; FastAPI serializes it to JSON.

user_api(app)
if __name__ == "__main__":  # Executes only when the file is run directly (python -m app.main), not when imported.
    uvicorn.run("app.main:app", host=API_HOST, port=API_PORT)  # Starts the Uvicorn server on host 0.0.0.0 and port 3001.
