# IPL Data Analysis — Python & Power BI

A complete data analysis project on 15 seasons of IPL cricket (2008–2022) using **Python (Pandas, Matplotlib, Seaborn)** and **Power BI**.

Analyzes 76,000+ deliveries to uncover performance trends, top players, team dominance, and toss impact.

---

## Key Insights Discovered

- Which team has won the most IPL matches across all seasons
- Top 10 run scorers with 4s and 6s breakdown
- Top 10 wicket takers (excluding run-outs)
- Whether winning the toss actually helps win the match
- Season-wise match count and team diversity trends
- Most Player of the Match awards

---

## Charts Generated

| # | Chart | File |
|---|-------|------|
| 1 | Most wins by team | `outputs/01_team_wins.png` |
| 2 | Top 10 run scorers | `outputs/02_top_batsmen.png` |
| 3 | Top 10 wicket takers | `outputs/03_top_bowlers.png` |
| 4 | Toss impact analysis | `outputs/04_toss_analysis.png` |
| 5 | Season-wise trends | `outputs/05_season_trends.png` |
| 6 | Player of the Match | `outputs/06_player_of_match.png` |

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Data loading & cleaning | Python, Pandas |
| Visualization | Matplotlib, Seaborn |
| Dashboard | Power BI Desktop |
| Export format | PNG charts + CSV for Power BI |

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/Rahulkumar65/ipl-analysis
cd ipl-analysis

# 2. Download the dataset from Kaggle
# https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020
# Place matches.csv and deliveries.csv inside data/ folder

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the analysis
python ipl_analysis.py
```

All 6 charts and 6 Power BI-ready CSVs will be saved to the `outputs/` folder.

---

## Power BI Dashboard

After running the script, open **Power BI Desktop** and import all `outputs/powerbi_*.csv` files.

Dashboard includes:
- Bar charts for team wins, top batsmen, top bowlers
- Line chart for season-wise trends
- Pie charts for toss analysis
- KPI cards: total matches, top team, top scorer
- Slicers: filter by Season, Team, City

---

## Project Structure

```
ipl_analysis/
├── ipl_analysis.py          ← Main analysis script (run this)
├── requirements.txt
├── README.md
├── data/
│   ├── matches.csv          ← Download from Kaggle
│   └── deliveries.csv       ← Download from Kaggle
└── outputs/
    ├── 01_team_wins.png
    ├── 02_top_batsmen.png
    ├── 03_top_bowlers.png
    ├── 04_toss_analysis.png
    ├── 05_season_trends.png
    ├── 06_player_of_match.png
    └── powerbi_*.csv        ← Import into Power BI
```

---

## Developer

**Rahul Kumar Bala**  
B.Tech CSE — Lovely Professional University  
[GitHub](https://github.com/Rahulkumar65) · [LinkedIn](https://in.linkedin.com/in/rahulkumar00)
