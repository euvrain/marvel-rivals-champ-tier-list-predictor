"""
run.py
------
Runs the Marvel Rivals Tier List Predictor pipeline.

Default (snapshot mode): the Marvel Rivals API is offline, so this
re-clusters the saved features in data/ and launches the dashboard:
  1. model.py  - cluster heroes into S/A/B/C/D tiers
  2. app.py    - launch Streamlit dashboard

Full mode (python3 run.py --collect) also runs collect.py and
features.py first. It only works if the API comes back online, and
collect.py will not overwrite the snapshot if the API returns nothing.

Usage: python3 run.py [--collect]
"""

import subprocess
import sys

collect_steps = [
    ("collecting hero stats...",   ["python3", "collect.py"]),
    ("engineering features...",    ["python3", "features.py"]),
]
core_steps = [
    ("training model...",          ["python3", "model.py"]),
    ("launching dashboard...",     ["streamlit", "run", "app.py"]),
]

steps = (collect_steps if "--collect" in sys.argv else []) + core_steps

for message, command in steps:
    print(f"\n{'='*40}")
    print(message)
    print('='*40)
    result = subprocess.run(command)
    if result.returncode != 0:
        print(f"error: {command[-1]} failed, stopping pipeline")
        break
