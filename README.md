# NFL Game Predictor

** A machine learning project to predict this upcoming Sunday NFL winners with probabilities.**

--- 

## Project Overview

This project is apart of my learning journey in Machine Learning in Python. After, a couple modules on FreeCodeCamp I decided to dive right in and see if I could build something. Here it is a NFL predictor that forecasts which team will win and the probability for each game.

Using historical game data, features such as total offensive yards and turnovers, and a Random Forest model, the script outputs predictions for upcoming Sunday match-ups.


---
## Sample Predictions for 9/28/25

awalcott@DESKTOP-JTGUDKV MINGW64 ~/Desktop/NFLSundayWinner (main)
$ C:/Users/awalcott/Desktop/NFLSundayWinner/.venv/Scripts/python.exe c:/Users/awalcott/Desktop/NFLSundayWinner/predictor.py
Training Accuracy: 1.00

Upcoming Sunday Predictions:

Seahawks vs Cardinals
Predicted Winner: Seahawks
Win Probabilities -> Home: 0.96, Away: 0.04

Steelers vs Vikings
Predicted Winner: Steelers
Win Probabilities -> Home: 0.72, Away: 0.28

Falcons vs Commanders
Predicted Winner: Falcons
Win Probabilities -> Home: 0.88, Away: 0.12

Bills vs Saints
Predicted Winner: Bills
Win Probabilities -> Home: 0.54, Away: 0.46

Lions vs Browns
Predicted Winner: Lions
Win Probabilities -> Home: 0.95, Away: 0.05

Titans vs Texans
Predicted Winner: Titans
Win Probabilities -> Home: 0.79, Away: 0.21

Patriots vs Panthers
Predicted Winner: Panthers
Win Probabilities -> Home: 0.41, Away: 0.59

Chargers vs Giants
Predicted Winner: Chargers
Win Probabilities -> Home: 0.98, Away: 0.02

Eagles vs Buccaneers
Predicted Winner: Buccaneers
Win Probabilities -> Home: 0.15, Away: 0.85

Rams vs Colts
Predicted Winner: Rams
Win Probabilities -> Home: 0.98, Away: 0.02

49ers vs Jaguars
Predicted Winner: 49ers
Win Probabilities -> Home: 0.52, Away: 0.48

Chiefs vs Ravens
Predicted Winner: Ravens
Win Probabilities -> Home: 0.00, Away: 1.00

Raiders vs Bears
Predicted Winner: Bears
Win Probabilities -> Home: 0.10, Away: 0.90

Cowboys vs Packers
Predicted Winner: Cowboys
Win Probabilities -> Home: 0.99, Away: 0.01

Dolphins vs Jets
Predicted Winner: Jets
Win Probabilities -> Home: 0.29, Away: 0.71

Bengals vs Broncos
Predicted Winner: Broncos
Win Probabilities -> Home: 0.49, Away: 0.51

*(Note: These are sample outputs from the model - not live predictions.)*
---

## Key Features

- **Machine Learning Model**: Random Forest Classifier for robust predictions
- **Historical Data Analysis**: Computes team averages from past performance
- **Probability Estimates**: Provides win probabilities for both teams
- **Easy Setup**: Simple CSV data format and Python environment

---

## How to Use

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Awalcott21/NFLSundayWinner.git
   cd NFLSundayWinner
   ```

2. **Set up virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install pandas scikit-learn numpy matplotlib
   ```

4. **Run predictions**:
   ```bash
   python predictor.py
   ```

---

## Future Improvements

- Add more historical seasons of data
- Include additional features (weather, injuries, betting lines)
- Implement different ML algorithms for comparison
- Add real-time data integration
- Create a web interface for predictions

---

## Contributing

Feel free to fork this project and submit pull requests for improvements!

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

*Built as part of my machine learning journey following FreeCodeCamp modules. Go team!* 🏈
