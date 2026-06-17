import pandas as pd

from app.services.detection import detect_suspicious
from app.utils.constants import (
    PING_BUCKETS,
    SKILL_TIERS,
)


def ping_bucket(ping: int) -> str:

    for label, (low, high) in PING_BUCKETS.items():

        if low <= ping <= high:
            return label

    return "high"


def skill_tier(score: int) -> str:

    for label, (low, high) in SKILL_TIERS.items():

        if low <= score <= high:
            return label

    return "gold"


def generate_matchmaking_groups(
    players: list,
) -> list:
    """
    Group players by:

    1. Region
    2. Ping bucket
    3. Skill tier

    Suspicious players are excluded.
    """

    df = pd.DataFrame(players)

    df["is_suspicious"] = df.apply(
        lambda row: len(detect_suspicious(row.to_dict())) > 0,
        axis=1,
    )

    clean_df = df[
        ~df["is_suspicious"]
    ].copy()

    clean_df["ping_bucket"] = (
        clean_df["ping"]
        .apply(ping_bucket)
    )

    clean_df["skill_tier"] = (
        clean_df["score"]
        .apply(skill_tier)
    )

    groups = []

    group_id = 1

    for (
        region,
        region_group,
    ) in clean_df.groupby("region"):

        for (
            ping,
            ping_group,
        ) in region_group.groupby(
            "ping_bucket"
        ):

            for (
                tier,
                tier_group,
            ) in ping_group.groupby(
                "skill_tier"
            ):

                groups.append(
                    {
                        "group_id": (
                            f"G{group_id:03d}"
                        ),
                        "region": region,
                        "ping_bucket": ping,
                        "skill_tier": tier,
                        "players": (
                            tier_group[
                                "player_id"
                            ].tolist()
                        ),
                        "player_count": len(
                            tier_group
                        ),
                        "avg_ping": round(
                            tier_group[
                                "ping"
                            ].mean(),
                            1,
                        ),
                        "avg_score": round(
                            tier_group[
                                "score"
                            ].mean(),
                            1,
                        ),
                    }
                )

                group_id += 1

    return groups