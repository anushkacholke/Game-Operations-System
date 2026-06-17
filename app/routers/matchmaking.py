from fastapi import APIRouter

from app.data.sample_data import (
    player_matches,
)
from app.services.matchmaking import (
    generate_matchmaking_groups,
)

router = APIRouter(
    prefix="/matchmaking",
    tags=["Matchmaking"]
)


@router.get("/")
def get_matchmaking_groups():
    """
    Generate matchmaking groups.
    """

    groups = (
        generate_matchmaking_groups(
            player_matches
        )
    )

    return {
        "group_count": len(groups),
        "groups": groups,
    }