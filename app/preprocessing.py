def preprocess(df):
    df = df.dropna()
    df["time_spent"] = df["time_spent"].astype(float)
    df["score"] = df["score"].astype(float)
    df["chapter_order"] = df["chapter_order"].astype(int)
    return df
