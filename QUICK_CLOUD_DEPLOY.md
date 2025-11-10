# 🚀 Quick Cloud Deployment - Make Your Project Live

Follow these steps to deploy your project so anyone can access it online.

## Step 1: Push Your Code to GitHub

```bash
# Add all files
git add .

# Commit changes
git commit -m "Add Docker deployment configuration"

# Push to GitHub
git push origin main
```

## Step 2: Deploy to Render (Free & Easy)

### Deploy Backend First

1. Go to https://render.com and sign up/login
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Fill in:
   - **Name**: `hashai-backend`
   - **Root Directory**: `backend`
   - **Environment**: Select **"Docker"**
   - **Dockerfile Path**: `backend/Dockerfile`
   - **Docker Context**: `backend`
   - **Docker Command**: `gunicorn --bind 0.0.0.0:$PORT --workers 4 --timeout 120 app:app`
5. Click **"Advanced"** → **"Environment Variables"**:
   - Add `FLASK_ENV` = `production`
   - Add `PORT` = `5000`
   - Add `SECRET_KEY` = (generate one: run `python -c "import secrets; print(secrets.token_hex(32))"`)
   - Add `ALLOWED_ORIGINS` = (leave empty for now)
6. Click **"Create Web Service"**
7. **Wait for deployment** (takes 5-10 minutes)
8. **Copy your backend URL** (e.g., `https://hashai-backend.onrender.com`)

### Deploy Frontend

1. In Render dashboard, click **"New +"** → **"Web Service"**
2. Connect the same GitHub repository
3. Fill in:
   - **Name**: `hashai-frontend`
   - **Root Directory**: `frontend`
   - **Environment**: Select **"Docker"**
   - **Dockerfile Path**: `frontend/Dockerfile`
   - **Docker Context**: `frontend`
   - **Build Command**: `docker build --build-arg NEXT_PUBLIC_API_URL=$NEXT_PUBLIC_API_URL -t hashai-frontend .`
4. Click **"Advanced"** → **"Environment Variables"**:
   - Add `NODE_ENV` = `production`
   - Add `NEXT_PUBLIC_API_URL` = (paste your backend URL from above)
5. Click **"Create Web Service"**
6. **Wait for deployment**
7. **Copy your frontend URL** (e.g., `https://hashai-frontend.onrender.com`)

### Update Backend CORS

1. Go back to your backend service in Render
2. Go to **"Environment"** tab
3. Update `ALLOWED_ORIGINS` with your frontend URL (e.g., `https://hashai-frontend.onrender.com`)
4. Save (Render will auto-redeploy)

## ✅ Done!

Your project is now live! Share your frontend URL with anyone:
- Example: `https://hashai-frontend.onrender.com`

---

## Alternative: DigitalOcean App Platform

1. Go to https://digitalocean.com → **App Platform**
2. Click **"Create App"**
3. Connect GitHub repository
4. DigitalOcean will auto-detect `docker-compose.yml`
5. Add environment variables
6. Deploy!

---

## Generate Secret Key

Run this in your terminal:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Or use: https://randomkeygen.com/

---

## Troubleshooting

- **Build fails?** Check build logs in Render dashboard
- **CORS errors?** Make sure `ALLOWED_ORIGINS` matches your frontend URL exactly
- **Can't access?** Wait a few minutes for services to start (free tier may take time)

---

**Need more help?** See [CLOUD_DEPLOY.md](./CLOUD_DEPLOY.md) for detailed instructions.

