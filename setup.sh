#!/bin/bash

# CricketSense Automated Setup Script
# This script sets up the entire CricketSense project automatically

set -e  # Exit on any error

echo "🏏 CricketSense - AI Cricket Analytics Platform"
echo "=============================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
check_prerequisites() {
    print_status "Checking prerequisites..."
    
    # Check Python
    if command_exists python3; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "Python $PYTHON_VERSION found"
    else
        print_error "Python 3.9+ is required but not found"
        exit 1
    fi
    
    # Check Node.js
    if command_exists node; then
        NODE_VERSION=$(node --version)
        print_success "Node.js $NODE_VERSION found"
    else
        print_error "Node.js 18+ is required but not found"
        exit 1
    fi
    
    # Check npm
    if command_exists npm; then
        NPM_VERSION=$(npm --version)
        print_success "npm $NPM_VERSION found"
    else
        print_error "npm is required but not found"
        exit 1
    fi
    
    # Check pip
    if command_exists pip3; then
        print_success "pip3 found"
    else
        print_error "pip3 is required but not found"
        exit 1
    fi
    
    # Check Docker (optional)
    if command_exists docker; then
        DOCKER_VERSION=$(docker --version | cut -d' ' -f3 | cut -d',' -f1)
        print_success "Docker $DOCKER_VERSION found"
        DOCKER_AVAILABLE=true
    else
        print_warning "Docker not found - manual setup will be used"
        DOCKER_AVAILABLE=false
    fi
    
    echo ""
}

# Setup backend
setup_backend() {
    print_status "Setting up backend..."
    
    cd backend
    
    # Create virtual environment
    if [ ! -d "venv" ]; then
        print_status "Creating Python virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment
    print_status "Activating virtual environment..."
    source venv/bin/activate
    
    # Install dependencies
    print_status "Installing Python dependencies..."
    pip install -r requirements.txt
    
    print_success "Backend setup completed"
    cd ..
}

# Setup ML models
setup_ml() {
    print_status "Setting up ML models..."
    
    cd ml
    
    # Generate sample data
    print_status "Generating sample cricket data..."
    python scripts/generate_data.py
    
    # Train models
    print_status "Training ML models (this may take a few minutes)..."
    python scripts/train_models.py
    
    print_success "ML models setup completed"
    cd ..
}

# Setup frontend
setup_frontend() {
    print_status "Setting up frontend..."
    
    cd frontend
    
    # Install dependencies
    print_status "Installing Node.js dependencies..."
    npm install
    
    # Create environment file
    if [ ! -f ".env" ]; then
        print_status "Creating frontend environment file..."
        cat > .env << EOF
REACT_APP_API_URL=http://localhost:8000/api/v1
REACT_APP_ENVIRONMENT=development
GENERATE_SOURCEMAP=true
EOF
    fi
    
    print_success "Frontend setup completed"
    cd ..
}

# Setup backend environment
setup_backend_env() {
    print_status "Setting up backend environment..."
    
    cd backend
    
    # Create environment file
    if [ ! -f ".env" ]; then
        print_status "Creating backend environment file..."
        cat > .env << EOF
PROJECT_NAME=CricketSense
VERSION=1.0.0
SECRET_KEY=dev-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ML Model Paths
WIN_PROB_MODEL_PATH=../ml/models/win_probability_model.pkl
MOMENTUM_MODEL_PATH=../ml/models/momentum_model.pkl
PARTNERSHIP_MODEL_PATH=../ml/models/partnership_model.pkl

# Optional: Database
DATABASE_URL=sqlite:///./cricket.db
EOF
    fi
    
    cd ..
}

# Docker setup
setup_docker() {
    if [ "$DOCKER_AVAILABLE" = true ]; then
        print_status "Setting up Docker environment..."
        
        # Build and start services
        print_status "Building Docker images..."
        docker-compose build
        
        print_success "Docker setup completed"
        print_status "To start with Docker: docker-compose up -d"
    fi
}

