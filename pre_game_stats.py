import pandas as pd

# Load historical game data
data = pd.read_csv('nfl_games.csv')

# List of all teams
teams = pd.unique(data[['home_team_home', 'away_team_home']].values.ravel())

# Compute season averages per team
team_stats = {}

for team in teams:
    # Select games where the team played
    home_games = data[data['home_team_home'] == team]
    away_games = data[data['away_team_home'] == team]
    
    # Compute averages for features
    avg_yards = (home_games['yards_gained_home'].sum() + away_games['yards_gained_away'].sum()) / (len(home_games) + len(away_games))
    avg_turnovers = (home_games['turnover_home'].sum() + away_games['turnover_away'].sum()) / (len(home_games) + len(away_games))
    
    # Save to dictionary
    team_stats[team] = {
        'avg_yards': avg_yards,
        'avg_turnovers': avg_turnovers
    }

# Example: print pre-game stats for Steelers
print("Pre-game averages:")
for team, stats in team_stats.items():
    print(f"{team}: Yards Avg={stats['avg_yards']:.1f}, Turnovers Avg={stats['avg_turnovers']:.1f}")
