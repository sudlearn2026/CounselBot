import json
from pathlib import Path

from backend.app.services.metadata_loader import DATASET_ROOT

USERS_PATH = DATASET_ROOT / "users_seed.json"


def load_users() -> list[dict]:
    with open(USERS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def get_user(username: str) -> dict:
    users = load_users()

    for user in users:
        if user["username"] == username:
            return user

    raise ValueError(f"User not found: {username}")