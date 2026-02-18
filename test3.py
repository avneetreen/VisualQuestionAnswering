# example_1_full_pipeline.py
"""User account management module."""

import os


# SEC-001: hardcoded secret (x2)
DATABASE_PASSWORD = "SuperSecret123!"
API_TOKEN = "sk-live-abcdefghijklmnop"


# SEC-002: SQL injection
def get_user(user_id):
    import sqlite3
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = '{user_id}'")
    return cursor.fetchone()


# BPR-001: bare except
def load_config():
    try:
        with open("config.json") as f:
            return f.read()
    except:
        return "{}"


# BPR-002: TODO comment
# TODO: add proper input validation later


# STY-001: line too long
def format_message(user, action, timestamp, details, metadata, extra_context, additional_info, supplementary_data):
    return f"User {user} performed {action} at {timestamp} with details {details} and metadata {metadata} and extra {extra_context} and additional {additional_info} and supplementary {supplementary_data}"


# --- LLM-only issues (static analysis will not catch these) ---

def transfer_balance(from_account, to_account, amount):
    """Transfer money between accounts."""
    # LLM hint: no check if from_account has sufficient balance
    from_account["balance"] -= amount
    # LLM hint: not atomic - if this line fails, money is lost from from_account
    to_account["balance"] += amount


def find_average(numbers):
    """Calculate average of a list."""
    # LLM hint: ZeroDivisionError if numbers is empty
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
