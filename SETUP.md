# 🏏 CricketSense Setup Guide

## Quick Start (5 Minutes)

### 1. Prerequisites Check
```bash
# Check Node.js version (required: 18+)
node --version

# Check Python version (required: 3.9+)
python --version

# Check Docker (optional but recommended)
docker --version
docker-compose --version
```

### 2. Clone and Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd CricketSense

# Make setup script executable (Linux/Mac)
chmod +x setup.sh

# Run automated setup
./setup.sh
```

### 3. Manual Setup (if automated setup fails)

#### Backend Setup
```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Generate sample data and train models
cd ../ml
python scripts/generate_data.py
python scripts/train_models.py

# Start backend server
cd ../backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
# Open new terminal
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 4. Verify Installation
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

---

## 🐳 Docker Setup (Recommended)

### One-Command Setup
```bash
# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Individual Service Setup
```bash
# Backend only
docker-compose up backend

# Frontend only
docker-compose up frontend

# ML training only
docker-compose up ml-trainer
```

---

## 📁 Project Structure Overview

```
CricketSense/
├── 📱 frontend/          # React TypeScript Frontend
│   ├── src/
│   │   ├── components/   # UI Components
│   │   ├── pages/        # Page Components  
│   │   ├── store/        # Zustand State Management
│   │   ├── services/     # API Services
│   │   └── types/        # TypeScript Types
│   ├── package.json
│   └── Dockerfile
│
├── 🔧 backend/           # FastAPI Python Backend
│   ├── app/
│   │   ├── api/          # API Routes
│   │   ├── core/         # Configuration
│   │   ├── models/       # Pydantic Models
│   │   ├── services/     # Business Logic
│   │   └── ml/           # ML Integration
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── 🤖 ml/               # Machine Learning
│   ├── models/          # Trained Models (.pkl files)
│   ├── data/            # Training Data (.csv files)
│   ├── scripts/         # Training Scripts
│   │   ├── generate_data.py
│   │   └── train_models.py
│   └── notebooks/       # Jupyter Notebooks
│
├── 🐳 Docker Files
│   ├── docker-compose.yml
│   └── Dockerfile.*
│
├── 🚀 CI/CD
│   └── .github/workflows/deploy.yml
│
└── 📚 Documentation
    ├── README.md
    ├── SETUP.md
    ├── DEPLOYMENT.md
    └── API.md
```

---

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```bash
# Create backend/.env file
PROJECT_NAME=CricketSense
VERSION=1.0.0
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ML Model Paths
WIN_PROB_MODEL_PATH=../ml/models/win_probability_model.pkl
MOMENTUM_MODEL_PATH=../ml/models/momentum_model.pkl
PARTNERSHIP_MODEL_PATH=../ml/models/partnership_model.pkl

# Optional: Database
DATABASE_URL=sqlite:///./cricket.db

# Optional: Redis Cache
REDIS_URL=redis://localhost:6379
```

#### Frontend (.env)
```bash
# Create frontend/.env file
REACT_APP_API_URL=http://localhost:8000/api/v1
REACT_APP_ENVIRONMENT=development
GENERATE_SOURCEMAP=true
```

### Tailwind CSS Setup
```bash
cd frontend

# Install Tailwind CSS (already included in package.json)
npm install -D tailwindcss postcss autoprefixer

# Generate Tailwind config (already exists)
npx tailwindcss init -p
```

---

## 🧪 Testing Setup

### Backend Testing
```bash
cd backend

# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

### Frontend Testing
```bash
cd frontend

# Run tests
npm test

# Run tests with coverage
npm test -- --coverage --watchAll=false

# Run specific test file
npm test -- --testPathPattern=components
```

### End-to-End Testing
```bash
# Install Playwright (optional)
cd frontend
npm install -D @playwright/test

# Run E2E tests
npx playwright test
```

---

## 🔍 Development Tools

### Code Quality Tools

#### Backend (Python)
```bash
# Install development tools
pip install black flake8 mypy isort

# Format code
black .

# Lint code
flake8 .

# Type checking
mypy .

# Sort imports
isort .
```

