import sqlite3
from datetime import datetime


class HistoryManager:

    def __init__(self, database="neuroroute.db"):
        self.database = database
        self.create_table()

    def create_table(self):

        with sqlite3.connect(self.database) as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS execution_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT,
                    provider TEXT,
                    complexity_score INTEGER,
                    confidence_score INTEGER,
                    execution_time REAL,
                    escalation_performed BOOLEAN,
                    timestamp TEXT
                )
            """)

    def save_execution(self, result):

        with sqlite3.connect(self.database) as connection:

            connection.execute("""
                INSERT INTO execution_history (
                    query, provider, complexity_score,
                    confidence_score, execution_time,
                    escalation_performed, timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                result.get("query"),
                result.get("provider"),
                result.get("complexity_score"),
                result.get("confidence", {}).get("confidence_score"),
                result.get("execution_time"),
                result.get("escalation_performed"),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))