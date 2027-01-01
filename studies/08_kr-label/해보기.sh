#!/bin/bash
# 두 논문 해 보기. 사용: bash 해보기.sh 조회 <약> | 모델 <약> | 채점 [<약>] | 흉내 <dili|dict|ae>
D=$(cd "$(dirname "$0")" && pwd); PY="$D/venv/bin/python -I"
export HF_HUB_OFFLINE=1 TRANSFORMERS_VERBOSITY=error
case "$1" in
  조회) shift; exec $PY "$D/onsides/lookup.py" "$@";;
  모델) shift; exec $PY "$D/onsides/run_label.py" "$@";;
  채점) if [ -n "$2" ]; then exec $PY "$D/onsides/tac_score.py" label "$2"; else exec $PY "$D/onsides/tac_score.py" table; fi;;
  흉내) case "$2" in
       dili) exec python3 -I "$D/askfdalabel/code/step6_check.py" "$D/askfdalabel/data";;
       dict) exec python3 -I "$D/askfdalabel/code/step6_dict.py" "$D/askfdalabel/data_dict";;
       ae)   exec python3 -I "$D/askfdalabel/code/step6_ae.py" "$D/askfdalabel/data_ae";;
       *) echo "dili, dict, ae 중 하나를 적어라"; exit 1;;
     esac;;
  *) sed -n 2p "$0"; exit 1;;
esac
