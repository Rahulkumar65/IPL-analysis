"""
IPL Data Analysis — Complete Script
Author : Rahul Kumar Bala
GitHub : https://github.com/Rahulkumar65
Dataset: https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020

Run:
    pip install -r requirements.txt
    python ipl_analysis.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Config ────────────────────────────────────────────────────────────────────
DATA_DIR    = '.'
OUTPUT_DIR  = 'outputs'
os.makedirs(OUTPUT_DIR, exist_ok=True)

PALETTE_MAIN  = '#4f46e5'
PALETTE_SEC   = '#10b981'
PALETTE_WARN  = '#f59e0b'
PALETTE_BLUES = 'Blues_d'
PALETTE_ORAN  = 'Oranges_r'
PALETTE_GREEN = 'Greens_r'

plt.rcParams.update({
    'figure.facecolor': 'white',
    'axes.facecolor':   '#f9fafb',
    'axes.grid':        True,
    'grid.color':       '#e5e7eb',
    'grid.linewidth':   0.6,
    'font.family':      'sans-serif',
    'axes.spines.top':  False,
    'axes.spines.right':False,
})

TEAM_RENAME = {
    'Rising Pune Supergiant':  'Rising Pune Supergiants',
    'Delhi Daredevils':        'Delhi Capitals',
    'Deccan Chargers':         'Sunrisers Hyderabad',
    'Kings XI Punjab':         'Punjab Kings',
    'Pune Warriors':           'Pune Warriors India',
}


# ── 1. LOAD DATA ──────────────────────────────────────────────────────────────
print("=" * 60)
print("  IPL DATA ANALYSIS — Rahul Kumar Bala")
print("=" * 60)
print("\n[1/8] Loading data...")

matches    = pd.read_csv(os.path.join(DATA_DIR, 'matches.csv'))
deliveries = pd.read_csv(os.path.join(DATA_DIR, 'deliveries.csv'))

print(f"      Matches    : {matches.shape[0]:,} rows, {matches.shape[1]} columns")
print(f"      Deliveries : {deliveries.shape[0]:,} rows, {deliveries.shape[1]} columns")


# ── 2. CLEAN DATA ─────────────────────────────────────────────────────────────
print("\n[2/8] Cleaning data...")

# --- matches ---
matches = matches.dropna(subset=['winner'])
for col in ['team1', 'team2', 'winner', 'toss_winner']:
    matches[col] = matches[col].replace(TEAM_RENAME)
matches['date'] = pd.to_datetime(matches['date'], errors='coerce')
matches['year'] = matches['date'].dt.year.fillna(matches.get('season', 0)).astype(int)
if 'city' not in matches.columns:
    matches['city'] = matches.get('venue', pd.Series(['Unknown']*len(matches)))
matches['city'] = matches['city'].fillna('Unknown')
matches['toss_match_winner'] = matches['toss_winner'] == matches['winner']

# --- deliveries ---
for col in ['batting_team', 'bowling_team']:
    if col in deliveries.columns:
        deliveries[col] = deliveries[col].replace(TEAM_RENAME)
if 'extra_type' not in deliveries.columns and 'extras_type' in deliveries.columns:
    deliveries = deliveries.rename(columns={'extras_type': 'extra_type'})
deliveries['extra_type'] = deliveries.get('extra_type', pd.Series(['']*len(deliveries))).fillna('')

print(f"      Clean matches    : {len(matches):,}")
print(f"      Clean deliveries : {len(deliveries):,}")
print(f"      Seasons covered  : {matches['year'].min()} – {matches['year'].max()}")


# ── 3. CHART: TEAM WINS ───────────────────────────────────────────────────────
print("\n[3/8] Chart 1 — Team wins...")

team_wins = (matches.groupby('winner').size()
                    .sort_values(ascending=False)
                    .head(10)
                    .reset_index(name='wins'))

fig, ax = plt.subplots(figsize=(13, 6))
bars = sns.barplot(data=team_wins, x='winner', y='wins',
                   palette=PALETTE_BLUES, ax=ax)
for bar, val in zip(bars.patches, team_wins['wins']):
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 0.5, str(val),
            ha='center', va='bottom', fontsize=10, fontweight='bold')
ax.set_title('Most Wins by IPL Team (All Seasons)', fontsize=16, fontweight='bold', pad=14)
ax.set_xlabel('Team', fontsize=12)
ax.set_ylabel('Number of Wins', fontsize=12)
ax.set_xticklabels(ax.get_xticklabels(), rotation=35, ha='right', fontsize=10)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/01_team_wins.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/01_team_wins.png")


# ── 4. CHART: TOP RUN SCORERS ─────────────────────────────────────────────────
print("\n[4/8] Chart 2 — Top run scorers...")

top_bat = (deliveries.groupby('batsman')['batsman_runs']
                     .sum()
                     .sort_values(ascending=False)
                     .head(10)
                     .reset_index())
top_bat.columns = ['batsman', 'total_runs']

fours = (deliveries[deliveries['batsman_runs'] == 4]
         .groupby('batsman').size().rename('fours'))
sixes = (deliveries[deliveries['batsman_runs'] == 6]
         .groupby('batsman').size().rename('sixes'))
top_bat = top_bat.merge(fours, on='batsman', how='left') \
                 .merge(sixes, on='batsman', how='left') \
                 .fillna(0)

fig, ax = plt.subplots(figsize=(12, 7))
bars = sns.barplot(data=top_bat, y='batsman', x='total_runs',
                   palette=PALETTE_ORAN, ax=ax)
for bar, (_, row) in zip(bars.patches, top_bat.iterrows()):
    ax.text(bar.get_width() + 30, bar.get_y() + bar.get_height()/2,
            f"{int(row['total_runs'])} runs  |  {int(row['fours'])}×4  {int(row['sixes'])}×6",
            va='center', fontsize=9.5)
ax.set_title('Top 10 Run Scorers in IPL History', fontsize=16, fontweight='bold', pad=14)
ax.set_xlabel('Total Runs', fontsize=12)
ax.set_ylabel('')
ax.set_xlim(0, top_bat['total_runs'].max() * 1.28)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/02_top_batsmen.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/02_top_batsmen.png")


# ── 5. CHART: TOP WICKET TAKERS ───────────────────────────────────────────────
print("\n[5/8] Chart 3 — Top wicket takers...")

wkts = deliveries[(deliveries['is_wicket'] == 1) &
                  (deliveries['dismissal_kind'] != 'run out')]
top_bowl = (wkts.groupby('bowler').size()
                .sort_values(ascending=False)
                .head(10)
                .reset_index(name='wickets'))

fig, ax = plt.subplots(figsize=(12, 7))
bars = sns.barplot(data=top_bowl, y='bowler', x='wickets',
                   palette=PALETTE_GREEN, ax=ax)
for bar, val in zip(bars.patches, top_bowl['wickets']):
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
            str(int(val)), va='center', fontsize=10, fontweight='bold')
ax.set_title('Top 10 Wicket Takers in IPL History', fontsize=16, fontweight='bold', pad=14)
ax.set_xlabel('Total Wickets', fontsize=12)
ax.set_ylabel('')
ax.set_xlim(0, top_bowl['wickets'].max() * 1.15)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/03_top_bowlers.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/03_top_bowlers.png")


# ── 6. CHART: TOSS IMPACT ─────────────────────────────────────────────────────
print("\n[6/8] Chart 4 — Toss impact...")

toss_yes = matches['toss_match_winner'].sum()
toss_no  = len(matches) - toss_yes
pct      = round(toss_yes / len(matches) * 100, 1)

fig, axes = plt.subplots(1, 2, figsize=(13, 6))

# pie
axes[0].pie([toss_yes, toss_no],
            labels=[f'Won match\n({pct}%)', f'Lost match\n({100-pct}%)'],
            colors=[PALETTE_MAIN, '#e5e7eb'],
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2},
            textprops={'fontsize': 12})
axes[0].set_title(f'Does Winning Toss Help?\n({pct}% of toss winners win the match)',
                  fontsize=13, fontweight='bold')

# bat vs field
dec = matches['toss_decision'].value_counts()
axes[1].pie(dec.values,
            labels=[f'Chose to {d}\n({v} times)' for d, v in zip(dec.index, dec.values)],
            colors=[PALETTE_SEC, PALETTE_WARN],
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2},
            textprops={'fontsize': 12})
axes[1].set_title('Toss Decision — Bat or Field First?', fontsize=13, fontweight='bold')

plt.suptitle('Toss Analysis', fontsize=17, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/04_toss_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/04_toss_analysis.png")


# ── 7. CHART: SEASON TRENDS ───────────────────────────────────────────────────
print("\n[7/8] Chart 5 — Season trends...")

season = (matches.groupby('year')
                 .agg(total_matches=('id','count'),
                      unique_teams=('winner','nunique'))
                 .reset_index())

fig, ax1 = plt.subplots(figsize=(13, 6))
color1 = PALETTE_MAIN
ax1.bar(season['year'], season['total_matches'],
        color=color1, alpha=0.7, label='Total Matches', width=0.6)
ax1.set_xlabel('Season', fontsize=12)
ax1.set_ylabel('Total Matches', fontsize=12, color=color1)
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_xticks(season['year'])
ax1.set_xticklabels(season['year'], rotation=45)

ax2 = ax1.twinx()
ax2.plot(season['year'], season['unique_teams'],
         color=PALETTE_SEC, marker='o', linewidth=2.5,
         markersize=7, label='Teams that Won')
ax2.set_ylabel('Teams that Won at Least Once', fontsize=12, color=PALETTE_SEC)
ax2.tick_params(axis='y', labelcolor=PALETTE_SEC)

lines1 = mpatches.Patch(color=color1, alpha=0.7, label='Total Matches')
lines2 = mpatches.Patch(color=PALETTE_SEC, label='Teams that Won')
ax1.legend(handles=[lines1, lines2], loc='upper left')
ax1.set_title('IPL Season-Wise: Match Count & Team Diversity',
              fontsize=16, fontweight='bold', pad=14)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/05_season_trends.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/05_season_trends.png")


# ── 8. CHART: PLAYER OF THE MATCH ─────────────────────────────────────────────
print("\n[8/8] Chart 6 — Player of the Match awards...")

potm = (matches['player_of_match'].value_counts()
                                  .head(12)
                                  .reset_index())
potm.columns = ['player', 'awards']

fig, ax = plt.subplots(figsize=(13, 6))
palette = [PALETTE_MAIN if i == 0 else '#93c5fd' for i in range(len(potm))]
bars = sns.barplot(data=potm, x='player', y='awards',
                   palette=palette, ax=ax)
for bar, val in zip(bars.patches, potm['awards']):
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 0.15, str(int(val)),
            ha='center', va='bottom', fontsize=10, fontweight='bold')
ax.set_title('Most Player of the Match Awards in IPL',
             fontsize=16, fontweight='bold', pad=14)
ax.set_xlabel('Player', fontsize=12)
ax.set_ylabel('Awards', fontsize=12)
ax.set_xticklabels(ax.get_xticklabels(), rotation=35, ha='right', fontsize=10)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/06_player_of_match.png', dpi=150, bbox_inches='tight')
plt.close()
print("      Saved → outputs/06_player_of_match.png")


# ── 9. EXPORT CSVs FOR POWER BI ───────────────────────────────────────────────
print("\nExporting CSVs for Power BI...")

# cleaned matches
matches.to_csv(f'{OUTPUT_DIR}/powerbi_matches.csv', index=False)

# team wins
team_wins.to_csv(f'{OUTPUT_DIR}/powerbi_team_wins.csv', index=False)

# season summary
season.to_csv(f'{OUTPUT_DIR}/powerbi_season_summary.csv', index=False)

# top batsmen
top_bat.to_csv(f'{OUTPUT_DIR}/powerbi_top_batsmen.csv', index=False)

# top bowlers with economy
bowl_stats = (deliveries.groupby('bowler')
              .agg(wickets=('is_wicket','sum'),
                   balls=('ball','count'),
                   runs_conceded=('total_runs','sum'))
              .reset_index())
bowl_stats['economy'] = (
    bowl_stats['runs_conceded'] / (bowl_stats['balls'] / 6)
).round(2)
bowl_stats = (bowl_stats[bowl_stats['balls'] >= 120]
              .sort_values('wickets', ascending=False))
bowl_stats.to_csv(f'{OUTPUT_DIR}/powerbi_bowlers.csv', index=False)

# player of match
potm.to_csv(f'{OUTPUT_DIR}/powerbi_potm.csv', index=False)

print("      All CSVs saved to outputs/")


# ── 10. PRINT SUMMARY ─────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  ANALYSIS COMPLETE — KEY FINDINGS")
print("=" * 60)
print(f"\n  Total matches analysed  : {len(matches):,}")
print(f"  Total deliveries        : {len(deliveries):,}")
print(f"  Seasons covered         : {matches['year'].min()} – {matches['year'].max()}")
print(f"\n  Most successful team    : {team_wins.iloc[0]['winner']} ({int(team_wins.iloc[0]['wins'])} wins)")
print(f"  Top run scorer          : {top_bat.iloc[0]['batsman']} ({int(top_bat.iloc[0]['total_runs'])} runs)")
print(f"  Top wicket taker        : {top_bowl.iloc[0]['bowler']} ({int(top_bowl.iloc[0]['wickets'])} wickets)")
print(f"  Top POTM award          : {potm.iloc[0]['player']} ({int(potm.iloc[0]['awards'])} awards)")
print(f"  Toss win = match win    : {pct}% of the time")
print(f"\n  Charts saved            : outputs/01_team_wins.png ... 06_player_of_match.png")
print(f"  Power BI CSVs saved     : outputs/powerbi_*.csv")
print("\n  Open Power BI Desktop → Get Data → import each powerbi_*.csv")
print("=" * 60)
