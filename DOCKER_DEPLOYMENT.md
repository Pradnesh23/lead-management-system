# Docker Deployment Guide

This guide covers deploying your HashAi application using Docker. Docker allows you to containerize your application and deploy it anywhere Docker is supported.

## Prerequisites

- [Docker](https://www.docker.com/get-started) installed (version 20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) installed (version 2.0+)

## Quick Start (Local Development)

1. **Clone and navigate to the project:**
   ```bash
   cd HashAi
   ```

2. **Create environment file (optional):**
   ```bash
   # Create .env file in root directory
   SECRET_KEY=your-secret-key-here
   ALLOWED_ORIGINS=http://localhost:3000
   NEXT_PUBLIC_API_URL=http://localhost:5000
   ```

3. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

5. **Stop the containers:**
   ```bash
   docker-compose down
   ```

## Production Deployment

### Option 1: Docker Compose (Single Server)

1. **Create production environment file:**
   ```bash
   # .env.prod
   SECRET_KEY=<generate-a-strong-secret-key>
   ALLOWED_ORIGINS=https://your-domain.com
   NEXT_PUBLIC_API_URL=http://backend:5000
   ```

2. **Build and run:**
   ```bash
   docker-compose -f docker-compose.prod.yml --env-file .env.prod up -d --build
   ```

3. **View logs:**
   ```bash
   docker-compose -f docker-compose.prod.yml logs -f
   ```

### Option 2: Individual Docker Containers

#### Build Backend Image
```bash
cd backend
docker build -t hashai-backend .
docker run -d \
  -p 5000:5000 \
  -e SECRET_KEY=your-secret-key \
  -e ALLOWED_ORIGINS=http://localhost:3000 \
  -e FLASK_ENV=production \
  -v $(pwd)/data:/app/data \
  --name hashai-backend \
  hashai-backend
```

#### Build Frontend Image
```bash
cd frontend
docker build --build-arg NEXT_PUBLIC_API_URL=http://localhost:5000 -t hashai-frontend .
docker run -d \
  -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL=http://localhost:5000 \
  --name hashai-frontend \
  hashai-frontend
```

## Deploying to Cloud Platforms

### Render

1. **Create a new Web Service** on Render
2. **Connect your GitHub repository**
3. **Set build command:** `docker-compose build`
4. **Set start command:** `docker-compose up`
5. **Add environment variables** in the Render dashboard

### DigitalOcean App Platform

1. **Create a new App** on DigitalOcean
2. **Connect your GitHub repository**
3. **Select Docker** as the build type
4. **Use docker-compose.yml** or individual Dockerfiles
5. **Configure environment variables**

### AWS ECS / Fargate

1. **Build and push images to ECR:**
   ```bash
   # Build images
   docker build -t hashai-backend ./backend
   docker build -t hashai-frontend ./frontend
   
   # Tag and push to ECR
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
   docker tag hashai-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/hashai-backend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/hashai-backend:latest
   ```

2. **Create ECS task definitions** and services
3. **Configure environment variables** in task definitions

### Google Cloud Run

1. **Build and push to GCR:**
   ```bash
   # Build images
   docker build -t gcr.io/<project-id>/hashai-backend ./backend
   docker build -t gcr.io/<project-id>/hashai-frontend ./frontend
   
   # Push to GCR
   docker push gcr.io/<project-id>/hashai-backend
   docker push gcr.io/<project-id>/hashai-frontend
   ```

2. **Deploy to Cloud Run:**
   ```bash
   gcloud run deploy hashai-backend \
     --image gcr.io/<project-id>/hashai-backend \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

### Azure Container Instances

1. **Build and push to ACR:**
   ```bash
   az acr build --registry <registry-name> --image hashai-backend:latest ./backend
   az acr build --registry <registry-name> --image hashai-frontend:latest ./frontend
   ```

2. **Deploy containers:**
   ```bash
   az container create \
     --resource-group <resource-group> \
     --name hashai-backend \
     --image <registry-name>.azurecr.io/hashai-backend:latest \
     --registry-login-server <registry-name>.azurecr.io \
     --environment-variables SECRET_KEY=your-key ALLOWED_ORIGINS=https://your-domain.com
   ```

## Docker Commands Reference

### Build Images
```bash
# Build backend
docker build -t hashai-backend ./backend

# Build frontend
docker build -t hashai-frontend ./frontend

# Build with docker-compose
docker-compose build
```

### Run Containers
```bash
# Run with docker-compose
docker-compose up

# Run in detached mode
docker-compose up -d

# Run specific service
docker-compose up backend
```

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs backend

# Follow logs
docker-compose logs -f
```

### Stop and Remove
```bash
# Stop containers
docker-compose stop

# Stop and remove containers
docker-compose down

# Remove volumes too
docker-compose down -v
```

### Update Containers
```bash
# Rebuild and restart
docker-compose up -d --build

# Restart specific service
docker-compose restart backend
```

## Environment Variables

### Backend
- `SECRET_KEY`: Secret key for JWT tokens (required in production)
- `ALLOWED_ORIGINS`: Comma-separated list of allowed CORS origins
- `FLASK_ENV`: Set to `production` for production
- `PORT`: Port to run on (default: 5000)

### Frontend
- `NEXT_PUBLIC_API_URL`: Backend API URL (must start with `NEXT_PUBLIC_`)
- `NODE_ENV`: Set to `production` for production builds

## Database Persistence

The SQLite database is stored in a Docker volume (`backend-db`). To persist data:

1. **Using named volume (default in docker-compose.yml):**
   - Data persists in Docker's volume storage
   - To backup: `docker run --rm -v hashai_backend-db:/data -v $(pwd):/backup alpine tar czf /backup/db-backup.tar.gz /data`

2. **Using bind mount:**
   - Change volume in docker-compose.yml to: `./backend/data:/app/data`
   - Data persists on host filesystem

## Production Checklist

- [ ] Set strong `SECRET_KEY` environment variable
- [ ] Update `ALLOWED_ORIGINS` with production frontend URL
- [ ] Set `NEXT_PUBLIC_API_URL` to production backend URL
- [ ] Configure database backups
- [ ] Set up reverse proxy (nginx) if needed
- [ ] Configure SSL/TLS certificates
- [ ] Set up monitoring and logging
- [ ] Configure resource limits (CPU, memory)
- [ ] Set up health checks
- [ ] Test deployment in staging environment

## Troubleshooting

### Container won't start
```bash
# Check logs
docker-compose logs

# Check container status
docker ps -a

# Inspect container
docker inspect <container-name>
```

### Port already in use
```bash
# Change ports in docker-compose.yml
# Or stop conflicting service
docker-compose down
```

### Build fails
```bash
# Clear Docker cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```

### Database issues
```bash
# Remove volume and recreate
docker-compose down -v
docker-compose up -d
```

### CORS errors
- Ensure `ALLOWED_ORIGINS` includes your frontend URL
- Check that frontend is using correct `NEXT_PUBLIC_API_URL`
- Verify both containers are on the same network

## Next Steps

- Set up CI/CD pipeline (GitHub Actions, GitLab CI)
- Configure reverse proxy with nginx
- Set up monitoring (Prometheus, Grafana)
- Implement database backups
- Add health check endpoints
- Configure auto-scaling

