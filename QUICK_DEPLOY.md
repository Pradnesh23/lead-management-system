# Quick Deployment Guide

## 🐳 Docker Deployment (Fastest - 2 minutes)

If you have Docker installed, this is the fastest way to deploy:

```bash
# Build and run everything
docker-compose up --build

# Access at http://localhost:3000
```

For production Docker deployment, see [DOCKER_DEPLOYMENT.md](./DOCKER_DEPLOYMENT.md)

---

## 🚀 Fast Track Deployment (5 minutes)

### Backend Deployment (Render)

1. Go to [render.com](https://render.com) and sign up with GitHub
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Select the `backend` folder as root directory
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `gunicorn app:app`
7. Add environment variables:
   - `SECRET_KEY`: Generate with `python -c "import secrets; print(secrets.token_hex(32))"`
   - `ALLOWED_ORIGINS`: Your frontend URL (update after frontend deployment)
   - `FLASK_ENV`: `production`
8. Click "Create Web Service"
9. Copy your backend URL (e.g., `https://your-backend.onrender.com`)

### Frontend Deployment (Netlify)

1. Go to [netlify.com](https://netlify.com) and sign up with GitHub
2. Click "Add new site" → "Import an existing project"
3. Connect your repository
4. Set **Base directory** to `frontend`
5. Set **Build command** to `npm run build`
6. Set **Publish directory** to `frontend/.next`
7. Add environment variable:
   - `NEXT_PUBLIC_API_URL`: Your backend URL from step above
8. Click "Deploy site"
9. Copy your frontend URL (e.g., `https://your-app.netlify.app`)

### Update Backend CORS

1. Go back to Render
2. Update `ALLOWED_ORIGINS` environment variable with your Netlify URL
3. Redeploy if needed

### ✅ Done!

Visit your Netlify URL and test the application.

---

**For detailed instructions, see [DEPLOYMENT.md](./DEPLOYMENT.md)**

