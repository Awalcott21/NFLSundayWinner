import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load historical game data
data = pd.read_csv('nfl_games.csv')

def compute_team_stats_efficient(data):
    """More efficient way to calculate team averages"""
    teams = pd.unique(data[['home_team_home', 'away_team_home']].values.ravel())
    team_stats = {}
    
    for team in teams:
        home_games = data[data['home_team_home'] == team]
        away_games = data[data['away_team_home'] == team]
        
        total_games = len(home_games) + len(away_games)
        if total_games > 0:  # Prevents division by zero
            avg_yards = (home_games['yards_gained_home'].sum() + away_games['yards_gained_away'].sum()) / total_games
            avg_turnovers = (home_games['turnover_home'].sum() + away_games['turnover_away'].sum()) / total_games
            team_stats[team] = {'avg_yards': avg_yards, 'avg_turnovers': avg_turnovers}
        else:
            print(f"Warning: No games found for {team}")
            team_stats[team] = {'avg_yards': 0.0, 'avg_turnovers': 0.0}
    
    return team_stats

# Calculate team statistics (THIS WAS MISSING!)
team_stats = compute_team_stats_efficient(data)

# Train Random Forest model
X = data[['yards_gained_home', 'yards_gained_away', 'turnover_home', 'turnover_away']]
y = data['home_win']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
print(f"Training Accuracy: {accuracy_score(y_test, y_pred):.2f}\n")

# Load upcoming games
upcoming = pd.read_csv('upcoming_games.csv')
features = []

for _, row in upcoming.iterrows():
    home = team_stats[row['home']]
    away = team_stats[row['away']]
    features.append([home['avg_yards'], away['avg_yards'], home['avg_turnovers'], away['avg_turnovers']])

input_data = pd.DataFrame(features, columns=['yards_gained_home','yards_gained_away','turnover_home','turnover_away'])

# Predict all upcoming games
predictions = model.predict(input_data)
probabilities = model.predict_proba(input_data)

# Display predictions
print("Upcoming Sunday Predictions:\n")
for i, row in upcoming.iterrows():
    predicted_winner = row['home'] if predictions[i] == 1 else row['away']
    proba = probabilities[i]
    print(f"{row['home']} vs {row['away']}")
    print(f"Predicted Winner: {predicted_winner}")
    print(f"Win Probabilities -> Home: {proba[1]:.2f}, Away: {proba[0]:.2f}\n")