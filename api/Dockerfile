# Use a slim official Python image to keep the final image small.
FROM python:3.15.3-slim

# Prevent Python from writing .pyc files into the container filesystem.
ENV PYTHONDONTWRITEBYTECODE=1
# Force Python output to be unbuffered so logs appear immediately in "docker logs".
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container; all following paths are relative to it.
WORKDIR /code

# Copy only the dependency list first so Docker can cache the install layer between builds.
COPY requirements.txt .

# Install the dependencies without caching pip downloads to reduce image size.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source code into the container.
COPY app ./app

# Create an unprivileged user so the application does not run as root (security best practice).
RUN useradd --create-home --shell /usr/sbin/nologin appuser
# Switch to the unprivileged user for all following instructions and at runtime.
USER appuser

# Document that the container listens on port 3001.
EXPOSE 3001

# Start the Uvicorn server, binding to all interfaces on port 3001.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3001"]
