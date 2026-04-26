# 🧠 Student Burnout Prediction & Early Intervention System

An AI-powered full-stack application that predicts student burnout risk using machine learning, provides explainable insights via SHAP, analyzes mood through NLP, detects behavioral anomalies, and delivers personalized intervention recommendations.

![Dashboard Preview](docs/dashboard-preview.png)

---

## 🚀 Features

| Feature | Description |
|---|---|
| **ML Prediction** | Logistic Regression, Random Forest, XGBoost — auto-selects best by F1-score |
| **Explainable AI** | SHAP-based feature importance and per-prediction explanations |
| **NLP Sentiment** | TextBlob mood analysis from free-text student input |
| **Anomaly Detection** | Isolation Forest identifies unusual stress spikes |
| **Time-Series Trends** | Rolling average weekly burnout projection |
| **Recommendations** | Hybrid rule-based + data-driven personalized tips |
| **Feature Engineering** | Burnout Index, Sleep Stability, Workload Pressure, Engagement Score |
| **Interactive Dashboard** | React + Tailwind CSS with Plotly.js charts and glassmorphism UI |

---

## 📁 Project Structure

```
student_burnout_predictor/
├── backend/
│   ├── main.py                      # FastAPI application
│   ├── config.py                    # Configuration & paths
│   ├── requirements.txt             # Python dependencies
│   ├── api/
│   │   ├── schemas.py               # Pydantic request/response models
│   │   └── routes/
│   │       ├── predict.py           # POST /api/predict
│   │       ├── train.py             # POST /api/train
│   │       ├── explain.py           # POST /api/explain
│   │       └── recommend.py         # POST /api/recommend + /api/trend
│   ├── ml/
│   │   ├── data_generator.py        # Synthetic dataset generator
│   │   ├── feature_engineering.py   # Burnout Index, Sleep Stability, etc.
│   │   ├── preprocessing.py         # Imputation, scaling, splitting
│   │   ├── trainer.py               # Model training & comparison
│   │   ├── explainer.py             # SHAP integration
│   │   ├── time_series.py           # Rolling average trends
│   │   ├── nlp_module.py            # Sentiment analysis
│   │   ├── anomaly.py               # Isolation Forest
│   │   └── recommender.py           # Hybrid recommendation engine
│   └── models/                      # Saved model artifacts (.joblib)
├── frontend/
│   ├── src/
│   │   ├── App.jsx                  # Root component
│   │   ├── index.css                # Tailwind + custom styles
│   │   ├── components/
│   │   │   ├── Dashboard.jsx        # Main layout
│   │   │   ├── InputForm.jsx        # Student data input
│   │   │   ├── BurnoutScore.jsx     # Animated gauge
│   │   │   ├── Charts.jsx           # Plotly visualizations
│   │   │   ├── Recommendations.jsx  # Personalized tips
│   │   │   ├── SentimentDisplay.jsx # Mood analysis display
│   │   │   └── Navbar.jsx           # Navigation + status
│   │   └── services/
│   │       └── api.js               # Axios API client
│   └── package.json
├── data/
│   └── synthetic_students.csv       # 2000-record dataset
└── README.md
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 19, Tailwind CSS 3, Plotly.js, Axios, Vite 8 |
| **Backend** | FastAPI, Uvicorn, Pydantic v2 |
| **ML** | Scikit-learn, XGBoost, SHAP |
| **NLP** | TextBlob |
| **Anomaly** | Isolation Forest (scikit-learn) |
| **Data** | Pandas, NumPy, SciPy |

---

## ⚡ Quick Start

### Prerequisites

- **Python 3.10+** — [python.org](https://www.python.org/downloads/)
- **Node.js 18+** — [nodejs.org](https://nodejs.org/)
- **VS Code** (recommended) with extensions: Python, Pylance, ESLint, Prettier

### 1. Clone & Install Backend

```bash
cd student_burnout_predictor/backend
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt')"
```

### 2. Install Frontend

```bash
cd student_burnout_predictor/frontend
npm install
```

### 3. Start Backend (Terminal 1)

```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 4. Start Frontend (Terminal 2)

```bash
cd frontend
npm run dev
```

### 5. Train the Model

Open the app at **http://localhost:5173** and click the **⚡ Train Model** button in the navbar. Or via API:

