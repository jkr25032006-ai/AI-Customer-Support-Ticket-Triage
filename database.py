
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "tickets.db"


def init_db():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id TEXT PRIMARY KEY,
                subject TEXT NOT NULL,
                body TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                sentiment TEXT NOT NULL,
                team TEXT NOT NULL,
                reply TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_ticket(ticket):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR REPLACE INTO tickets
            (id, subject, body, category, priority,
             sentiment, team, reply)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            str(ticket["id"]),
            ticket["subject"],
            ticket["body"],
            ticket["category"],
            ticket["priority"],
            ticket["sentiment"],
            ticket["team"],
            ticket["reply"]
        ))


def get_all_tickets():

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM tickets
            ORDER BY created_at DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_statistics():

    tickets = get_all_tickets()

    categories = {}
    priorities = {}
    sentiments = {}
    teams = {}

    for ticket in tickets:

        for field, counter in [
            ("category", categories),
            ("priority", priorities),
            ("sentiment", sentiments),
            ("team", teams)
        ]:

            value = ticket[field]
            counter[value] = counter.get(value, 0) + 1

    return {
        "total_tickets": len(tickets),
        "critical_tickets": priorities.get("P1", 0),
        "high_priority": priorities.get("P2", 0),
        "categories": categories,
        "priorities": priorities,
        "sentiments": sentiments,
        "teams": teams
    }
