#!/usr/bin/env bash
# 다섯 번째 키 정규화 결함(HLA 대립유전자 상태 열) 수정 후 전면 재계산.
# 재개 안전: 끝난 단계는 <단계>/.ok 를 보고 건너뛴다. 결과는 종전 폴더와 분리된 새 폴더에 쓴다.
#
# 단계마다 stdout 파일·읽는 경로·만드는 경로를 선언한다(2026-12-13 1차 실행에서 3단계가 이름 불일치로 실패).
#  1) 점검(preflight): 실행 전에 모든 입력이 디스크에 있거나 앞 단계가 만든다고 선언했는지 본다. 하나라도 아니면 아무것도 돌리지 않는다.
#  2) 입력이 없는 단계는 돌리지 않고 ⏭ 로 남긴다(앞 단계 실패의 연쇄).
#  3) 종료 코드 0이어도 선언한 출력이 없으면 ❌.
set -u
cd "$(dirname "$0")/.."            # .../work
P=/home/neojun6007/research/.venv/bin/python
R=results/2026-12-13_keyfix-rerun
RC=data/rec_xlsx_cache
D2=data/dip_xlsx_cache
DA=data/dip_xlsx_all
T0=$(date +%s)
log(){ echo "[$(date +%H:%M:%S) +$(( $(date +%s) - T0 ))s] $*"; }

# 단계 사이에 넘기는 파일 — 생산자와 소비자가 같은 변수를 쓴다
CDA=$R/change-dates-all/rec_change_dates_all_out.txt
SG=$R/single
SG_OUT=$SG/cpic_recommendation_drift_out.txt           # combine_denominator.py 가 이 이름으로 읽는다
PILOT=$SG/cpic_phenotype_drift_pilot.tsv               # patient_level_impact.py 가 이 이름으로 읽는다
PI_REC=$R/patient-impact/patient_impact_recommendation.tsv

MODE=check; BAD=0; NFAIL=0; NSKIP=0
declare -A MADE=() STAT=(); ORDER=()

# step <이름> <stdout 파일> "<읽는 경로…>" "<만드는 경로…>" <명령…>
step(){
  local name=$1 out=$2 needs=$3 makes=$4 p miss=""; shift 4
  if [ "$MODE" = check ]; then
    for p in $needs; do
      [ -e "$p" ] || [ -n "${MADE[$p]:-}" ] || { echo "PREFLIGHT ✗ $name: 입력 $p — 디스크에 없고 앞 단계도 만들지 않는다"; BAD=1; }
    done
    for p in $out $makes; do MADE[$p]=$name; done
    return
  fi
  ORDER+=("$name")
  if [ -f "$R/$name/.ok" ]; then
    for p in $out $makes; do [ -e "$p" ] || miss="$miss $p"; done
    if [ -z "$miss" ]; then STAT[$name]="✅ (앞 실행)"; log "SKIP $name (이미 끝남)"; return; fi
    log "REDO $name — .ok 는 있지만 출력 없음:$miss"; rm -f "$R/$name/.ok"; miss=""
  fi
  for p in $needs; do
    if [ ! -e "$p" ]; then
      STAT[$name]="⏭ 건너뜀 — 입력 없음: $p"; NSKIP=$((NSKIP+1)); log "SKIP $name — 입력 없음: $p"; return
    fi
  done
  mkdir -p "$R/$name" "$(dirname "$out")"
  log "START $name"
  if "$@" > "$out" 2>&1; then
    for p in $makes; do [ -e "$p" ] || miss="$miss $p"; done
    if [ -z "$miss" ]; then touch "$R/$name/.ok"; STAT[$name]="✅"; log "OK   $name"; return; fi
    STAT[$name]="❌ 종료 0이지만 선언한 출력 없음:$miss"
  else
    STAT[$name]="❌ 실패 — 로그: $out"
  fi
  NFAIL=$((NFAIL+1)); log "FAIL $name — ${STAT[$name]}"; tail -n 5 "$out"
}

