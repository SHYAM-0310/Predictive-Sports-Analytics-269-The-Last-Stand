# CricketSense Deployment Guide

## 🚀 Quick Start (Local Development)

### Prerequisites
- Node.js 18+
- Python 3.9+
- Docker & Docker Compose (optional)

### 1. Clone Repository
```bash
git clone <repository-url>
cd CricketSense
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Generate training data and train models
cd ../ml
python scripts/generate_data.py
python scripts/train_models.py

# Start backend
cd ../backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 4. Access Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 🐳 Docker Deployment

### Local Docker Setup
```bash
# Build and start all services
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Docker Setup
```bash
# Build production images
docker-compose -f docker-compose.prod.yml build

# Deploy with production config
docker-compose -f docker-compose.prod.yml up -d
```

---

## ☁️ Cloud Deployment Options

### 1. AWS Deployment

#### AWS ECS (Recommended)
```bash
# Install AWS CLI and configure credentials
aws configure

# Create ECS cluster
aws ecs create-cluster --cluster-name cricketsense

# Build and push images to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Tag and push images
docker tag cricketsense-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/cricketsense-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/cricketsense-backend:latest

# Deploy using ECS task definitions (see aws/ directory)
aws ecs create-service --cluster cricketsense --service-name cricketsense-backend --task-definition cricketsense-backend:1 --desired-count 2
```

#### AWS Lambda (Serverless)
```bash
# Package ML models for Lambda
cd ml
zip -r models.zip models/

# Deploy using SAM or Serverless Framework
sam build
sam deploy --guided
```

### 2. Railway Deployment
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### 3. Render Deployment
```bash
# Connect GitHub repository to Render
# Configure build and start commands:
# Backend: pip install -r requirements.txt && uvicorn main:app --host 0.0.0.0 --port $PORT
# Frontend: npm install && npm run build && npm install -g serve && serve -s build -l $PORT
```

### 4. Vercel Deployment (Frontend Only)
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy frontend
cd frontend
vercel --prod
```

---

## 🔧 Environment Configuration

### Backend Environment Variables
```bash
# .env file for backend
PROJECT_NAME=CricketSense
VERSION=1.0.0
API_V1_STR=/api/v1
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ML Model paths
WIN_PROB_MODEL_PATH=../ml/models/win_probability_model.pkl
MOMENTUM_MODEL_PATH=../ml/models/momentum_model.pkl
PARTNERSHIP_MODEL_PATH=../ml/models/partnership_model.pkl

# Database (optional)
DATABASE_URL=postgresql://user:password@localhost/cricketsense

# Redis (optional)
REDIS_URL=redis://localhost:6379
```

### Frontend Environment Variables
```bash
# .env file for frontend
REACT_APP_API_URL=http://localhost:8000/api/v1
REACT_APP_ENVIRONMENT=production
GENERATE_SOURCEMAP=false
```

---

## 📊 Monitoring & Logging

### Health Checks
- Backend: `GET /health`
- Frontend: `GET /`
- Models: `GET /api/v1/predict/models/status`

### Logging Configuration
```python
# backend/app/core/logging.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### Metrics Collection
```bash
# Add Prometheus metrics endpoint
pip install prometheus-client

# Grafana dashboard configuration
# See monitoring/ directory for configs
```

---

## 🔒 Security Configuration

### SSL/TLS Setup
```nginx
# nginx/ssl.conf
server {
    listen 443 ssl;
    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    
    location / {
        proxy_pass http://frontend:3000;
    }
    
    location /api/ {
        proxy_pass http://backend:8000/api/;
    }
}
```

### API Security
```python
# Enable CORS, rate limiting, and authentication
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 🧪 Testing & Quality Assurance

### Backend Testing
```bash
cd backend
pytest tests/ -v --coverage
```

### Frontend Testing
```bash
cd frontend
npm test -- --coverage --watchAll=false
```

### Load Testing
```bash
# Install k6
brew install k6  # macOS
# or download from k6.io

# Run load tests
k6 run performance-tests/load-test.js
```

### Performance Testing
```javascript
// performance-tests/load-test.js
import http from 'k6/http';
import { check } from 'k6';

export let options = {
  stages: [
    { duration: '2m', target: 100 },
    { duration: '5m', target: 100 },
    { duration: '2m', target: 200 },
    { duration: '5m', target: 200 },
    { duration: '2m', target: 0 },
  ],
};

export default function () {
  let response = http.post('http://localhost:8000/api/v1/predict/win', {
    matchInput: {
      currentScore: 150,
      wicketsLost: 3,
      oversCompleted: 25,
      inningsType: 'first',
      battingTeam: 'Team A',
      bowlingTeam: 'Team B',
      matchPhase: 'middle_overs'
    },
    currentBatsmen: ['Player 1', 'Player 2'],
    currentBowler: 'Bowler 1',
    runRate: 6.0
  });
  
  check(response, {
    'status is 200': (r) => r.status === 200,
    'response time < 500ms': (r) => r.timings.duration < 500,
  });
}
```

---

## 📈 Scaling Considerations

### Horizontal Scaling
```yaml
# kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cricketsense-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cricketsense-backend
  template:
    metadata:
      labels:
        app: cricketsense-backend
    spec:
      containers:
      - name: backend
        image: cricketsense-backend:latest
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
```

### Database Scaling
```bash
# PostgreSQL with read replicas
# Redis cluster for caching
# MongoDB for analytics data
```

### CDN Configuration
```bash
# CloudFront distribution for static assets
# S3 bucket for model storage
# ElastiCache for Redis
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow
The project includes a comprehensive CI/CD pipeline in `.github/workflows/deploy.yml` that:

1. **Tests** - Runs backend and frontend tests
2. **Security** - Scans for vulnerabilities
3. **Build** - Creates Docker images
4. **Deploy** - Pushes to production

### Manual Deployment Steps
```bash
# 1. Test locally
docker-compose up --build

# 2. Run tests
npm test
pytest

# 3. Build production images
docker build -t cricketsense-backend:latest backend/
docker build -t cricketsense-frontend:latest frontend/

# 4. Push to registry
docker push your-registry/cricketsense-backend:latest
docker push your-registry/cricketsense-frontend:latest

# 5. Deploy to production
kubectl apply -f kubernetes/
```

---

## 🆘 Troubleshooting

### Common Issues

#### Backend Won't Start
```bash
# Check Python version
python --version  # Should be 3.9+

# Install dependencies
pip install -r requirements.txt

# Check model files exist
ls -la ml/models/

# Generate models if missing
cd ml && python scripts/train_models.py
```

#### Frontend Build Fails
```bash
# Clear cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version  # Should be 18+
```

#### Docker Issues
```bash
# Clean Docker system
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache

# Check logs
docker-compose logs backend
docker-compose logs frontend
```

#### API Connection Issues
```bash
# Check backend is running
curl http://localhost:8000/health

# Check CORS settings
# Verify API_URL in frontend .env

# Check firewall/network settings
```

### Performance Issues
```bash
# Monitor resource usage
docker stats

# Check API response times
curl -w "@curl-format.txt" -o /dev/null -s http://localhost:8000/api/v1/predict/win

# Profile Python code
pip install py-spy
py-spy top --pid <backend-pid>
```

---

## 📞 Support

For deployment issues:
1. Check logs: `docker-compose logs`
2. Verify environment variables
3. Test API endpoints manually
4. Check resource requirements
5. Review security settings

For production deployment assistance, refer to the cloud provider documentation or contact the development team.