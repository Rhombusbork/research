#!/bin/zsh
# Waits for step 1 to land index.json, then runs every scripted step (2,3,4).
# Step 5 needs the model; step 6 runs after answers.json exists.
cd "$(dirname "$0")/.."
for i in {1..120}; do [[ -f data/index.json ]] && break; sleep 10; done
[[ -f data/index.json ]] || { echo "step1 never finished"; exit 1; }
set -e
python3 -I code/step2_organize.py data
python3 -I code/step3_retrieve.py data
python3 -I code/step4_augment.py data
echo "SCRIPTED STEPS DONE — waiting on step 5 (model)"
