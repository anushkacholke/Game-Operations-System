THRESHOLDS = {
    "max_score_per_minute": 2000,
    "max_kills_per_minute": 10,
    "max_kd_ratio": 12,
    "min_match_duration_sec": 120,
    "high_score_short_game": 5000,
    "zero_death_kill_threshold": 15,
}

PING_BUCKETS = {
    "low": (0, 70),
    "medium": (71, 110),
    "high": (111, 9999),
}

SKILL_TIERS = {
    "bronze": (0, 2000),
    "silver": (2001, 3500),
    "gold": (3501, 999999),
}