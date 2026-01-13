# CricketSense Project Structure

```
CricketSense/
├── frontend/                    # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── components/         # UI Components
│   │   │   ├── Dashboard/
│   │   │   ├── Charts/
│   │   │   ├── Forms/
│   │   │   └── Layout/
│   │   ├── pages/             # Page Components
│   │   ├── store/             # Zustand Store
│   │   ├── services/          # API Services
│   │   ├── utils/             # Utilities
│   │   └── types/             # TypeScript Types
│   ├── package.json
│   └── tailwind.config.js
│
├── backend/                     # FastAPI Backend
│   ├── app/
│   │   ├── api/               # API Routes
│   │   │   ├── endpoints/
│   │   │   └── deps.py
│   │   ├── core/              # Core Configuration
│   │   ├── models/            # Pydantic Models
│   │   ├── services/          # Business Logic
│   │   └── ml/                # ML Integration
│   ├── main.py
│   └── requirements.txt
│
├── ml/                          # Machine Learning
│   ├── models/                # Trained Models
│   ├── data/                  # Datasets
│   ├── notebooks/             # Jupyter Notebooks
│   ├── scripts/               # Training Scripts
│   │   ├── train_win_prob.py
│   │   ├── train_momentum.py
│   │   └── generate_data.py
│   └── utils/                 # ML Utilities
│
├── data/                        # Sample Data
│   ├── matches.csv
│   ├── players.csv
│   └── ball_by_ball.csv
│
├── docker/                      # Docker Configuration
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   └── docker-compose.yml
│
├── .github/                     # CI/CD
│   └── workflows/
│       └── deploy.yml
│
├── docs/                        # Documentation
│   ├── api.md
│   ├── architecture.md
│   └── deployment.md
│
└── README.md
```