# 🧮 Sports Arbitrage Finder

A simple Python project that fetches live odds from **The Odds API** and identifies potential **two-way arbitrage opportunities** across major U.S. sportsbooks.

This script automatically collects live odds, filters out multi-outcome sports (like soccer and hockey), and calculates where odds across different books create risk-free spreads — displaying the most profitable matchups first.

---

## ⚙️ Features

- ✅ Pulls **live and upcoming games** using The Odds API  
- ✅ Filters to only **two-way markets** (NBA, MLB, etc.)  
- ✅ Calculates **implied probabilities** and **arbitrage margins**  
- ✅ Outputs both raw odds data and a clean arbitrage summary  
- ✅ Labels each game as **Live** or **Upcoming**

---

## 📊 Example Output

📡 Fetching odds from The Odds API...
✅ Fetched 25 events
💾 Saved fresh odds to odds_raw.csv
📊 After filtering: 254 valid entries remain
✅ Saved arbitrage_opportunities_clean.csv with 7 valid two-way games

🔥 Top Arbitrage Opportunities:
sport home_team away_team status arb_margin_% profitable
NBA New York Knicks Cleveland Cavaliers Live 3.15 True
NBA Orlando Magic Miami Heat Live 1.91 True
NBA Atlanta Hawks Toronto Raptors Live 0.49 True

yaml
Copy code

---

## 🧩 How It Works

1. Fetches JSON odds data from [The Odds API](https://the-odds-api.com/)
2. Flattens it into a clean Pandas DataFrame
3. Finds the **best price for each team** across all available sportsbooks
4. Calculates the implied probabilities and arbitrage margin:
   \[
   \text{margin} = (1 - (1/odds_1 + 1/odds_2)) \times 100
   \]
5. Saves results to:
   - `odds_raw.csv` – full odds dump  
   - `arbitrage_opportunities_clean.csv` – filtered, profitable matchups

---

## 🧠 Tech Stack

- Python 3.13  
- Pandas  
- Requests  
- Python-dotenv  
- The Odds API  

---

## 🚀 Setup Instructions

```bash
# Clone this repo
git clone https://github.com/whs224/sports-arbitrage-finder.git
cd sports-arbitrage-finder

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Add your Odds API key to a .env file
echo "ODDS_API_KEY=your_api_key_here" > .env

# Run the script
python fetch_arbitrage.py
🏁 Output Files
File	Description
odds_raw.csv	All raw odds data returned from the API
arbitrage_opportunities_clean.csv	Cleaned list of two-way arbitrage opportunities
.env	Stores your private API key (not uploaded)

✍️ Notes
Designed for educational and research purposes only

Odds data is updated live from The Odds API

Does not place bets — purely for analysis and arbitrage detection

📈 Author
Will Siwinski
Cornell University · Computer Science & Mathematics
Data-driven sports analytics and financial modeling
GitHub @whs224
EOF

yaml
Copy code

Then press **Enter** — it will instantly fill the file with the full markdown, perfectly formatted.

---

5️⃣ Commit and push:
```bash
git add README.md
git commit -m "Added full README documentation"
git push
