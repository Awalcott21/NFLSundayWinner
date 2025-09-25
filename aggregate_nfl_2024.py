import pandas as pd

# Input and output files
INPUT_FILE = "pbp-2024"  # your NFLsavant play-by-play CSV
OUTPUT_FILE = "nfl_games.csv"

# Load raw play-by-play CSV
pbp = pd.read_csv(INPUT_FILE)

# Keep relevant columns (adjust names if needed)
pbp = pbp[['game_id', 'home_team', 'away_team', 'posteam', 
           'yards_gained', 'turnover', 'penalty', 'home_score', 'away_score', 'game_date']]

# Aggregate stats by game and team
game_stats = pbp.groupby(['game_id', 'posteam']).agg({
    'yards_gained': 'sum',
    'turnover': 'sum',
    'penalty': 'sum',
    'home_score': 'max',
    'away_score': 'max',
    'home_team': 'first',
    'away_team': 'first',
    'game_date': 'first'
}).reset_index()

# Split into home and away stats
home_stats = game_stats[game_stats['posteam'] == game_stats['home_team']].copy()
away_stats = game_stats[game_stats['posteam'] == game_stats['away_team']].copy()

# Merge home and away stats to one row per game
merged = pd.merge(home_stats, away_stats, on='game_id', suffixes=('_home', '_away'))

# Add target column
merged['home_win'] = (merged['home_score_home'] > merged['away_score_home']).astype(int)

# Select necessary columns
final_df = merged[['game_id', 'game_date_home', 'home_team_home', 'away_team_home',
                   'home_score_home', 'away_score_home', 'home_win',
                   'yards_gained_home', 'yards_gained_away',
                   'turnover_home', 'turnover_away']]

# Save to CSV
final_df.to_csv(OUTPUT_FILE, index=False)
print(f"Finished! Cleaned NFL game data saved to {OUTPUT_FILE}")
