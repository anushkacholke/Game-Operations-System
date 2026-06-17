import pandas as pd

from app.services.detection import detect_suspicious


def generate_leaderboard(players: list) -> list:
    """
    Generate leaderboard excluding suspicious players.

    Ranking Rules:
    1. Higher score
    2. Fewer deaths
    3. Higher kills
    """

    df = pd.DataFrame(players)

    df["is_suspicious"] = df.apply(
        lambda row: len(detect_suspicious(row.to_dict())) > 0,
        axis=1,
    )

    clean_df = df[
        ~df["is_suspicious"]
    ].copy()

    clean_df["kd_ratio"] = (
        clean_df["kills"]
        / clean_df["deaths"].replace(0, 1)
    )

    clean_df = clean_df.sort_values(
        by=["score", "deaths", "kills"],
        ascending=[False, True, False],
    ).reset_index(drop=True)

    clean_df["global_rank"] = (
        clean_df.index + 1
    )

    clean_df["region_rank"] = (
        clean_df.groupby("region")["score"]
        .rank(method="first", ascending=False)
        .astype(int)
    )

    return clean_df[
        [
            "global_rank",
            "region_rank",
            "player_id",
            "region",
            "score",
            "kills",
            "deaths",
            "kd_ratio",
            "ping",
            "device",
        ]
    ].to_dict(orient="records")