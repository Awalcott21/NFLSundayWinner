import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load historical game data
data = pd.read_csv('nfl_games.csv')

# Compute team averages
teams = pd.unique(data[['home_team_home', 'away_team_home']].values.ravel())
team_stats = {}
for team in teams:
    home_games = data[data['home_team_home'] == team]
    away_games = data[data['away_team_home'] == team]
    
    avg_yards = (home_games['yards_gained_home'].sum() + away_games['yards_gained_away'].sum()) / (len(home_games) + len(away_games))
    avg_turnovers = (home_games['turnover_home'].sum() + away_games['turnover_away'].sum()) / (len(home_games) + len(away_games))
    
    team_stats[team] = {'avg_yards': avg_yards, 'avg_turnovers': avg_turnovers}

# Train Random Forest on historical stats
X = data[['yards_gained_home', 'yards_gained_away', 'turnover_home', 'turnover_away']]
y = data['home_win']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"Training Accuracy: {accuracy_score(y_test, y_pred):.2f}\n")

# Upcoming games (just names)
upcoming_games = [
    {'home': 'Steelers', 'away': 'Vikings'},
    {'home': 'Bills', 'away': 'Saints'},
    {'home': 'Titans', 'away': 'Texans'},
    {'home': 'Chiefs', 'away': 'Broncos'},
    {'home': 'Packers', 'away': 'Bears'},
    {'home': 'Cowboys', 'away': 'Giants'},
    {'home': 'Ravens', 'away': 'Browns'},
    {'home': 'Eagles', 'away': 'Jets'}
]

# Build feature matrix for all games
features = []
for game in upcoming_games:
    home = team_stats[game['home']]
    away = team_stats[game['away']]
    features.append([home['avg_yards'], away['avg_yards'], home['avg_turnovers'], away['avg_turnovers']])

input_data = pd.DataFrame(features, columns=['yards_gained_home','yards_gained_away','turnover_home','turnover_away'])

# Predict all games at once
predictions = model.predict(input_data)
probabilities = model.predict_proba(input_data)

# Display results
print("Upcoming Sunday Predictions:\n")
for i, game in enumerate(upcoming_games):
    predicted_winner = game['home'] if predictions[i] == 1 else game['away']
    proba = probabilities[i]
    print(f"{game['home']} vs {game['away']}")
    print(f"Predicted Winner: {predicted_winner}")
    print(f"Win Probabilities -> Home: {proba[1]:.2f}, Away: {proba[0]:.2f}\n")