plan(){
  step change-dates-all "$CDA" "$RC" "$R/change-dates-all/rec_change_dates.tsv" \
    $P -I -u scripts/rec_change_dates.py --cache $RC --out $R/change-dates-all --drugs all
  step discard-conditions $R/discard-conditions/release_patient_weight_out.txt "$CDA $RC $D2" "" \
    $P -I -W ignore scripts/release_patient_weight.py \
    --out-txt "$CDA" --rec-cache $RC --dip-cache $D2 --out $R/discard-conditions
  # 표현형 층은 키 결함과 무관하지만 patient-impact 의 입력이라 같은 폴더에 만든다(1차 실행에서 빠진 단계)
  step phenotype-pilot $SG/cpic_phenotype_drift_pilot_out.txt "$D2" "$PILOT" \
    $P -I -W ignore scripts/cpic_phenotype_drift_pilot.py --cache $D2 --out $SG
  step single "$SG_OUT" "$RC $D2" "$SG/cpic_recommendation_drift_B.tsv $SG/cpic_recommendation_transitions.tsv" \
    $P -I -W ignore scripts/cpic_recommendation_drift.py --cache $RC --dip-cache $D2 --out $SG
  step multigene $R/multigene/multigene_out.txt "$RC $D2" "$R/multigene/multigene_summary.tsv" \
    $P -I -W ignore scripts/cpic_multigene_drift.py --rec-cache $RC --dip-cache $D2 --out $R/multigene
  step denominator $R/denominator/combine_denominator_out.txt "$SG_OUT $R/multigene/multigene_summary.tsv" "" \
    $P -I scripts/combine_denominator.py --single $SG --multi $R/multigene --out $R/denominator
  step patient-impact $R/patient-impact/patient_level_impact_out.txt \
    "$PILOT $SG/cpic_recommendation_drift_B.tsv $SG/cpic_recommendation_transitions.tsv" "$PI_REC" \
    $P -I scripts/patient_level_impact.py --in $SG --out $R/patient-impact
  step individual-level $R/individual-level/individual-level_out.txt "$RC $DA $PI_REC" \
    "$R/individual-level/individual_summary.tsv" \
    $P -I -W ignore scripts/individual_level_validation.py --rec-cache $RC \
    --dip-cache $DA --out $R/individual-level --n 50000 --compare "$PI_REC"
  step synthesis-all-releases $R/synthesis-all-releases/synthesis-all-releases_out.txt "$RC $DA" "" \
    $P -I -W ignore -u scripts/synthesis_all_releases.py --rec-cache $RC \
    --dip-cache $DA --out $R/synthesis-all-releases
  step rec-gap $R/rec-gap/rec-gap_out.txt "$RC" "$R/rec-gap/rec_gap_keys.tsv" \
    $P -I -W ignore scripts/rec_gap_keys.py --cache $RC --out $R/rec-gap
  step indication-divergence $R/indication-divergence/indication-divergence_out.txt "$RC" "" \
    $P -I -W ignore scripts/cpic_indication_divergence.py --cache $RC \
    --date 2026-10-26 --out $R/indication-divergence
}

plan
if [ "$BAD" = 1 ]; then log "PREFLIGHT 실패 — 아무 단계도 돌리지 않았다"; exit 2; fi
log "PREFLIGHT 통과"
MODE=run; plan
log "ALL STEPS ATTEMPTED (실패 $NFAIL, 건너뜀 $NSKIP)"
{
  if [ $((NFAIL + NSKIP)) -eq 0 ]; then echo "# 키 수정 후 재계산 — 끝났다, 전 단계 성공 ($(date '+%F %H:%M'))"
  else echo "# 키 수정 후 재계산 — 끝났다, **실패 $NFAIL · 건너뜀 $NSKIP** ($(date '+%F %H:%M'))"; fi
  echo
  echo "단계별 상태:"
  for n in "${ORDER[@]}"; do echo "  $n: ${STAT[$n]}"; done
  echo
  echo "## 다음 세션이 할 일"
  echo "1. 각 단계 _out.txt 의 값을 종전 폴더(2026-12-13_*)와 대조한다."
  echo "2. 바뀐 값을 cpic-drift_writeup.md · _claims.md · _report.md 에 반영한다."
  echo "3. 키 정규화 결함을 4건 → 5건으로 고친다 (writeup §7.4-2)."
  echo "4. '구조 개편 의심' 깃발에 참양성이 없다는 것을 한계 5에 쓴다."
  echo "5. verify_closure.py TRACE 를 새 값으로 갱신하고 돌린다."
} > "$R/DONE.txt"
log "DONE.txt 썼다"
[ $((NFAIL + NSKIP)) -eq 0 ]
