# NBA Analytics

A web application for analyzing NBA player statistics, built with Flask, SQLite, pandas and matplotlib.

## Features
- Player Search — search any player by name across all seasons
- Champion Tracker — see which players won NBA championships  
- Statistics Explorer — top scorers, tallest players, oldest players
- Data Visualizations — histogram, scatter plot, bar chart

## Screenshots

### Player Search
![Player Search](screenshots/players_search.png)

### Statistics
![Statistics](screenshots/stats.png)

### Top Scorers
![Top Scorers](screenshots/stats_top.png)

### Graphs
![Graphs](screenshots/graphs.png)

## Tech Stack
- Backend: Python, Flask
- Database: SQLite (two tables with LEFT JOIN)
- Data Processing: pandas
- Visualization: matplotlib
- Frontend: HTML, CSS, Bootstrap, Jinja2

## How to Run
pip install -r requirements.txt
python3 app.py

Then open http://127.0.0.1:5000
