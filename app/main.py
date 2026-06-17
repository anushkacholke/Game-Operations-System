from fastapi import FastAPI

from app.routers import (
    leaderboard,
    suspicious,
    matchmaking,
    scores,
)

app = FastAPI(
    title="Game Ops System API",
    description=(
        "Backend prototype for "
        "multiplayer game operations"
    ),
    version="1.0.0",
)

app.include_router(
    leaderboard.router
)

app.include_router(
    suspicious.router
)

app.include_router(
    matchmaking.router
)

app.include_router(
    scores.router
)


@app.get("/")
def health_check():

    return {
        "message":
            "Game Ops API Running"
    }