def generate_insights(df, probabilities):
    df["completion_probability"] = probabilities
    df["risk"] = df["completion_probability"].apply(
        lambda x: "High" if x < 0.4 else "Low"
    )

    chapter_stats = (
        df.groupby("chapter_order")
        .agg(
            avg_time=("time_spent", "mean"),
            avg_score=("score", "mean"),
            dropout_rate=("completed", lambda x: 1 - x.mean())
        )
        .reset_index()
    )

    difficult_chapters = chapter_stats[
        chapter_stats["dropout_rate"] > 0.4
    ]["chapter_order"].tolist()

    return {
        "high_risk_students": df[df["risk"] == "High"]["student_id"].unique().tolist(),
        "difficult_chapters": difficult_chapters,
        "key_factors": [
            "Low engagement time",
            "Low assessment scores",
            "Early chapter dropouts"
        ]
    }
