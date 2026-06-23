# Frontend Dockerfile
# Multi-stage build for React + Vite application

FROM node:20-alpine as builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy application code
COPY . .

# Build application
RUN npm run build


FROM node:20-alpine

WORKDIR /app

# Install production server
RUN npm install -g serve

# Copy built files from builder
COPY --from=builder /app/dist ./dist

# Default environment variables (can be overridden)
ENV VITE_API_URL=http://localhost:8000

# Expose port
EXPOSE 3000

# Start application
CMD ["serve", "-s", "dist", "-l", "3000"]
