from app.utils.constants import THRESHOLDS


def detect_suspicious(player: dict) -> list:
    """
    Detect suspicious player behavior.

    Returns:
        List of reasons if suspicious, otherwise empty list.
    """

    reasons = []

    duration_min = player["match_duration_seconds"] / 60

    if duration_min > 0:

        score_per_min = player["score"] / duration_min
        kills_per_min = player["kills"] / duration_min

        if score_per_min > THRESHOLDS["max_score_per_minute"]:
            reasons.append(
                f"Score/min={score_per_min:.0f} "
                f"(limit {THRESHOLDS['max_score_per_minute']})"
            )

        if kills_per_min > THRESHOLDS["max_kills_per_minute"]:
            reasons.append(
                f"Kills/min={kills_per_min:.1f} "
                f"(limit {THRESHOLDS['max_kills_per_minute']})"
            )

    # Zero deaths with many kills
    if (
        player["deaths"] == 0
        and player["kills"]
        >= THRESHOLDS["zero_death_kill_threshold"]
    ):
        reasons.append(
            f"0 deaths with {player['kills']} kills"
        )

    # High score in short match
    if (
        player["match_duration_seconds"]
        < THRESHOLDS["min_match_duration_sec"]
        and player["score"]
        > THRESHOLDS["high_score_short_game"]
    ):
        reasons.append(
            f"Score={player['score']} in only "
            f"{player['match_duration_seconds']}s"
        )

    # K/D ratio check
    kd_ratio = player["kills"] / max(player["deaths"], 1)

    if kd_ratio > THRESHOLDS["max_kd_ratio"]:
        reasons.append(
            f"K/D ratio={kd_ratio:.1f} "
            f"(limit {THRESHOLDS['max_kd_ratio']})"
        )

    return reasons