#### Frontend (TypeScript)
```bash
# Install ESLint and Prettier (already in package.json)
npm install -D eslint prettier @typescript-eslint/parser

# Lint code
npm run lint

# Format code
npm run format

# Type checking
npm run type-check
```

### Database Tools (Optional)
```bash
# Install database tools
pip install alembic sqlalchemy

# Initialize migrations
alembic init migrations

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Run migrations
alembic upgrade head
```

---

## 📊 Monitoring Setup

### Application Monitoring
```bash
# Install monitoring tools
pip install prometheus-client

# Add health check endpoints
# GET /health - Basic health check
# GET /metrics - Prometheus metrics
```

### Log Management
```bash
# Configure structured logging
pip install structlog

# Log files location:
# backend/logs/app.log
# frontend/build/static/js/*.map
```

---

## 🚨 Troubleshooting

### Common Setup Issues

#### Python Version Issues
```bash
# Install Python 3.9+ using pyenv
curl https://pyenv.run | bash
pyenv install 3.9.16
pyenv global 3.9.16
```

#### Node.js Version Issues
```bash
# Install Node.js 18+ using nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 18
nvm use 18
```

#### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000
lsof -ti:3000 | xargs kill -9

# Or use different ports
uvicorn main:app --port 8001
npm start -- --port 3001
```

#### Docker Issues
```bash
# Clean Docker system
docker system prune -a

# Remove all containers and images
docker rm $(docker ps -aq)
docker rmi $(docker images -q)

# Restart Docker service
sudo systemctl restart docker  # Linux
# or restart Docker Desktop
```

#### ML Model Training Issues
```bash
# Check data generation
cd ml
python scripts/generate_data.py
ls -la data/  # Should see .csv files

# Check model training
python scripts/train_models.py
ls -la models/  # Should see .pkl files

# If training fails, check dependencies
pip install scikit-learn==1.3.2 xgboost==2.0.2
```

#### Frontend Build Issues
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Check for TypeScript errors
npm run type-check

# Build production version
npm run build
```

---

## 🎯 Next Steps

### After Setup
1. **Explore the Dashboard** - Navigate to http://localhost:3000
2. **Test API Endpoints** - Visit http://localhost:8000/docs
3. **Run Sample Predictions** - Use the match input form
4. **Check Logs** - Monitor console output for any issues
5. **Customize Configuration** - Modify .env files as needed

### Development Workflow
1. **Make Changes** - Edit code in your preferred IDE
2. **Test Locally** - Use hot reload for instant feedback
3. **Run Tests** - Ensure all tests pass
4. **Commit Changes** - Use Git for version control
5. **Deploy** - Use Docker or cloud deployment

### Production Deployment
1. **Review Security** - Change default secrets
2. **Configure Environment** - Set production environment variables
3. **Setup Monitoring** - Configure logging and metrics
4. **Deploy Services** - Use Docker Compose or Kubernetes
5. **Test Production** - Verify all functionality works

---

## 📞 Getting Help

### Documentation
- **API Documentation**: http://localhost:8000/docs
- **Component Storybook**: `npm run storybook` (if configured)
- **Code Comments**: Inline documentation in source code

### Debugging
```bash
# Backend debugging
uvicorn main:app --reload --log-level debug

# Frontend debugging
npm start  # Check browser console

# Docker debugging
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Performance Monitoring
```bash
# Check API response times
curl -w "@curl-format.txt" -o /dev/null -s http://localhost:8000/health

# Monitor resource usage
docker stats

# Profile Python code
pip install py-spy
py-spy top --pid $(pgrep -f uvicorn)
```

---

## ✅ Setup Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] Docker & Docker Compose installed (optional)
- [ ] Backend dependencies installed
- [ ] Frontend dependencies installed
- [ ] ML models trained successfully
- [ ] Backend server running on port 8000
- [ ] Frontend server running on port 3000
- [ ] API health check returns 200 OK
- [ ] Frontend loads without errors
- [ ] Sample prediction works
- [ ] Tests pass (backend and frontend)
- [ ] Docker setup works (if using Docker)

**🎉 Congratulations! CricketSense is now ready for development and testing.**