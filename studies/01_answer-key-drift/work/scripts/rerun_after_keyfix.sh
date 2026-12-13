#!/usr/bin/env bash
# 다섯 번째 키 정규화 결함(HLA 대립유전자 상태 열) 수정 후 전면 재계산.
# 재개 안전: 끝난 단계는 <단계>/.ok 를 보고 건너뛴다. 결과는 종전 폴더와 분리된 새 폴더에 쓴다.
set -u
cd "$(dirname "$0")/.."            # .../work
P=/home/neojun6007/research/.venv/bin/python
R=results/2026-12-13_keyfix-rerun
RC=data/rec_xlsx_cache
D2=data/dip_xlsx_cache
DA=data/dip_xlsx_all
T0=$(date +%s)
log(){ echo "[$(date +%H:%M:%S) +$(( $(date +%s) - T0 ))s] $*"; }

step(){                            # step <이름> <명령...>
  local name=$1; shift
  if [ -f "$R/$name/.ok" ]; then log "SKIP $name (이미 끝남)"; return; fi
  mkdir -p "$R/$name"
  log "START $name"
  if "$@" > "$R/$name/${name}_out.txt" 2>&1; then
    touch "$R/$name/.ok"; log "OK   $name"
  else
    log "FAIL $name — 로그: $R/$name/${name}_out.txt"; tail -n 5 "$R/$name/${name}_out.txt"
  fi
}

step change-dates-all $P -I -u scripts/rec_change_dates.py --cache $RC \
    --out $R/change-dates-all --drugs all
step discard-conditions $P -I -W ignore scripts/release_patient_weight.py \
    --out-txt $R/change-dates-all/rec_change_dates_all_out.txt \
    --rec-cache $RC --dip-cache $D2 --out $R/discard-conditions
step single $P -I -W ignore scripts/cpic_recommendation_drift.py --cache $RC \
    --dip-cache $D2 --out $R/single
step multigene $P -I -W ignore scripts/cpic_multigene_drift.py --rec-cache $RC \
    --dip-cache $D2 --out $R/multigene
step denominator $P -I scripts/combine_denominator.py --single $R/single \
    --multi $R/multigene --out $R/multigene
step patient-impact $P -I scripts/patient_level_impact.py --in $R/single --out $R/patient-impact
step individual-level $P -I -W ignore scripts/individual_level_validation.py --rec-cache $RC \
    --dip-cache $DA --out $R/individual-level --n 50000 \
    --compare $R/patient-impact/patient_impact_recommendation.tsv
step synthesis-all-releases $P -I -W ignore -u scripts/synthesis_all_releases.py --rec-cache $RC \
    --dip-cache $DA --out $R/synthesis-all-releases
step rec-gap $P -I -W ignore scripts/rec_gap_keys.py --cache $RC --out $R/rec-gap
step indication-divergence $P -I -W ignore scripts/cpic_indication_divergence.py --cache $RC \
    --date 2026-10-26 --out $R/indication-divergence

log "ALL STEPS ATTEMPTED"
{
  echo "# 키 수정 후 재계산 — 끝났다 ($(date '+%F %H:%M'))"
  echo
  echo "단계별 상태:"
  for d in "$R"/*/; do
    n=$(basename "$d"); [ -f "$d/.ok" ] && echo "  ✅ $n" || echo "  ❌ $n (로그 확인)"
  done
  echo
  echo "## 다음 세션이 할 일"
  echo "1. 각 단계 _out.txt 의 값을 종전 폴더(2026-12-13_*)와 대조한다."
  echo "2. 바뀐 값을 cpic-drift_writeup.md · _claims.md · _report.md 에 반영한다."
  echo "3. 키 정규화 결함을 4건 → 5건으로 고친다 (writeup §7.4-2)."
  echo "4. '구조 개편 의심' 깃발에 참양성이 없다는 것을 한계 5에 쓴다."
  echo "5. verify_closure.py TRACE 를 새 값으로 갱신하고 돌린다."
} > "$R/DONE.txt"
log "DONE.txt 썼다"
