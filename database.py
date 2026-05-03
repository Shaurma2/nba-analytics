import sqlite3
import pandas as pd

DB_NAME = "project.db"

def get_conn():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_conn()
    cur = conn.cursor()

    # Таблица игроков
    cur.execute("""
        CREATE TABLE IF NOT EXISTS players (
            Player TEXT,
            Team TEXT,
            Season TEXT,
            PTS REAL,
            AST REAL,
            REB REAL,
            Position TEXT,
            MPG REAL
        );
    """)

    # Таблица чемпионов
    cur.execute("""
        CREATE TABLE IF NOT EXISTS champions (
            Season TEXT PRIMARY KEY,
            Champion TEXT
        );
    """)

    conn.commit()
    conn.close()


def load_data():
    conn = get_conn()

    # Загружаем игроков
    players = pd.read_csv("nba_players.csv")
    players.to_sql("players", conn, if_exists="replace", index=False)

    # Загружаем чемпионов
    champions = pd.read_csv("champions.csv")
    champions.to_sql("champions", conn, if_exists="replace", index=False)

    conn.close()
