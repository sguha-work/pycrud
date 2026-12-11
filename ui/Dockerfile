# ---------- Stage 1: build the static files ----------
# Use a slim Node.js image that provides npm and the tooling Vite needs.
FROM node:20-alpine AS build

# Set the working directory inside the build container.
WORKDIR /app

# URL the browser will use to reach the API; baked into the bundle at build time (Vite inlines VITE_* variables).
ARG VITE_API_BASE_URL=http://localhost:3001
# Expose the build argument as an environment variable so Vite can read it during "npm run build".
ENV VITE_API_BASE_URL=${VITE_API_BASE_URL}

# Copy only the dependency manifests first so Docker can cache the install layer between builds.
COPY package*.json ./

# Install the dependencies declared in package.json (respects package-lock.json when present).
RUN npm install

# Copy the remaining application source code.
COPY . .

# Create the optimized production bundle in /app/dist.
RUN npm run build

# ---------- Stage 2: serve the static files ----------
# Use a small Nginx image as the runtime; Node.js is not needed at runtime.
FROM nginx:1.27-alpine

# Replace the default Nginx site configuration with our SPA-friendly configuration.
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy the built static files from the build stage into Nginx's web root.
COPY --from=build /app/dist /usr/share/nginx/html

# Document that the container listens on port 3000.
EXPOSE 3000

# Run Nginx in the foreground so the container keeps running.
CMD ["nginx", "-g", "daemon off;"]
