# ADI Backend Deployment Guide

This guide will help you deploy your ADI backend to Render.com

## Prerequisites

1. A Render account (sign up at https://render.com)
2. Your backend code with all dependencies
3. An OpenRouter API key

## Step 1: Prepare Your Code

1. Make sure you have:
   - `requirements.txt` with all dependencies
   - `render.yaml` configuration file
   - Your backend code in the `app/` directory
   - `app_flask.py` (Flask version for compatibility)

## Step 2: Create a New Web Service on Render

1. Go to https://dashboard.render.com
2. Click "New" → "Web Service"
3. Connect your GitHub repository (or push your code to GitHub first)
4. Render will automatically detect your `render.yaml` file

## Step 3: Configure Environment Variables

In the Render dashboard, set these environment variables:

- `OPENROUTER_API_KEY`: Your OpenRouter API key
- `PYTHON_VERSION`: 3.11.0

## Step 4: Deploy

1. Click "Create Web Service"
2. Render will automatically build and deploy your backend
3. Wait for the deployment to complete (usually 2-3 minutes)

## Step 5: Update Your Android App

Once deployed, update your Android app with the new backend URL:

1. Open `SettingsActivity.kt` in your Android project
2. Replace the IP address with your Render URL (e.g., `https://your-app-name.onrender.com`)
3. Rebuild and reinstall your Android app

## Step 6: Test

Test the connection by:
1. Opening your app
2. Sending a message
3. Verifying you get responses from the AI

## Troubleshooting

- If deployment fails, check the Render logs
- Make sure your OPENROUTER_API_KEY is valid
- Ensure CORS is properly configured in your backend
- Check that all dependencies are listed in requirements.txt

## Your Render Configuration

Your `render.yaml` file should look like this:

```yaml
services:
  - type: web
    name: adi-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python app_flask.py
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: OPENROUTER_API_KEY
        sync: false
    healthCheckPath: /
    autoDeploy: true
```

## Important Notes

- We use Flask instead of FastAPI to avoid Python 3.14 compatibility issues
- The Flask version provides the same functionality with better compatibility
- CORS is automatically enabled for all origins in the Flask version