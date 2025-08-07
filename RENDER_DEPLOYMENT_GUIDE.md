# Legal Agent API - Render Deployment Guide

## 🚀 Complete Guide to Deploy on Render

This guide will walk you through deploying your Legal Agent API to Render, a modern cloud platform that makes deployment simple and scalable.

## 📋 Prerequisites

1. **GitHub Account**: Your code should be in a GitHub repository
2. **Render Account**: Sign up at [render.com](https://render.com)
3. **Project Files**: Ensure all required files are in your repository

## 📁 Required Files Checklist

Make sure your project has these files:

- ✅ `main.py` - FastAPI application
- ✅ `requirements.txt` - Python dependencies
- ✅ `render.yaml` - Render configuration (optional but recommended)
- ✅ `Dockerfile` - Container configuration (optional)
- ✅ All agent files (`working_enhanced_agent.py`, `adaptive_legal_agent.py`, etc.)
- ✅ Data files (`crime_data.json`, `constitutional_articles.json`, etc.)

## 🔧 Step 1: Prepare Your Repository

### 1.1 Push to GitHub
```bash
# Initialize git repository (if not already done)
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Legal Agent API ready for deployment"

# Add remote repository (replace with your GitHub repo URL)
git remote add origin https://github.com/yourusername/legal-agent-api.git

# Push to GitHub
git push -u origin main
```

### 1.2 Verify Required Files
Ensure your `requirements.txt` includes all dependencies:
```
fastapi==0.115.2
uvicorn[standard]==0.32.0
pydantic==2.9.2
pandas==2.2.3
numpy>=1.24.3
scikit-learn==1.5.2
spacy>=3.4.0
python-dateutil==2.8.2
requests>=2.32.2
gunicorn==21.2.0
python-multipart==0.0.6
```

## 🌐 Step 2: Deploy on Render

### 2.1 Create Render Account
1. Go to [render.com](https://render.com)
2. Sign up using your GitHub account
3. Authorize Render to access your repositories

### 2.2 Create New Web Service
1. Click **"New +"** button
2. Select **"Web Service"**
3. Connect your GitHub repository
4. Select your Legal Agent repository

### 2.3 Configure Deployment Settings

#### Basic Configuration:
- **Name**: `legal-agent-api` (or your preferred name)
- **Environment**: `Python 3`
- **Region**: Choose closest to your users
- **Branch**: `main`

#### Build & Deploy Settings:
- **Build Command**: 
  ```bash
  pip install --upgrade pip && pip install -r requirements.txt && python -m spacy download en_core_web_sm
  ```
- **Start Command**: 
  ```bash
  uvicorn main:app --host 0.0.0.0 --port $PORT
  ```

#### Advanced Settings:
- **Auto-Deploy**: `Yes` (deploys automatically on git push)
- **Health Check Path**: `/health`

### 2.4 Environment Variables (Optional)
Add these environment variables in Render dashboard:
- `ENVIRONMENT`: `production`
- `LOG_LEVEL`: `INFO`
- `PYTHON_VERSION`: `3.10.0`

### 2.5 Deploy
1. Click **"Create Web Service"**
2. Render will start building and deploying your application
3. Wait for deployment to complete (usually 5-10 minutes)

## 📊 Step 3: Verify Deployment

### 3.1 Check Deployment Status
1. Monitor the deployment logs in Render dashboard
2. Look for successful startup messages
3. Ensure no error messages in logs

### 3.2 Test Your API
Once deployed, your API will be available at:
```
https://your-app-name.onrender.com
```

Test the endpoints:
```bash
# Replace with your actual Render URL
BASE_URL="https://your-app-name.onrender.com"

# Test health endpoint
curl -X GET "$BASE_URL/health"

# Test API info
curl -X GET "$BASE_URL/"

# Test basic query
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{"user_input": "My landlord is not returning deposit", "location": "Mumbai"}'
```

## 🔧 Step 4: Custom Domain (Optional)

### 4.1 Add Custom Domain
1. Go to your service settings in Render
2. Click **"Custom Domains"**
3. Add your domain name
4. Configure DNS records as instructed

### 4.2 SSL Certificate
Render automatically provides SSL certificates for all domains.

## 📈 Step 5: Monitoring and Scaling

### 5.1 Monitor Performance
- Use Render's built-in metrics dashboard
- Monitor response times and error rates
- Check resource usage

### 5.2 Scaling Options
- **Free Tier**: Limited resources, sleeps after inactivity
- **Starter Plan**: $7/month, always-on, more resources
- **Standard Plan**: $25/month, auto-scaling, dedicated resources

### 5.3 Logs and Debugging
Access logs through:
1. Render dashboard → Your service → Logs
2. Real-time log streaming
3. Historical log search

## 🚨 Troubleshooting

### Common Issues and Solutions

#### 1. Build Failures
**Problem**: Dependencies not installing
**Solution**: 
- Check `requirements.txt` syntax
- Ensure all dependencies are available on PyPI
- Add system dependencies if needed

#### 2. Application Won't Start
**Problem**: App crashes on startup
**Solution**:
- Check start command syntax
- Verify port configuration (`$PORT` environment variable)
- Review application logs for errors

#### 3. Import Errors
**Problem**: Module not found errors
**Solution**:
- Ensure all Python files are in repository
- Check file paths and imports
- Verify all dependencies in `requirements.txt`

#### 4. spaCy Model Issues
**Problem**: spaCy model not found
**Solution**:
- Ensure build command includes: `python -m spacy download en_core_web_sm`
- Check spaCy version compatibility

#### 5. Performance Issues
**Problem**: Slow response times
**Solution**:
- Upgrade to paid plan for better resources
- Optimize code for better performance
- Consider caching strategies

## 🔄 Step 6: Continuous Deployment

### 6.1 Automatic Deployments
With auto-deploy enabled:
1. Push changes to your GitHub repository
2. Render automatically detects changes
3. Rebuilds and redeploys your application
4. Zero-downtime deployment

### 6.2 Manual Deployments
To deploy manually:
1. Go to Render dashboard
2. Click **"Manual Deploy"**
3. Select branch to deploy
4. Click **"Deploy"**

## 📚 Additional Resources

### API Documentation
Once deployed, access documentation at:
- **Swagger UI**: `https://your-app-name.onrender.com/docs`
- **ReDoc**: `https://your-app-name.onrender.com/redoc`

### Render Documentation
- [Render Python Guide](https://render.com/docs/deploy-fastapi)
- [Environment Variables](https://render.com/docs/environment-variables)
- [Custom Domains](https://render.com/docs/custom-domains)

### Support
- Render Community: [community.render.com](https://community.render.com)
- Render Documentation: [render.com/docs](https://render.com/docs)

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub repository
- [ ] All required files present
- [ ] Render account created and connected to GitHub
- [ ] Web service created with correct settings
- [ ] Build and start commands configured
- [ ] Environment variables set (if needed)
- [ ] Deployment completed successfully
- [ ] Health check endpoint responding
- [ ] All API endpoints tested
- [ ] Documentation accessible
- [ ] Custom domain configured (optional)
- [ ] Monitoring set up

## 🎉 Success!

Your Legal Agent API is now live and accessible worldwide! 

**Your API URL**: `https://your-app-name.onrender.com`

Share this URL to provide legal assistance to users globally. The API includes:
- ✅ 7 comprehensive endpoints
- ✅ 3 different agent types (Basic, Adaptive, Enhanced)
- ✅ ML-driven legal classification
- ✅ Constitutional backing
- ✅ Feedback learning system
- ✅ Comprehensive error handling
- ✅ Production-ready deployment
