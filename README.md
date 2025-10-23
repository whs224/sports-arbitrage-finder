# 🧠 Sports Arbitrage Finder

Fetches live sports odds from **The Odds API** and identifies **two-way arbitrage opportunities** across major U.S. sportsbooks (e.g. NBA, MLB).

## ⚙️ How It Works
- Uses `requests`, `pandas`, and `python-dotenv`
- Calculates two-way arbitrage between the best odds on each side
- Filters out sports with draws (soccer, hockey, etc.)
- Exports:
  - `odds_raw.csv` → full odds dump  
  - `arbitrage_opportunities_clean.csv` → clean, profitable opportunities

## 🧩 Features
- Detects if games are **live** or **upcoming**
- Displays **best bookmaker per side**
- Computes **arbitrage % margin**
- Highlights **profitable bets**

## 🧠 Setup
```bash
git clone https://github.com/YOUR_USERNAME/sports-arbitrage-finder.git
cd sports-arbitrage-finder
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "ODDS_API_KEY=your_api_key_here" > .env
python fetch_arbitrage.py
