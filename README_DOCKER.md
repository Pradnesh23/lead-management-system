# Docker Quick Start

## Prerequisites

- [Docker](https://www.docker.com/get-started) installed
- [Docker Compose](https://docs.docker.com/compose/install/) installed

## Quick Start

1. **Build and run:**
   ```bash
   docker-compose up --build
   ```

2. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000

3. **Stop containers:**
   ```bash
   docker-compose down
   ```

## Production Deployment

For production, use the production compose file:

```bash
# Create .env.prod file with your environment variables
SECRET_KEY=your-secret-key-here
ALLOWED_ORIGINS=https://your-domain.com
NEXT_PUBLIC_API_URL=https://your-backend-url.com

# Deploy
docker-compose -f docker-compose.prod.yml --env-file .env.prod up -d --build
```

## Deploy to Cloud

Docker containers can be deployed to:
- **Railway**: Supports Docker directly
- **Render**: Supports Docker Compose
- **DigitalOcean App Platform**: Docker support
- **AWS ECS/Fargate**: Container orchestration
- **Google Cloud Run**: Serverless containers
- **Azure Container Instances**: Container hosting

See [DOCKER_DEPLOYMENT.md](./DOCKER_DEPLOYMENT.md) for detailed cloud deployment instructions.

## Commands Reference

```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Remove volumes too
docker-compose down -v
```