# Start services
start_services() {
    print_status "Starting services..."
    
    # Start backend
    print_status "Starting backend server..."
    cd backend
    source venv/bin/activate
    nohup uvicorn main:app --reload --host 0.0.0.0 --port 8000 > ../backend.log 2>&1 &
    BACKEND_PID=$!
    echo $BACKEND_PID > ../backend.pid
    cd ..
    
    # Wait for backend to start
    sleep 5
    
    # Start frontend
    print_status "Starting frontend server..."
    cd frontend
    nohup npm start > ../frontend.log 2>&1 &
    FRONTEND_PID=$!
    echo $FRONTEND_PID > ../frontend.pid
    cd ..
    
    # Wait for services to start
    sleep 10
    
    print_success "Services started successfully"
}

# Verify setup
verify_setup() {
    print_status "Verifying setup..."
    
    # Check backend health
    if curl -f http://localhost:8000/health >/dev/null 2>&1; then
        print_success "Backend is running and healthy"
    else
        print_warning "Backend health check failed - check backend.log"
    fi
    
    # Check if frontend is accessible
    if curl -f http://localhost:3000 >/dev/null 2>&1; then
        print_success "Frontend is accessible"
    else
        print_warning "Frontend not accessible yet - may still be starting"
    fi
    
    # Check ML models
    if [ -f "ml/models/win_probability_model.pkl" ]; then
        print_success "ML models are available"
    else
        print_warning "ML models not found - check ml training logs"
    fi
}

# Cleanup function
cleanup() {
    print_status "Cleaning up..."
    
    # Kill background processes if they exist
    if [ -f "backend.pid" ]; then
        kill $(cat backend.pid) 2>/dev/null || true
        rm backend.pid
    fi
    
    if [ -f "frontend.pid" ]; then
        kill $(cat frontend.pid) 2>/dev/null || true
        rm frontend.pid
    fi
}

# Print final instructions
print_instructions() {
    echo ""
    echo "🎉 CricketSense Setup Complete!"
    echo "==============================="
    echo ""
    echo "📱 Frontend: http://localhost:3000"
    echo "🔧 Backend API: http://localhost:8000"
    echo "📚 API Docs: http://localhost:8000/docs"
    echo "❤️  Health Check: http://localhost:8000/health"
    echo ""
    echo "📋 Useful Commands:"
    echo "  Stop services: ./stop.sh (or kill processes manually)"
    echo "  View logs: tail -f backend.log frontend.log"
    echo "  Restart: ./setup.sh"
    echo ""
    echo "🐳 Docker Alternative:"
    echo "  docker-compose up -d --build"
    echo ""
    echo "🔧 Development:"
    echo "  Backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
    echo "  Frontend: cd frontend && npm start"
    echo ""
    print_success "Happy coding! 🚀"
}

# Create stop script
create_stop_script() {
    cat > stop.sh << 'EOF'
#!/bin/bash
echo "Stopping CricketSense services..."

# Kill backend
if [ -f "backend.pid" ]; then
    kill $(cat backend.pid) 2>/dev/null && echo "Backend stopped"
    rm backend.pid
fi

# Kill frontend
if [ -f "frontend.pid" ]; then
    kill $(cat frontend.pid) 2>/dev/null && echo "Frontend stopped"
    rm frontend.pid
fi

echo "All services stopped"
EOF
    chmod +x stop.sh
}

# Main setup function
main() {
    # Handle Ctrl+C
    trap cleanup EXIT
    
    print_status "Starting CricketSense setup..."
    echo ""
    
    # Run setup steps
    check_prerequisites
    setup_backend_env
    setup_backend
    setup_ml
    setup_frontend
    setup_docker
    create_stop_script
    
    # Ask user if they want to start services
    echo ""
    read -p "Do you want to start the services now? (y/n): " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        start_services
        verify_setup
        print_instructions
    else
        print_status "Setup completed. Run './setup.sh start' to start services later."
        echo ""
        echo "Manual start commands:"
        echo "  Backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
        echo "  Frontend: cd frontend && npm start"
        echo "  Docker: docker-compose up -d"
    fi
}

# Handle command line arguments
case "${1:-}" in
    "start")
        start_services
        verify_setup
        print_instructions
        ;;
    "stop")
        cleanup
        ;;
    "verify")
        verify_setup
        ;;
    *)
        main
        ;;
esac