# fetch_arbitrage.py

from dotenv import load_dotenv
import os
import requests
import pandas as pd
import numpy as np
from datetime import datetime, timezone

# Load API key securely

load_dotenv()
API_KEY = os.getenv("ODDS_API_KEY")

if not API_KEY:
    raise ValueError("❌ Missing ODDS_API_KEY. Please set it in your .env file.")

# Fetch live odds from The Odds API

print("📡 Fetching odds from The Odds API...")

SPORT = "upcoming"   # can be 'upcoming' or specific like 'baseball_mlb', 'basketball_nba'
REGIONS = "us"       # only U.S. sportsbooks
MARKETS = "h2h"      # head-to-head (2-way only)
ODDS_FORMAT = "decimal"
DATE_FORMAT = "iso"

response = requests.get(
    f"https://api.the-odds-api.com/v4/sports/{SPORT}/odds",
    params={
        "api_key": API_KEY,
        "regions": REGIONS,
        "markets": MARKETS,
        "oddsFormat": ODDS_FORMAT,
        "dateFormat": DATE_FORMAT,
    },
)

if response.status_code != 200:
    raise Exception(f"Failed to fetch odds: {response.status_code} {response.text}")

odds_json = response.json()
print(f"✅ Fetched {len(odds_json)} events")

# Flatten JSON into CSV format (add live/ongoing detection)

rows = []
current_time = datetime.now(timezone.utc)

for game in odds_json:
    sport = game.get("sport_title", "")
    home_team = game.get("home_team")
    away_team = game.get("away_team")
    commence_time_str = game.get("commence_time")

    # Determine if live (commence_time already passed)
    try:
        commence_dt = datetime.fromisoformat(commence_time_str.replace("Z", "+00:00"))
        is_live = commence_dt <= current_time
    except Exception:
        is_live = False

    game_status = "Live" if is_live else "Upcoming"

    bookmakers = game.get("bookmakers", [])
    for book in bookmakers:
        book_name = book.get("title")
        for market in book.get("markets", []):
            for outcome in market.get("outcomes", []):
                rows.append({
                    "sport": sport,
                    "home_team": home_team,
                    "away_team": away_team,
                    "book": book_name,
                    "team": outcome.get("name"),
                    "price": outcome.get("price"),
                    "commence_time": commence_time_str,
                    "status": game_status
                })

df = pd.DataFrame(rows)
df.to_csv("odds_raw.csv", index=False)
print("💾 Saved fresh odds to odds_raw.csv")

# Filter to only two-way sports (no ties)

def is_two_way_sport(sport):
    sport_lower = str(sport).lower()
    banned = ["soccer", "football", "futbol", "fútbol", "hockey"]
    return not any(b in sport_lower for b in banned)

df_filtered = df[df["sport"].apply(is_two_way_sport)]
df_filtered = df_filtered[~df_filtered["team"].str.contains("draw", case=False, na=False)]

print(f"📊 After filtering: {len(df_filtered)} valid entries remain")

# Convert odds to decimal

def to_decimal(x):
    try:
        v = float(x)
    except:
        return np.nan
    if 1.01 <= v <= 20:
        return v
    if v > 0:
        return 1 + (v / 100.0)
    else:
        return 1 + (100.0 / abs(v))

df_filtered["decimal_odds"] = df_filtered["price"].apply(to_decimal)
df_filtered = df_filtered.dropna(subset=["decimal_odds"])

# Calculate two-way arbitrage

records = []

for (home, away), group in df_filtered.groupby(["home_team", "away_team"]):
    teams = group["team"].unique().tolist()
    if len(teams) != 2:
        continue

    # Determine game status (live/upcoming)
    game_status = group["status"].iloc[0] if "status" in group.columns else "Unknown"
    commence_time = group["commence_time"].iloc[0] if "commence_time" in group.columns else ""

    best = {}
    for t, g in group.groupby("team"):
        idx = g["decimal_odds"].idxmax()
        best[t] = (g.loc[idx, "decimal_odds"], g.loc[idx, "book"])

    a, b = teams
    odds_a, book_a = best[a]
    odds_b, book_b = best[b]

    if not (1.01 <= odds_a <= 10 and 1.01 <= odds_b <= 10):
        continue

    implied_sum = (1 / odds_a) + (1 / odds_b)
    arb_margin = (1 - implied_sum) * 100

    if implied_sum < 0.85 or implied_sum > 1.02:
        continue

    records.append({
        "sport": group["sport"].iloc[0],
        "home_team": home,
        "away_team": away,
        "status": game_status,
        "commence_time": commence_time,
        "side_A": a, "side_A_best_odds": round(odds_a, 3), "side_A_book": book_a,
        "side_B": b, "side_B_best_odds": round(odds_b, 3), "side_B_book": book_b,
        "implied_sum": round(implied_sum, 4),
        "arb_margin_%": round(arb_margin, 3),
        "profitable": arb_margin > 0
    })


# Save & print results

arb_df = pd.DataFrame(records).sort_values("arb_margin_%", ascending=False)
arb_df.to_csv("arbitrage_opportunities_clean.csv", index=False)

print(f"✅ Saved arbitrage_opportunities_clean.csv with {len(arb_df)} valid two-way games\n")

if len(arb_df) > 0:
    print("🔥 Top Arbitrage Opportunities:")
    print(arb_df.head(10).to_string(index=False))
else:
    print("No valid arbitrage opportunities found.")
