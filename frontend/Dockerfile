# Stage 1: Build the React Application
FROM node:20-alpine AS builder

WORKDIR /app

# Copy dependency definitions
COPY package.json ./

# Force public registry and ignore local lockfile to prevent E401 Auth errors
RUN npm config set registry https://registry.npmjs.org/ && \
    npm install

# Copy source code and build
COPY . .
# We run Vite build to generate the static files in /dist
# During build, we don't need a hardcoded VITE_API_BASE_URL because 
# the React app will use relative /api/v1 paths under the unified load balancer domain!
RUN npm run build


# Stage 2: Serve the application with NGINX
FROM nginx:alpine

# Copy the custom NGINX configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy the static assets from the builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Expose port (Cloud Run defaults to 8080)
EXPOSE 8080

# Start NGINX
CMD ["nginx", "-g", "daemon off;"]
