# Marvel Rivals Tier List Predictor

An unsupervised ML pipeline that predicts hero tiers in Marvel Rivals
using real game stats for all 40 heroes.

> **Data note:** the community Marvel Rivals API (marvelrivalsapi.com) this
> project was built on is no longer maintained. The pipeline now runs from
> a snapshot of the stats collected in June 2026, saved in `data/`.
> The collection code is kept so you can see how the data was gathered.

## How it works

1. **Data Collection** (`collect.py`): fetched hero metadata and per-hero
   stats from the API with rate limit handling (429 backoff and retry) and
   URL encoding for names like "cloak & dagger"
2. **Feature Engineering** (`features.py`): winrate, KDA, and
   damage/healing/damage-taken per minute and per match
3. **Modeling** (`model.py`): normalizes damage, healing and damage taken
   within each role (z-scores by role), then runs KMeans (k=5) and maps
   clusters to S/A/B/C/D tiers by average cluster winrate
4. **Dashboard** (`app.py`): Streamlit app showing hero cards by tier,
   with role and winrate, filterable by role

## Key insight
Pure stat-based clustering captures role archetypes well but
underrates utility-heavy heroes like Rocket Raccoon and Storm,
whose value comes from ability kit impact rather than raw stats.
This is a known limitation of stat-only ML approaches for hero
tier prediction.

## Run locally
No API key needed: the app runs from the data snapshot in `data/`.
```bash
git clone https://github.com/euvrain/marvel-rivals-champ-tier-list-predictor.git
cd marvel-rivals-champ-tier-list-predictor
pip install -r requirements.txt
python3 run.py            # re-cluster the snapshot and launch the dashboard
```
Or step by step:
```bash
python3 model.py          # cluster into tiers -> data/hero_tiers.csv
streamlit run app.py      # launch dashboard
```
`python3 run.py --collect` runs the full pipeline from the API. It only
works if the API comes back, and it won't overwrite the snapshot if the
API returns nothing.

## Project structure
```
├── collect.py      # API data collection (API now offline)
├── features.py     # feature engineering
├── model.py        # role normalization + KMeans clustering
├── app.py          # Streamlit dashboard
├── run.py          # pipeline runner
└── data/
    ├── raw_heros.csv     # hero metadata (name, role, ...)
    ├── features.csv      # engineered features, 40 heroes
    └── hero_tiers.csv    # model output with tiers
```

## Tech stack
Python, pandas, scikit-learn, Streamlit
