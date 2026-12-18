# Marvel Rivals Tier List Predictor

**Clusters all 40 Marvel Rivals heroes into S to D tiers with KMeans on role-normalized game stats, shown in a Streamlit dashboard.**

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
2. **Feature Engineering** (`features.py`): 9 features per hero:
   `winrate`, `kda`, `hit_rate`, `dmg_per_min`, `heal_per_min`,
   `dmg_taken_per_min`, `dmg_per_match`, `heal_per_match`,
   `dmg_taken_per_match`. It reads `data/raw_hero_stats.csv`, which only
   `collect.py` creates, so it runs only in `--collect` mode. The snapshot
   already includes its output, `data/features.csv`.
3. **Modeling** (`model.py`): z-scores damage, healing and damage taken
   per minute within each role, then clusters on 6 features (`winrate`,
   `kda`, `hit_rate` and the 3 role-normalized stats) with KMeans (k=5) and
   maps clusters to S/A/B/C/D tiers by average cluster winrate
4. **Dashboard** (`app.py`): Streamlit app showing hero cards by tier,
   with role and winrate, filterable by role

## Results
From `python3 model.py` on the June 2026 snapshot:
- Tier sizes: S 10, A 7, B 8, C 3, D 12
- Silhouette score: 0.162. That's weak separation, so heroes near cluster
  edges could easily land in the next tier.

## Key insight
Pure stat-based clustering captures role archetypes well but
underrates utility-heavy heroes like Rocket Raccoon and Storm,
whose value comes from ability kit impact rather than raw stats.
This is a known limitation of stat-only ML approaches for hero
tier prediction.

## How to run
About 2 minutes. No API key needed: everything runs from the data snapshot in `data/`.
```bash
git clone https://github.com/euvrain/marvel-rivals-champ-tier-list-predictor.git
cd marvel-rivals-champ-tier-list-predictor
python3 -m venv .venv && source .venv/bin/activate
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
    ├── raw_heros.csv     # hero metadata (name, role, image, ...)
    ├── features.csv      # engineered features, 40 heroes
    └── hero_tiers.csv    # model output with tiers
```

## Tech stack
Python, pandas, scikit-learn, Streamlit
