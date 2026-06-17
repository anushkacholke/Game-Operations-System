from fastapi import APIRouter

from app.data.sample_data import player_matches
from app.services.leaderboard import generate_leaderboard

router = APIRouter(
    prefix="/leaderboard",
    tags=["Leaderboard"]
)


@router.get("/")
def get_leaderboard():
    """
    Return global leaderboard excluding suspicious players.
    """

    leaderboard = generate_leaderboard(
        player_matches
    )

    return {
        "total_players": len(leaderboard),
        "leaderboard": leaderboard
    }