import pandas as pd
from app.features import build_features

def test_feature_engineering():
    df = pd.DataFrame([{
        "time_spent": 10,
        "score": 30,
        "chapter_order": 1
    }])
    X = build_features(df)
    assert X.shape[1] == 6
