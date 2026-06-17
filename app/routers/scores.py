from fastapi import APIRouter

from app.data.sample_data import (
    player_matches,
)
from app.schemas import PlayerScore
from app.services.detection import (
    detect_suspicious,
)

router = APIRouter(
    prefix="/submit-score",
    tags=["Scores"]
)


@router.post("/")
def submit_score(
    player: PlayerScore,
):
    """
    Submit a new player score.
    """

    player_data = player.model_dump()

    player_matches.append(
        player_data
    )

    reasons = detect_suspicious(
        player_data
    )

    return {
        "message":
            "Score submitted successfully",

        "player_id":
            player.player_id,

        "is_suspicious":
            len(reasons) > 0,

        "reasons":
            reasons,
    }