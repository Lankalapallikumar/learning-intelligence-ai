from fastapi import FastAPI, UploadFile, File

from .data_ingestion import load_uploaded_csv
from .preprocessing import preprocess
from .features import build_features
from .inference import predict_completion
from .insights import generate_insights

app = FastAPI(title="Learning Intelligence AI Tool")

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    df = load_uploaded_csv(await file.read())
    df = preprocess(df)

    X = build_features(df)
    probabilities = predict_completion(X)

    insights = generate_insights(df, probabilities)

    df["completion_probability"] = probabilities
    df["risk"] = ["High" if p < 0.4 else "Low" for p in probabilities]

    return {
        "predictions": df[
            [
                "student_id",
                "course_id",
                "chapter_order",
                "completion_probability",
                "risk"
            ]
        ].to_dict(orient="records"),
        "insights": insights
    }
