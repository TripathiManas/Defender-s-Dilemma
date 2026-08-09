# Defender's Dilemma

A decision-theoretic framework for evaluating defensive actions in football. Given a game state, should a defender **tackle** or **contain**?

This project builds two XGBoost models — a tackle success classifier and a containment outcome regressor — then combines them into an expected-value decision engine that recommends the optimal defensive action.

## Approach

1. **Data collection** — ~460k events across 4 competitions from StatsBomb open data (Euro 2020, 2018 World Cup, La Liga 2020/21, Premier League 2015/16)
2. **Feature engineering** — expected threat (xT) grid values, geometric features (distance/angle to goal), possession direct speed, play pattern encoding
3. **Tackle success model** — XGBClassifier with randomized hyperparameter search; predicts P(tackle success) given game state
4. **Containment model** — XGBRegressor predicting ΔxT (change in threat) when a defender applies pressure without committing
5. **Decision engine** — compares EV(tackle) vs EV(contain) to recommend the action with lower expected threat conceded

## Project Structure

```
├── notebooks/
│   └── defenders_dilemma.ipynb   # full pipeline: data → features → models → decisions
├── src/
│   └── fetch_statsbomb_data.py   # standalone data download script
├── figures/                      # generated plots (gitignored)
├── requirements.txt
└── LICENSE
```

## Quickstart

```bash
pip install -r requirements.txt
```

Run `notebooks/defenders_dilemma.ipynb` end-to-end in Google Colab or locally. Cell 1 downloads the data (~15 min), subsequent cells handle feature engineering, model training, and decision analysis.

## Data

Uses [StatsBomb open data](https://github.com/statsbomb/open-data) under their terms of use. Raw event CSVs are generated at runtime and not committed to the repo.

## License

MIT
