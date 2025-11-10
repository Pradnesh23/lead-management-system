# Deployment Guide

This guide will help you deploy your HashAi Lead Management System to production.

> **💡 Docker Option Available**: If you prefer Docker deployment, see [DOCKER_DEPLOYMENT.md](./DOCKER_DEPLOYMENT.md) for containerized deployment instructions.

## Architecture Overview

- **Frontend**: Next.js application (deploy to Netlify, Cloudflare Pages, or similar)
- **Backend**: Flask API (deploy to Render, Heroku, or similar)

## Prerequisites

1. GitHub account (recommended for easy deployment)
2. Accounts on hosting platforms:
   - Frontend: [Netlify](https://netlify.com) or [Cloudflare Pages](https://pages.cloudflare.com)
   - Backend: [Render](https://render.com) or [Heroku](https://heroku.com)

## Step 1: Deploy Backend (Flask API)

### Deploy to Render

1. **Sign up for Render**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the `backend` folder as the root directory

3. **Configure Settings**
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Environment**: Python 3

4. **Add Environment Variables**
   - Add the same environment variables as Railway:
     ```
     FLASK_ENV=production
     PORT=5000
     SECRET_KEY=<generate-a-strong-secret-key>
     ALLOWED_ORIGINS=<your-frontend-url>
     ```

5. **Deploy**
   - Click "Create Web Service"
   - Note your backend URL (e.g., `https://your-backend.onrender.com`)

## Step 2: Deploy Frontend (Next.js)

### Deploy to Netlify

1. **Sign up for Netlify**
   - Go to [netlify.com](https://netlify.com)
   - Sign up with GitHub

2. **Import Your Project**
   - Click "Add new site" → "Import an existing project"
   - Connect your GitHub repository
   - Select your repository

3. **Configure Build Settings**
   - **Base directory**: `frontend`
   - **Build command**: `npm run build`
   - **Publish directory**: `frontend/.next`

4. **Add Environment Variables**
   - Go to Site settings → Environment variables
   - Add the following environment variable:
     ```
     NEXT_PUBLIC_API_URL=<your-backend-url>
     ```
   - Replace `<your-backend-url>` with your deployed backend URL from Step 1
   - Example: `https://your-backend.onrender.com`

5. **Deploy**
   - Click "Deploy site"
   - Netlify will build and deploy your frontend
   - Note your frontend URL (e.g., `https://your-app.netlify.app`)

6. **Update Backend CORS**
   - Go back to your backend hosting platform
   - Update the `ALLOWED_ORIGINS` environment variable to include your Netlify URL
   - Example: `https://your-app.netlify.app`
   - Redeploy the backend if needed

## Step 3: Verify Deployment

1. **Test Frontend**
   - Visit your frontend URL
   - Try to sign up or log in
   - Verify that leads can be created, edited, and deleted

2. **Check Backend Logs**
   - Check your backend hosting platform's logs
   - Ensure there are no errors

3. **Test API Connection**
   - Open browser DevTools → Network tab
   - Verify API requests are going to your backend URL
   - Check for CORS errors

## Troubleshooting

### CORS Errors
- Ensure `ALLOWED_ORIGINS` in backend includes your exact frontend URL
- Include protocol (https://) and no trailing slash
- For multiple origins, separate with commas: `https://app1.netlify.app,https://app2.netlify.app`

### Environment Variables Not Working
- Frontend: Ensure variables start with `NEXT_PUBLIC_` to be exposed to the browser
- Backend: Restart/redeploy after adding environment variables
- Check for typos in variable names

### Database Issues
- SQLite database is created automatically on first run
- For production, consider migrating to PostgreSQL (Render supports this)
- Database file persists on the hosting platform's filesystem

### Build Errors
- Check build logs in your hosting platform
- Ensure all dependencies are in `package.json` (frontend) or `requirements.txt` (backend)
- Verify Node.js and Python versions are compatible

## Alternative Hosting Options

### Frontend Alternatives
- **Cloudflare Pages**: Fast global CDN
- **AWS Amplify**: For AWS ecosystem
- **GitHub Pages**: Free static hosting (with limitations)

### Backend Alternatives
- **Heroku**: Traditional PaaS (paid plans available)
- **Fly.io**: Global edge deployment
- **DigitalOcean App Platform**: Simple PaaS
- **AWS Elastic Beanstalk**: For AWS ecosystem

## Production Checklist

- [ ] Backend deployed and accessible
- [ ] Frontend deployed and accessible
- [ ] Environment variables configured correctly
- [ ] CORS configured with production URLs
- [ ] SECRET_KEY is strong and secure
- [ ] Database initialized and working
- [ ] Authentication working
- [ ] API endpoints responding correctly
- [ ] No console errors in browser
- [ ] HTTPS enabled (automatic on most platforms)

## Security Notes

1. **Never commit `.env` files** - They're in `.gitignore`
2. **Use strong SECRET_KEY** - Generate with: `python -c "import secrets; print(secrets.token_hex(32))"`
3. **Update default credentials** - Change the default admin user in production
4. **Consider password hashing** - Current implementation stores plain text (not recommended for production)
5. **Enable HTTPS** - Most platforms do this automatically

## Next Steps

- Set up custom domain (optional)
- Configure database backups
- Set up monitoring and error tracking
- Implement password hashing (bcrypt)
- Add rate limiting to API
- Set up CI/CD pipeline

## Support

If you encounter issues:
1. Check hosting platform documentation
2. Review build logs
3. Check browser console for errors
4. Verify environment variables are set correctly

