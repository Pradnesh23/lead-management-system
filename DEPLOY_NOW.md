# 🚀 Deploy Your Project to the Cloud - Step by Step

Your project is ready to deploy! Follow these steps to make it live.

## 📋 Prerequisites

- ✅ Docker files are ready
- ✅ Code is ready
- ✅ Git repository exists

## 🎯 Quick Steps

### 1. Commit and Push Your Code

```bash
# Add all new files
git add .

# Commit
git commit -m "Add Docker deployment configuration"

# Push to GitHub
git push origin main
```

### 2. Deploy to Render (Recommended)

**Render is free and easy to use!**

#### A. Deploy Backend

1. Visit: https://render.com
2. Sign up/Login (use GitHub for easy connection)
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository
5. Configure:
   - **Name**: `hashai-backend`
   - **Root Directory**: `backend`
   - **Environment**: **Docker**
   - **Dockerfile Path**: `backend/Dockerfile`
   - **Docker Context**: `backend`
   - **Docker Command**: `gunicorn --bind 0.0.0.0:$PORT --workers 4 --timeout 120 app:app`
6. Add Environment Variables:
   ```
   FLASK_ENV = production
   PORT = 5000
   SECRET_KEY = 1856ef68f50e10a25c206f4d84f46d9d11ada4830f723063dbbb1b1cf06d3695
   ALLOWED_ORIGINS = (leave empty for now)
   ```
7. Click **"Create Web Service"**
8. Wait 5-10 minutes for deployment
9. **Copy your backend URL** (e.g., `https://hashai-backend-xxxx.onrender.com`)

#### B. Deploy Frontend

1. In Render dashboard, click **"New +"** → **"Web Service"**
2. Connect the same GitHub repository
3. Configure:
   - **Name**: `hashai-frontend`
   - **Root Directory**: `frontend`
   - **Environment**: **Docker**
   - **Dockerfile Path**: `frontend/Dockerfile`
   - **Docker Context**: `frontend`
   - **Build Command**: `docker build --build-arg NEXT_PUBLIC_API_URL=$NEXT_PUBLIC_API_URL -t hashai-frontend .`
4. Add Environment Variables:
   ```
   NODE_ENV = production
   NEXT_PUBLIC_API_URL = (paste your backend URL here)
   ```
5. Click **"Create Web Service"**
6. Wait for deployment
7. **Copy your frontend URL** (e.g., `https://hashai-frontend-xxxx.onrender.com`)

#### C. Update Backend CORS

1. Go back to your backend service
2. Click **"Environment"** tab
3. Update `ALLOWED_ORIGINS` with your frontend URL
4. Save (auto-redeploys)

## ✅ Success!

Your project is now live! Share your frontend URL with anyone.

**Example URLs:**
- Frontend: `https://hashai-frontend-xxxx.onrender.com`
- Backend: `https://hashai-backend-xxxx.onrender.com`

## 🔧 Alternative Platforms

### DigitalOcean App Platform
- Visit: https://digitalocean.com
- Go to App Platform
- Connect GitHub
- Auto-detects docker-compose.yml
- Deploy!

### Fly.io
```bash
# Install Fly CLI
iwr https://fly.io/install.ps1 -useb | iex

# Login and deploy
fly auth login
fly launch
```

## 📝 Important Notes

1. **Free Tier**: Render's free tier may spin down after inactivity (takes ~30 seconds to wake up)
2. **Database**: SQLite database persists in the container
3. **Environment Variables**: Make sure `NEXT_PUBLIC_API_URL` starts with `NEXT_PUBLIC_`
4. **CORS**: Backend `ALLOWED_ORIGINS` must match your frontend URL exactly

## 🐛 Troubleshooting

- **Build fails?** Check logs in Render dashboard
- **CORS errors?** Verify `ALLOWED_ORIGINS` matches frontend URL
- **Can't access?** Wait a few minutes, free tier takes time to start

## 📚 More Help

- Detailed guide: [CLOUD_DEPLOY.md](./CLOUD_DEPLOY.md)
- Quick guide: [QUICK_CLOUD_DEPLOY.md](./QUICK_CLOUD_DEPLOY.md)

---

**Ready to deploy?** Start with Step 1 above! 🚀

