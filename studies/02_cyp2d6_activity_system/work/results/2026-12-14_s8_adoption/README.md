# S8 — 선행 활성표를 채택하면 등급 배정이 얼마나 달라지나 (2026-12-14)

규칙(실행 전 고정): [RULES.md](RULES.md) · 스크립트 `work/scripts/s8_adoption.py`

```bash
cd /home/neojun6007/research/.worktrees/cyp2d6-activity-system
PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
  /home/neojun6007/research/.venv/bin/python \
  studies/02_cyp2d6_activity_system/work/scripts/s8_adoption.py
```

출력: `s8_reclass.tsv`(표×집단), `s8_direction.tsv`(방향표), `s8_invariant.tsv`(불변 질량), `s8_out.txt`.

## 결과

활성표 7종(CPIC 기준선 제외) × 인구집단 9종. 표가 덮지 않는 대립유전자는 CPIC 값을 그대로 둔다(RULES §3).

| 표 (기질) | 덮는 대립유전자 | 재분류율 범위 | 최대 집단 |
|---|---|---|---|
| Abduljalil2010 (덱스트로메토르판) | 3 | 0.056 ~ 0.298 | Near Eastern |
| CEPAM_Klima2026 (타목시펜) | 26 | 0.074 ~ 0.360 | East Asian |
| Frederiksen2021 (테다티옥세틴) | 5 | 0.025 ~ 0.213 | African American |
| Frederiksen2021 (보티옥세틴) | 4 | 0.026 ~ 0.206 | African American |
| **Frederiksen2023 (브렉스피프라졸)** | 7 | **0.162 ~ 0.462** | Near Eastern |
| Haslemo2019 (벤라팍신 TDM) | 3 | 0.025 ~ 0.167 | Near Eastern |
| Jukic2021 (리스페리돈 등 TDM) | 3 | 0.025 ~ 0.162 | Near Eastern |

**표 선택이 집단 간 순서를 바꾼다.** CEPAM은 East Asian(0.360)이 가장 높지만, 대립유전자를
3~7종만 덮는 TDM·popPK 표 다섯에서는 East Asian이 **가장 낮은 축**(0.025)이고 Near Eastern·
African American이 높다. East Asian의 재분류 질량은 `*10` 하나에 몰려 있는데(S5에서 0.383/0.411),
`*10` 값이 CPIC 0.25와 가까운 표에서는 그 질량이 통째로 사라지기 때문이다.

**어느 표를 써도 CPIC와 범주가 같은 질량은 집단마다 0.495~0.766**이다(Near Eastern 0.495,
Oceanian 0.766). 즉 표 선택에 둔감한 영역이 절반을 넘는다. 빈도표의 대립유전자 124종 중
**52종은 어느 집단에서도 재분류에 관여하지 않는다** — 집단별 최대 빈도가 모두 0.043 이하다
(선행 표가 그 대립유전자를 덮지 않아 CPIC 값이 그대로 남고, 디플로타입 질량도 작기 때문이다).

**일치 검사(RULES §7-5).** CEPAM 행은 0.074~0.360으로 S5의 0.085~0.411과 집단 순서가 같고 값이
조금 낮다. 차이는 처리 방식의 몫이다 — S5는 CEPAM이 덮지 않는 대립유전자를 버리고 재정규화했고,
여기서는 그 자리에 CPIC 값을 채운다. 장치는 같은 답을 준다.

## 한계

RULES §8 그대로다. 핵심은 둘이다. (a) 표마다 1.0의 정의가 달라 **표 사이의 값 비교에는 쓸 수 없다**
— 여기서 재는 것은 "그 표를 채택했을 때의 배정"뿐이다. (b) HWE·대립유전자 독립 가정 위의 가상
디플로타입 분포이고, 관측 분포가 아니다.
