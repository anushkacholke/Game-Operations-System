from fastapi import APIRouter

from app.data.sample_data import player_matches
from app.services.detection import (
    detect_suspicious,
)

router = APIRouter(
    prefix="/flagged-players",
    tags=["Suspicious Players"]
)


@router.get("/")
def get_flagged_players():
    """
    Return all suspicious players.
    """

    flagged = []

    for player in player_matches:

        reasons = detect_suspicious(
            player
        )

        if reasons:

            flagged.append(
                {
                    "player_id": player[
                        "player_id"
                    ],
                    "match_id": player[
                        "match_id"
                    ],
                    "reasons": reasons,
                }
            )

    return {
        "flagged_count": len(flagged),
        "flagged_players": flagged,
    }