# example_1_full_pipeline.py
"""User account management module."""

import os
from typing import TypedDict


class UserData(TypedDict):
    id: int
    name: str
    email: str
    balance: float


# SEC-001: hardcoded secret (x2)
DATABASE_PASSWORD = os.environ["DB_PASSWORD"]
API_TOKEN = os.environ["API_TOKEN"]


def get_user(user_id: int) -> UserData:
    import sqlite3
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cursor.fetchone()


def load_config():
    try:
        with open("config.json") as f:
            return f.read()
    except Exception:
        return "{}"


# BPR-001: bare except
def format_message(user: UserData, action: str, timestamp: int, details: dict, metadata: dict, extra_context: dict, additional_info: dict, supplementary_data: dict) -> str:
    return f"User {user['name']} performed {action} at {timestamp} with details {details} and metadata {metadata} and extra {extra_context} and additional {additional_info} and supplementary {supplementary_data}"


# --- LLM-only issues (static analysis will not catch these) ---

def transfer_balance(from_account: UserData, to_account: UserData, amount: float):
    """Transfer money between accounts."""
    # LLM hint: no check if from_account has sufficient balance
    from_account["balance"] -= amount
    # LLM hint: not atomic - if this line fails, money is lost from from_account
    to_account["balance"] += amount


def find_average(numbers: list[float]) -> float:
    """Calculate average of a list."""
    # LLM hint: ZeroDivisionError if numbers is empty
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
