# Learning Intelligence AI Tool

## Overview
The Learning Intelligence AI Tool is a production-ready AI system designed to analyze learner behavior data and provide intelligent insights for mentors and administrators in an internship or training platform.

This tool predicts course completion, identifies early dropout risks, detects difficult chapters, and generates human-readable insights. It is built as an executable AI service (FastAPI), not a notebook.

---

## Key AI Capabilities
1. **Course Completion Prediction**
   - Binary classification to predict whether a learner will complete a course.

2. **Early Risk Detection**
   - Flags learners likely to drop out early based on engagement and performance.

3. **Chapter Difficulty Detection**
   - Identifies difficult chapters using dropout rate, time spent, and scores.

4. **Insight Generation**
   - High-risk student list
   - Difficult chapters
   - Key factors affecting completion

---

## System Architecture
The system follows a modular, production-style AI pipeline:

```
User CSV Upload
      ↓
Data Ingestion
      ↓
Preprocessing
      ↓
Feature Engineering
      ↓
Model Inference (Saved ML Model)
      ↓
Insights & Reporting
```

---

## Project Structure
```
learning-intelligence-ai/
├── app/                 # Inference & API layer
│   ├── main.py
│   ├── data_ingestion.py
│   ├── preprocessing.py
│   ├── features.py
│   ├── inference.py
│   └── insights.py
├── training/            # Offline model training
│   └── train_model.py
├── models/              # Saved ML models
│   ├── completion_model.pkl
│   └── sample/learners.csv
├── requirements.txt
└── README.md
```

---

## Model Details
- Algorithm: Random Forest Classifier
- Training: Offline
- Model Persistence: Serialized using `joblib`
- Inference: Loaded once at API startup
- Predictions are reproducible

---

## Input Format
The API accepts a CSV file with the following columns:

```
student_id, course_id, chapter_order, time_spent, score, completed
```

---

## Output
The system returns:
- Completion probability
- Risk flag (High / Low)
- Difficult chapters
- Summary insights (JSON response)

---

## How to Run Locally

### 1. Install dependencies
```
pip install -r requirements.txt
```

### 2. Train the model (offline)
```
python -m training.train_model
```

### 3. Start the API
```
uvicorn app.main:app
```

### 4. Open Swagger UI
```
http://127.0.0.1:8000/docs
```

---

## Deployment
The application is deployed as a public FastAPI service.

Swagger UI is available at:
```
https://<your-app-name>.onrender.com/docs
```

---

## Testing
- Feature generation sanity checks
- Input validation handled by FastAPI

---

## AI Usage Disclosure
AI tools (including ChatGPT) were used for architectural guidance and documentation structuring.
All machine learning logic, feature engineering, training, inference, and validation were implemented and verified independently.

---

## Notes
- This project is designed as an executable AI tool, not a notebook.
- Training and inference are strictly separated.
- The API is publicly accessible for evaluation purposes.

---

## Author
Lankalapalli Kumar
