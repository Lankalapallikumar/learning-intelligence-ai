import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from pathlib import Path

from app.preprocessing import preprocess
from app.features import build_features

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "models" / "sample" / "learners.csv"
MODEL_PATH = BASE_DIR / "models" / "completion_model.pkl"

print("🔍 CSV path:", DATA_PATH)

df = pd.read_csv(DATA_PATH)

df = preprocess(df)
X = build_features(df)
y = df["completed"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, MODEL_PATH)

print("✅ Model trained and saved:", MODEL_PATH)
