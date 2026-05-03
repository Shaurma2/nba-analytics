from flask import Flask, render_template, request
import pandas as pd
import sqlite3
from database import create_tables, load_data
from analysis import load_df
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)
create_tables()
load_data()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/players")
def players():
    df = load_df()
    champions = {
        1997: "CHI", 1998: "CHI", 1999: "SAS", 2000: "LAL",
        2001: "LAL", 2002: "LAL", 2003: "SAS", 2004: "DET",
        2005: "SAS", 2006: "MIA", 2007: "SAS", 2008: "BOS",
        2009: "LAL", 2010: "LAL", 2011: "DAL", 2012: "MIA",
        2013: "MIA", 2014: "SAS", 2015: "GSW", 2016: "CLE",
        2017: "GSW", 2018: "GSW", 2019: "TOR", 2020: "LAL",
        2021: "MIL", 2022: "GSW", 2023: "DEN"
    }
    df["season_year"] = df["season"].str[:4].astype(int)
    df["champion"] = df.apply(
        lambda row: "Yes" if champions.get(row["season_year"]) == row["team_abbreviation"] else "No",
        axis=1
    )

    # Поиск по имени
    search = request.args.get("search", "").strip()
    if search:
        df = df[df["player_name"].str.contains(search, case=False, na=False)]

    table = df[["player_name", "team_abbreviation", "season_year", "champion"]]
    return render_template("players.html", table=table, search=search)

@app.route("/stats")
def stats_page():
    df = load_df()
    stats_type = request.args.get("type", "country")
    results = {}

    if stats_type == "country":
        results = df.groupby("country")["pts"].mean().round(1).to_dict()
    elif stats_type == "top":
        top_players = df.sort_values("pts", ascending=False).head(20)
        results = {row["player_name"]: row["pts"] for _, row in top_players.iterrows()}
    elif stats_type == "old":
        oldest = df.sort_values("age", ascending=False).head(20)
        results = {row["player_name"]: row["age"] for _, row in oldest.iterrows()}
    elif stats_type == "tall":
        tallest = df.sort_values("player_height", ascending=False).head(30)
        results = {row["player_name"]: row["player_height"] for _, row in tallest.iterrows()}
    elif stats_type == "random":
        import random
        row = df.sample(1).iloc[0]
        results = {"Fun Fact": f"{row['player_name']} scored {row['pts']} PPG in season {row['season']}."}

    return render_template("stats.html", results=results)

@app.route("/graphs")
def graphs():
    return render_template("graphs.html")

@app.route("/graphs/<gtype>")
def show_graph(gtype):
    df = load_df()

    if gtype == "hist":
        plt.figure(figsize=(6, 4))
        plt.hist(df["pts"], bins=25, color="#1f77b4")
        plt.title("Points Distribution")
        plt.xlabel("Points per Game")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig("static/graph.png")
        plt.close()
        return render_template("graph_display.html", title="Points Histogram", img_path="/static/graph.png")

    if gtype == "age":
        plt.figure(figsize=(6, 4))
        plt.scatter(df["age"], df["pts"], alpha=0.4, color="#ff7f0e")
        plt.title("Age vs Points")
        plt.xlabel("Age")
        plt.ylabel("Points per Game")
        plt.tight_layout()
        plt.savefig("static/graph.png")
        plt.close()
        return render_template("graph_display.html", title="Age vs Points", img_path="/static/graph.png")

    if gtype == "height-country":
        avg_h = df.groupby("country")["player_height"].mean().sort_values().tail(15)
        plt.figure(figsize=(7, 4))
        avg_h.plot(kind="bar", color="#2ca02c")
        plt.title("Average Height by Country (Top 15)")
        plt.ylabel("Height (cm)")
        plt.ylim(avg_h.min() - 2, avg_h.max() + 2)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.savefig("static/graph.png")
        plt.close()
        return render_template("graph_display.html", title="Average Height by Country", img_path="/static/graph.png")

    # Новый график: Height vs Points
    if gtype == "height-pts":
        plt.figure(figsize=(6, 4))
        plt.scatter(df["player_height"], df["pts"], alpha=0.3, color="#9467bd")
        plt.title("Height vs Points")
        plt.xlabel("Height (cm)")
        plt.ylabel("Points per Game")
        plt.tight_layout()
        plt.savefig("static/graph.png")
        plt.close()
        return render_template("graph_display.html", title="Height vs Points", img_path="/static/graph.png")

if __name__ == "__main__":
    app.run(debug=True)