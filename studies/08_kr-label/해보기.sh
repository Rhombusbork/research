#!/bin/bash
# 두 논문 해 보기. 사용: bash 해보기.sh 조회 <약> | 모델 <약> | 채점 | 채점 <약>
D=$(cd "$(dirname "$0")" && pwd); PY="$D/venv/bin/python -I"
export HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error
case "$1" in
  조회) shift; exec $PY "$D/onsides/lookup.py" "$@";;
  모델) shift; exec $PY "$D/onsides/run_label.py" "$@";;
  채점) if [ -n "$2" ]; then exec $PY "$D/onsides/tac_score.py" label "$2"; else exec $PY "$D/onsides/tac_score.py" table; fi;;
  *) sed -n 2p "$0"; exit 1;;
esac
