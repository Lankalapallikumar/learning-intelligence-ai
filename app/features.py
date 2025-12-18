def build_features(df):
    df["engagement_score"] = df["time_spent"] * df["score"]
    df["low_score"] = (df["score"] < 50).astype(int)
    df["low_time"] = (df["time_spent"] < 15).astype(int)

    X = df[
        [
            "time_spent",
            "score",
            "chapter_order",
            "engagement_score",
            "low_score",
            "low_time"
        ]
    ]
    return X
