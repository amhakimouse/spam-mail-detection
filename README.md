# SpamGuard AI - Professional Spam Mail Detection

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![TailwindCSS](https://img.shields.io/badge/tailwindcss-%2338B2AC.svg?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)

A production-grade, portfolio-ready web application that uses Machine Learning to detect spam messages. Refactored from a Google Colab notebook into a modern full-stack application with a premium Glassmorphism UI.

## 🚀 Features
- **AI-Powered Detection**: Uses a Logistic Regression model with TF-IDF vectorization.
- **Glassmorphism UI**: A sleek, modern dark-mode interface built with React and Tailwind CSS.
- **Production Architecture**: Modular backend with FastAPI, Pydantic validation, and structured logging.
- **Containerized**: Fully Dockerized for consistent deployment across environments.
- **High Performance**: Optimized inference with serialized model artifacts.

## 🏗️ Architecture

```mermaid
graph TD
    User((User)) -->|Input Message| Frontend[React Glassmorphism UI]
    Frontend -->|POST /api/v1/predict| Backend[FastAPI Service]
    Backend -->|Preprocess| DataProcessor[Data Processor]
    DataProcessor -->|Transform| Vectorizer[TF-IDF Vectorizer]
    Vectorizer -->|Features| Model[Logistic Regression Model]
    Model -->|Prediction| Backend
    Backend -->|JSON Response| Frontend
    Frontend -->|Display Result| User
```

## 🛠️ Tech Stack
- **Backend**: Python, FastAPI, Scikit-learn, Pandas, Joblib.
- **Frontend**: React (TypeScript), Tailwind CSS, Framer Motion, Lucide React.
- **DevOps**: Docker, Docker Compose.

## 📦 Getting Started

### Prerequisites
- Docker & Docker Compose

### Quick Start (With Docker)
1. Clone the repository:
   ```bash
   git clone https://github.com/amhakimouse/spam-mail-prediction.git
   cd spam-mail-prediction
   ```

2. Start the application:
   ```bash
   docker compose up --build
   ```

3. Access the app:
   - **Frontend**: [http://localhost:3000](http://localhost:3000)
   - **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Manual Setup (Without Docker)
*Note: Ensure you have Python 3.11+ and Node.js 20+ installed.*

**Backend:**
```bash
cd backend
pip install -r requirements.txt
python scripts/train_model.py
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 🧪 Testing
As requested, all tests should be run after the app is dockerized to ensure a clean environment.

### Run Backend Tests (Containerized)
```bash
docker compose run backend pytest tests/backend
```

## 📝 Debugging & Notes
- **Missing Models**: If you run without Docker, you must execute `backend/scripts/train_model.py` first to generate `model.joblib` and `vectorizer.joblib`.
- **API URL**: If running on a different port or server, update `VITE_API_URL` in the `.env` file.

---
Created by [Hakim](https://github.com/amhakimouse) <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="20" height="20" />
