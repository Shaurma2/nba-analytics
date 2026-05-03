import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

DB_NAME = "project.db"


def load_df():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("""
        SELECT players.*, champions.Champion 
        FROM players LEFT JOIN champions 
        ON players.Season = champions.Season
    """, conn)
    conn.close()
    return df


def generate_plot():
    df = load_df()

    # Средние очки по командам
    avg_pts = df.groupby("team_abbreviation")["pts"].mean().sort_values(ascending=False).head(10)

    plt.figure(figsize=(9, 4))
    avg_pts.plot(kind="bar", color='blue')
    plt.title("Top 10 Scoring Teams (Average PTS)")
    plt.ylabel("Points")

    # сохраняем график
    plt.savefig("static/graph.png")
    plt.close()
