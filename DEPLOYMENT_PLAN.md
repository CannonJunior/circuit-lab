# Circuit Lab Study Guide - Deployment Plan

## Overview

This plan outlines how to deploy Circuit Lab Study Guide as a web application accessible to external users. We'll cover multiple hosting options with their trade-offs.

---

## Recommended Platform: Render (Free Tier)

Render offers the best balance of simplicity, features, and free tier for educational applications.

### Why Render?
- Free tier available (with limitations)
- Native Python/FastAPI support
- Automatic HTTPS certificates
- Git-based deployments
- Persistent disk storage option (paid)
- Managed PostgreSQL available

### Free Tier Limitations
- Services sleep after 15 minutes of inactivity
- First request after sleep takes ~50 seconds
- 750 hours/month of free usage
- SQLite data may not persist across deployments without persistent disk

---

## Pre-Deployment Tasks

### 1. Database Decision

**Option A: Keep SQLite (Simple, but limited)**
- Works for demo/educational purposes
- Data resets on each deployment (free tier)
- Requires persistent disk ($7/month) for data persistence

**Option B: Migrate to PostgreSQL (Recommended for production)**
- Data persists across deployments
- Free tier: 1GB storage, expires after 90 days
- Better for multiple concurrent users

### 2. Required Files (Already Created)

#### `requirements.txt`
```
fastapi>=0.115.0
uvicorn[standard]>=0.32.0
sqlalchemy>=2.0.36
pydantic[email]>=2.10.0
pydantic-settings>=2.6.0
python-dotenv>=1.0.1
passlib[bcrypt]>=1.7.4
python-jose[cryptography]>=3.3.0
python-multipart>=0.0.12
pyyaml>=6.0.2
gunicorn>=21.0.0
```

#### `Procfile`
```
web: gunicorn backend.server:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT
```

#### `render.yaml`
```yaml
services:
  - type: web
    name: circuit-lab-academy
    runtime: python
    buildCommand: pip install -r requirements.txt && python -c "from backend.database.seed_data import seed_database; seed_database()"
    startCommand: gunicorn backend.server:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT
    envVars:
      - key: PYTHON_VERSION
        value: "3.11"
      - key: DEBUG
        value: "false"
      - key: SECRET_KEY
        generateValue: true
      - key: DATABASE_URL
        value: "sqlite:///data/circuit_lab.db"
      - key: ALLOWED_ORIGINS
        value: "https://circuit-lab-academy.onrender.com"
```

#### `runtime.txt`
```
python-3.11.7
```

---

## Deployment Steps for Render

### Step 1: Prepare Repository

1. Push code to GitHub:
```bash
git init
git add .
git commit -m "Initial commit for deployment"
git remote add origin https://github.com/YOUR_USERNAME/circuit-lab.git
git push -u origin main
```

### Step 2: Create Render Account

1. Go to [render.com](https://render.com)
2. Sign up with GitHub account
3. Authorize Render to access your repositories

### Step 3: Deploy Web Service

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: circuit-lab-academy
   - **Region**: Choose closest to your users
   - **Branch**: main
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt && python -c "from backend.database.seed_data import seed_database; seed_database()"`
   - **Start Command**: `gunicorn backend.server:app -w 2 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`
4. Add Environment Variables:
   - `DEBUG=false`
   - `SECRET_KEY` (generate a secure random string)
5. Click "Create Web Service"

### Step 4: Wait for Deployment

- Render will build and deploy automatically
- Access your app at: `https://circuit-lab-academy.onrender.com`

---

## Alternative Platforms

### Railway ($5/month credit)

**Pros:**
- Very simple deployment
- Great UI and developer experience
- $5 free credit monthly

**Cons:**
- Requires credit card
- App stops when credit exhausted

**Deploy Command:**
```bash
railway login
railway init
railway up
```

### Fly.io (Pay-as-you-go)

**Pros:**
- Global edge deployment
- Persistent volumes available
- More control over infrastructure

**Cons:**
- Steeper learning curve
- CLI-focused workflow

**Deploy Command:**
```bash
fly launch
fly deploy
```

### PythonAnywhere (Free tier available)

**Pros:**
- Specifically designed for Python
- Free tier with limitations
- Web-based IDE

**Cons:**
- More limited than other options
- Older interface

---

## PostgreSQL Migration (Optional but Recommended)

If using Render's PostgreSQL:

### 1. Create PostgreSQL Database on Render

1. Click "New +" → "PostgreSQL"
2. Name: `circuit-lab-db`
3. Choose Free tier
4. Copy the Internal Database URL

### 2. Update Environment Variables

Add to your web service:
- `DATABASE_URL`: (paste the internal URL from PostgreSQL)

### 3. Update SQLAlchemy Connection

Update `backend/database/db.py` to handle PostgreSQL:

```python
# Handle PostgreSQL URL format from Render
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
```

---

## Security Checklist

Before deploying:

- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Set `DEBUG=false` in production
- [ ] Update CORS origins to include only your domain
- [ ] Remove default test user password or disable test user
- [ ] Enable HTTPS (automatic on Render)
- [ ] Review environment variables for sensitive data

---

## Post-Deployment Tasks

1. **Test the deployed application**
   - Visit `https://circuit-lab-academy.onrender.com`
   - Test all functionality
   - Check API docs at `/docs`

2. **Set up monitoring**
   - Render provides basic metrics
   - Check logs for errors

3. **Share with users**
   - Distribute the URL to students
   - Consider custom domain ($7/month on Render)

---

## Cost Summary

| Platform | Free Tier | Paid Tier |
|----------|-----------|-----------|
| **Render** | 750 hrs/month, sleeps after 15min | $7/month (always on) |
| **Railway** | $5 credit/month | Pay as you go |
| **Fly.io** | Limited free resources | Pay as you go |
| **PythonAnywhere** | Limited CPU, bandwidth | $5+/month |

---

## Quick Start Checklist

1. [x] Create `requirements.txt`
2. [x] Create `Procfile`
3. [x] Create `render.yaml`
4. [x] Create `runtime.txt`
5. [x] Update CORS settings
6. [ ] Push to GitHub
7. [ ] Create Render account
8. [ ] Deploy web service
9. [ ] Test deployed application
10. [ ] Share URL with users

---

## Support Resources

- [Render FastAPI Deployment Guide](https://render.com/articles/fastapi-deployment-options)
- [FastAPI Official Deployment Docs](https://fastapi.tiangolo.com/deployment/)
- [Railway FastAPI Guide](https://docs.railway.com/guides/fastapi)

---

*Deployment Plan Created: 2026-01-28*