```bash
curl -X POST http://localhost:8000/api/train -H "Content-Type: application/json" -d "{}"
```

---

## 📡 API Documentation

Interactive Swagger docs available at: **http://localhost:8000/docs**

### Endpoints

#### `POST /api/predict`
Predict burnout risk from student features.

**Request Body:**
```json
{
  "study_hours": 8,
  "sleep_hours": 5,
  "screen_time": 6,
  "assignments_per_week": 7,
  "attendance": 75,
  "cgpa": 7.2,
  "stress_level": 8,
  "physical_activity": 2,
  "social_interaction": 3,
  "mood_text": "I feel exhausted and overwhelmed"
}
```

**Response:**
```json
{
  "burnout_score": 100,
  "risk_level": "HIGH",
  "key_factors": ["burnout_index", "workload_pressure", "engagement_score"],
  "engineered_features": {
    "burnout_index": 6.42,
    "sleep_stability": 0.667,
    "workload_pressure": 9.33,
    "engagement_score": 4.76
  },
  "sentiment": {
    "polarity": -0.4,
    "subjectivity": 0.7,
    "mood": "negative",
    "mood_emoji": "😟",
    "summary": "Student is feeling moderately negative (polarity: -0.4)."
  },
  "anomaly": {
    "is_anomaly": false,
    "anomaly_score": 0.0666,
    "severity": "none",
    "message": "Behavior patterns are within normal range."
  },
  "suggestions": [
    "Aim for 7-8 hours of sleep. Set a consistent bedtime.",
    "Practice daily mindfulness or meditation (even 10 minutes helps)."
  ]
}
```

#### `POST /api/train`
Trigger model training pipeline.

**Response:**
```json
{
  "status": "success",
  "best_model": "Random Forest",
  "comparison": {
    "Logistic Regression": { "accuracy": 0.845, "f1_score": 0.8517, "roc_auc": 0.9353 },
    "Random Forest": { "accuracy": 0.8525, "f1_score": 0.8605, "roc_auc": 0.9292 },
    "XGBoost": { "accuracy": 0.825, "f1_score": 0.8325, "roc_auc": 0.9216 }
  },
  "message": "Training complete. Best model: Random Forest (F1=0.8605)"
}
```

#### `POST /api/explain`
Get SHAP-based explanation for a prediction. Same request body as `/predict`.

#### `POST /api/recommend`
Get personalized intervention recommendations. Same request body as `/predict`.

#### `POST /api/trend`
Get simulated weekly burnout trend. Same request body as `/predict`.

---

## 🔬 Feature Engineering Formulas

| Feature | Formula | Range |
|---|---|---|
| **Burnout Index** | `0.30×stress + 0.25×(10−sleep) + 0.20×screen_norm + 0.15×(10−phys_norm) + 0.10×(10−social)` | 0–10 |
| **Sleep Stability** | `1 − |sleep − 7.5| / 7.5` | 0–1 |
| **Workload Pressure** | `(assignments × study_hours) / (sleep_hours + 1)` | 0–20+ |
| **Engagement Score** | `0.40×(attendance/10) + 0.30×social + 0.30×phys_norm` | 0–10 |

---

## 🧪 Model Performance

| Model | Accuracy | F1-Score | ROC-AUC |
|---|---|---|---|
| Logistic Regression | 0.8450 | 0.8517 | 0.9353 |
| **Random Forest** ⭐ | **0.8525** | **0.8605** | **0.9292** |
| XGBoost | 0.8250 | 0.8325 | 0.9216 |

---

## 🚢 Deployment

### Backend → Render

1. Create `Procfile` in `backend/`:
   ```
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
2. Push to GitHub → Connect to Render → Deploy as Web Service
3. Set environment variables: `CORS_ORIGINS=https://your-frontend.vercel.app`

### Frontend → Vercel

1. Set root directory to `frontend/`
2. Build command: `npm run build`
3. Output directory: `dist`
4. Environment variable: `VITE_API_URL=https://your-backend.onrender.com`

---

## 📝 License

MIT License. Built for hackathon demonstration purposes.


COMMANDS:

1. cd c:\Users\Asus\Desktop\bhumi\student_burnout_predictor\backend
python -m uvicorn main:app --reload --port 8000

2. cd c:\Users\Asus\Desktop\bhumi\student_burnout_predictor\frontend
npm run dev
