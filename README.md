# 🎮 Game Operations System

A FastAPI-based backend prototype designed to process multiplayer game event data, generate fair leaderboards, detect suspicious players, and create matchmaking groups.

This project was developed as part of a backend engineering assignment to demonstrate system design, API development, data processing, and scalability thinking.

---

# Features

## Leaderboard Generation

* Ranks players based on score.
* Uses deaths and kills as tie-breakers.
* Excludes suspicious players from rankings.
* Supports region-wise ranking.

## Suspicious Player Detection

Detects potentially cheating players using rule-based anomaly detection.

Checks include:

* Score per minute
* Kills per minute
* High K/D ratio
* High score in a short match
* Zero deaths with unusually high kills

## Matchmaking System

Groups players using:

* Region
* Ping bucket
* Skill tier

Suspicious players are automatically excluded.

## REST APIs

Provides APIs for:

* Leaderboard
* Suspicious Players
* Matchmaking
* Score Submission

---

# Tech Stack

* Python 3.11+
* FastAPI
* Pandas
* Pydantic
* Uvicorn

Future Enhancements:

* PostgreSQL
* Redis
* Kafka
* Docker

---

# Project Structure

```text
game-ops-system/
│
├── app/
│   ├── main.py
│   ├── schemas.py
│   │
│   ├── data/
│   │   └── sample_data.py
│   │
│   ├── routers/
│   │   ├── leaderboard.py
│   │   ├── suspicious.py
│   │   ├── matchmaking.py
│   │   └── scores.py
│   │
│   ├── services/
│   │   ├── detection.py
│   │   ├── leaderboard.py
│   │   └── matchmaking.py
│   │
│   └── utils/
│       └── constants.py
│
├── requirements.txt
└── README.md
```

