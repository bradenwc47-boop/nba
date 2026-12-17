from nba_api.stats.endpoints import playergamelogs
import pandas as pd
from datetime import datetime
import time

SEASON = "2026-27"  # Current season

print(f"[{datetime.utcnow().isoformat()}] Fetching player game logs for {SEASON}...")

try:
    logs = playergamelogs.PlayerGameLogs(
        season_nullable=SEASON,
        season_type_nullable="Regular Season"
    )
    df = logs.get_data_frames()[0]

    # Keep useful columns
    cols = [
        "SEASON_YEAR", "PLAYER_ID", "PLAYER_NAME",
        "TEAM_ABBREVIATION", "TEAM_NAME",
        "GAME_DATE", "MATCHUP", "WL",
        "MIN", "PTS", "REB", "AST", "FG3M",
        "FGM", "FGA", "FG3A", "FTM", "FTA",
        "OREB", "DREB", "STL", "BLK", "TOV", "PF", "PLUS_MINUS"
    ]
    df = df[[c for c in cols if c in df.columns]]
    df = df.sort_values(["TEAM_ABBREVIATION", "PLAYER_NAME", "GAME_DATE"])

    # Save files
    df.to_csv("nba_player_game_logs.csv", index=False)
    df.to_excel("nba_player_game_logs.xlsx", index=False)

    print(f"Success! Saved {len(df)} rows.")
    print(df[["PLAYER_NAME", "TEAM_ABBREVIATION", "GAME_DATE", "PTS", "REB", "AST", "FG3M"]].tail(10))

except Exception as e:
    print(f"Error: {e}")
    raise
