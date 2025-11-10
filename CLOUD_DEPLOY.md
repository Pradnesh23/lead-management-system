# Cloud Deployment Guide - Make Your Project Live

This guide will help you deploy your HashAi project to the cloud so anyone can access it via a public URL.

## Quick Deploy Options

### Option 1: Render (Recommended - Easiest)

Render supports Docker and is free to start.

#### Step 1: Push to GitHub

1. Create a GitHub repository (if you haven't already)
2. Push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

#### Step 2: Deploy Backend to Render

1. Go to [render.com](https://render.com) and sign up/login
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `hashai-backend`
   - **Root Directory**: `backend`
   - **Environment**: `Docker`
   - **Dockerfile Path**: `backend/Dockerfile`
   - **Docker Context**: `backend`
   - **Docker Command**: `gunicorn --bind 0.0.0.0:$PORT --workers 4 --timeout 120 app:app`
5. Add Environment Variables:
   - `FLASK_ENV` = `production`
   - `PORT` = `5000`
   - `SECRET_KEY` = (generate a strong key: `python -c "import secrets; print(secrets.token_hex(32))"`)
   - `ALLOWED_ORIGINS` = (leave empty for now, we'll update after frontend deployment)
6. Click **"Create Web Service"**
7. **Copy your backend URL** (e.g., `https://hashai-backend.onrender.com`)

#### Step 3: Deploy Frontend to Render

1. In Render dashboard, click **"New +"** → **"Web Service"**
2. Connect the same GitHub repository
3. Configure:
   - **Name**: `hashai-frontend`
   - **Root Directory**: `frontend`
   - **Environment**: `Docker`
   - **Dockerfile Path**: `frontend/Dockerfile`
   - **Docker Context**: `frontend`
   - **Build Command**: `docker build --build-arg NEXT_PUBLIC_API_URL=$NEXT_PUBLIC_API_URL -t hashai-frontend .`
4. Add Environment Variables:
   - `NODE_ENV` = `production`
   - `NEXT_PUBLIC_API_URL` = (your backend URL from Step 2, e.g., `https://hashai-backend.onrender.com`)
5. Click **"Create Web Service"**
6. **Copy your frontend URL** (e.g., `https://hashai-frontend.onrender.com`)

#### Step 4: Update Backend CORS

1. Go back to your backend service in Render
2. Go to **Environment** tab
3. Update `ALLOWED_ORIGINS` with your frontend URL (e.g., `https://hashai-frontend.onrender.com`)
4. Save changes (Render will auto-redeploy)

#### ✅ Done!

Your application is now live at your frontend URL!

---

### Option 2: DigitalOcean App Platform

#### Step 1: Push to GitHub (same as above)

#### Step 2: Deploy to DigitalOcean

1. Go to [digitalocean.com](https://digitalocean.com) and sign up
2. Go to **App Platform** → **Create App**
3. Connect your GitHub repository
4. DigitalOcean will auto-detect your `docker-compose.yml`
5. Configure environment variables:
   - `SECRET_KEY` = (generate a strong key)
   - `ALLOWED_ORIGINS` = (your frontend URL)
   - `NEXT_PUBLIC_API_URL` = (your backend URL)
6. Click **"Create Resources"**

---

### Option 3: Fly.io (Great for Docker)

#### Step 1: Install Fly CLI

```bash
# Windows (PowerShell)
iwr https://fly.io/install.ps1 -useb | iex
```

#### Step 2: Login and Deploy

```bash
fly auth login
fly launch
```

Follow the prompts to deploy both services.

---

## Environment Variables Summary

### Backend
- `FLASK_ENV` = `production`
- `PORT` = `5000` (or use platform's PORT variable)
- `SECRET_KEY` = (generate strong key)
- `ALLOWED_ORIGINS` = (your frontend URL)

### Frontend
- `NODE_ENV` = `production`
- `NEXT_PUBLIC_API_URL` = (your backend URL)

## Generate Secret Key

Run this command to generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Or use this online tool: https://randomkeygen.com/

## Testing Your Live Deployment

1. Visit your frontend URL
2. Try to sign up or log in
3. Test creating, editing, and deleting leads
4. Check browser console for any errors

## Troubleshooting

### CORS Errors
- Make sure `ALLOWED_ORIGINS` includes your exact frontend URL
- Include `https://` protocol
- No trailing slash

### Environment Variables Not Working
- Frontend: Variables must start with `NEXT_PUBLIC_` to be exposed
- Backend: Restart/redeploy after adding variables

### Build Failures
- Check build logs in your platform dashboard
- Ensure all files are committed to GitHub
- Verify Dockerfile paths are correct

## Share Your Live Project

Once deployed, share your frontend URL with anyone:
- Example: `https://hashai-frontend.onrender.com`
- They can access it from anywhere in the world!

## Free Tier Limits

- **Render**: Free tier available, but services may spin down after inactivity
- **DigitalOcean**: Free trial available
- **Fly.io**: Free tier with generous limits

---

**Need help?** Check the platform's documentation or review the build logs in your dashboard.

