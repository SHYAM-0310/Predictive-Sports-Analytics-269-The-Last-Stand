#!/usr/bin/env python3
"""
CricketSense Quick Start Script
Run this to start the entire application
"""

import subprocess
import sys
import os
import time
import threading
from pathlib import Path

def run_command(cmd, cwd=None, shell=True):
    """Run a command and return the process"""
    return subprocess.Popen(cmd, cwd=cwd, shell=shell)

def setup_backend():
    """Setup and start backend"""
    print("🔧 Setting up backend...")
    
    # Generate data and train models
    ml_dir = Path("ml")
    if not (ml_dir / "data" / "ball_by_ball.csv").exists():
        print("📊 Generating training data...")
        subprocess.run([sys.executable, "scripts/generate_data.py"], cwd=ml_dir)
    
    if not (ml_dir / "models" / "win_probability_model.pkl").exists():
        print("🤖 Training ML models...")
        subprocess.run([sys.executable, "scripts/train_models.py"], cwd=ml_dir)
    
    # Start backend
    print("🚀 Starting backend server...")
    backend_process = run_command([
        sys.executable, "-m", "uvicorn", "main:app", 
        "--reload", "--host", "0.0.0.0", "--port", "8000"
    ], cwd="backend")
    
    return backend_process

def setup_frontend():
    """Setup and start frontend"""
    print("📱 Setting up frontend...")
    
    frontend_dir = Path("frontend")
    
    # Install dependencies if needed
    if not (frontend_dir / "node_modules").exists():
        print("📦 Installing frontend dependencies...")
        subprocess.run(["npm", "install"], cwd=frontend_dir)
    
    # Start frontend
    print("🎨 Starting frontend server...")
    frontend_process = run_command(["npm", "start"], cwd=frontend_dir)
    
    return frontend_process

def main():
    print("🏏 CricketSense - AI Cricket Analytics Platform")
    print("=" * 50)
    
    try:
        # Start backend in a separate thread
        backend_thread = threading.Thread(target=setup_backend)
        backend_thread.daemon = True
        backend_thread.start()
        
        # Wait a bit for backend to start
        time.sleep(5)
        
        # Start frontend
        frontend_process = setup_frontend()
        
        print("\n✅ CricketSense is starting up!")
        print("📱 Frontend: http://localhost:3000")
        print("🔧 Backend: http://localhost:8000")
        print("📚 API Docs: http://localhost:8000/docs")
        print("\nPress Ctrl+C to stop all services")
        
        # Wait for frontend process
        frontend_process.wait()
        
    except KeyboardInterrupt:
        print("\n🛑 Shutting down CricketSense...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()