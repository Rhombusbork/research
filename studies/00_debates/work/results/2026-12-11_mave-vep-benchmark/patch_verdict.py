#!/usr/bin/env python3
"""reviewer(ae23968…) 지적 반영 패치. 모든 치환은 원문이 정확히 한 번 나와야 통과한다."""
import pathlib, sys

P = pathlib.Path("/home/neojun6007/research/studies/00_debates/work/results/2026-12-11_mave-vep-benchmark/README.md")
t = P.read_text()

R = [
# 13. 조회 건수
("조회 34건 전부 `ledger.tsv`, 원본은 `raw/`.",
 "조회 **62건**(1차 34 + 2차 28) 전부 `ledger.tsv`, 원본은 `raw/`."),

# 12. F4 정의
("| F1 | 약물유전자 8개·약 25,000 변이의 MAVE 측정값이 **쓸 수 있게** 있다 | F | 높음 (없으면 착수 불가) |",
 "| F1 | 약물유전자 8개·약 25,000 변이의 MAVE 측정값이 **존재한다** | F | 높음 (없으면 착수 불가) |\n"
 "| F4 | (F1의 하위) 그 측정값이 **MaveDB에 예탁돼 내려받을 수 있다** | F | 높음 (F1만으로는 착수 불가) |"),

# 4. F1 판정 범위
('**판정: 약하게 지지됨** — [근거]. 근거 등급: 동료심사 리뷰 + 1차 DB 직접 조회.\n'
 '단, Claude의 직전 답변이 쓴 형태("데이터는 있음")로는 **반대됨**.',
 '**판정: F1 지지됨 / F4 약하게 지지됨** — [근거]. 근거 등급: 동료심사 리뷰 + 1차 DB 직접 조회.\n'
 '단, Claude의 직전 답변이 쓴 형태("데이터는 있음")는 **두 명제를 하나로 뭉갰다** — 측정의 존재(F1)와\n'
 '내려받을 수 있음(F4)은 다른 명제다. 반대되는 것은 F4를 F1으로 읽은 부분뿐이고, 측정 자체의 존재는\n'
 'Geck 초록이 보고한다.'),

# 4. 결론 범위 축소
("결론: 8개 중 5개만 공개 점수표가 있다.",
 "결론: **MaveDB 텍스트 검색 기준으로** 8개 중 5개만 점수표가 걸린다."),
("      ADRB2 · SLCO1B1 · VKORC1 = **numScoreSets 0** (세 건 모두 빈 결과)",
 "      ADRB2 · SLCO1B1 · VKORC1 = **numScoreSets 0** (세 건 모두 빈 결과).\n"
 "      이것은 \"측정이 없다\"가 아니라 **\"이 검색으로는 MaveDB에서 안 걸린다\"**까지다 —\n"
 "      원 논문 보충표·저자 배포 등 다른 경로는 확인하지 않았다(미검색)"),

# 11. 중복 메커니즘
("축마다 한 번씩, 거기에 combined/control/synonymous 세트에 다시 들어간다(예: NUDT15는\n"
 "activity 3,100 + stability 3,100 + combined 3,015 — 고유 변이는 3,100 수준)",
 "축마다 한 번씩, 거기에 combined·control 세트에 다시 들어간다(예: NUDT15는\n"
 "activity 3,100 + stability 3,100 + combined 3,015 — 고유 변이는 3,100 수준).\n"
 "반면 CYP2C19의 synonymous 532행은 비동의 8,149행과 **다른 변이 집합이므로 중복이 아니다**"),

# 8. 근거 파일 경로
("같은 저장소에 하루 전 측정된 반대 수치가 있는데\n`grep` 한 번을 하지 않았다.",
 "같은 저장소에 하루 전 측정된 반대 수치가 있는데\n`grep` 한 번을 하지 않았다\n"
 "[근거: `.worktrees/pgx-function-translation/studies/05_pgx_function_translation/CONTEXT.md` 3절].")  ,

# 7. 근거 등급 줄
("**판정: 반대됨** — [근거]. 근거 등급: 동료심사 논문 2편(135회·17회 피인용) + 2026년 프리프린트 2편.",
 "**판정: 반대됨** — [근거]. 근거 등급: **동료심사 논문 3편**(①②③ — 피인용 135 · 17 · G3 2026은\n"
 "*G3 Genes Genomes Genetics* 16(11) 게재) + **프리프린트 2편**(④⑥) + **포스터 1편**(⑤의 F1000판,\n"
 "Crossref `type: posted-content`). ⑤는 bioRxiv 본문도 따로 있어 프리프린트 등급이다."),

# 9. PubMed 와일드카드 번역
('PubMed `("deep mutational scanning"[TIAB] OR "multiplexed assay*"[TIAB]) AND (pharmacogene*[TIAB] OR pharmacogenomic*[TIAB]) AND (predict*[TIAB] OR benchmark*[TIAB])` → **6건**.\n'
 '좁은 검색으로도 0이 아니다.',
 'PubMed에 보낸 것은 `("deep mutational scanning"[TIAB] OR "multiplexed assay*"[TIAB]) AND '
 '(pharmacogene*[TIAB] OR pharmacogenomic*[TIAB]) AND (predict*[TIAB] OR benchmark*[TIAB])`이고 → **6건**.\n'
 '좁은 검색으로도 0이 아니다.\n'
 '**주의(재현용).** PubMed가 실제로 실행한 질의는 `querytranslation`에 `"multiplexed assay"[Title/Abstract]`로\n'
 '찍혀 있다 — **인용부호 안의 `*`를 조용히 떨어뜨린다.** 구문 검색에 와일드카드를 넣어도 적용되지 않는다.'),

# 10. Europe PMC 503 횟수
("**Europe PMC는 503으로 6회 연속 실패 — 교차 1축 실패.**",
 "**Europe PMC는 503으로 7회 연속 실패 — 교차 1축 실패.**"),
("| Europe PMC | 교차 | **503 ×6, 실패** |",
 "| Europe PMC | 교차 | **503 ×7, 실패** |"),

# 15. OpenAlex-Crossref 독립성
("OpenAlex와 Crossref는 OpenAlex가\nCrossref를 수집하므로 **독립 경로가 아니다**",
 "OpenAlex와 Crossref는 **독립 경로로 보지 않는다**\n[추론: OpenAlex 응답이 Crossref와 같은 DOI·저널명 필드를 그대로 돌려준다는 관찰에서. 수집 관계를\n공식 문서로 확인하지는 않았다]"),

# 6. F3 분해 + 결론 약화
("**판정: 충돌** — [근거]. 양방향 근거의 등급이 비슷하다(2026년 프리프린트 vs 2026년 동료심사 논문).",
 "**판정: 두 명제로 쪼갠다.** (3a) 순환을 최소화하는 측정이다 → **지지됨** [근거], 동료심사·피인용 135.\n"
 "(3b) 임상 기능의 정답지다 → **약하게 반대됨** [근거], 동료심사 1편(G3 2026의 축 의존성) +\n"
 "프리프린트 1편(피인용 0). **양쪽 등급은 같지 않다** — 찬 측이 더 강하므로 \"충돌\"로 쓰지 않는다."),
("결론: MAVE는 **순환하지 않는 측정**이지만 **임상 기능의 정답지는 아니다**.\n"
 '      "VEP가 MAVE와 안 맞는다"에서 "VEP가 임상적으로 틀렸다"로 갈 수 없다',
 "결론: MAVE는 **순환하지 않는 측정**이다(3a, 강함). 임상 기능의 정답지 지위는 **흔들린다**(3b, 약함) —\n"
 '      단정하지 않는다. 다만 "VEP가 MAVE와 안 맞는다"에서 "VEP가 임상적으로 틀렸다"로 **바로** 갈 수 없다'),

# 1/12. G6PD 교정 이유 (스키마 오독)
("> **1차 판정의 \"논문 없음\"은 쿼리 실패였다.**",
 "> **1차 판정의 \"논문 없음\"은 오류 두 개가 겹친 것이다.**\n"
 "> ① **스키마 오독.** 내가 본 `publicationIdentifiers`는 이 응답의 score set **31개 전부에서 빈 배열**이고\n"
 "> (CYP2C9·NUDT15·LDLR도 마찬가지), 실제 연결은 **`primaryPublicationIdentifiers`**에 있다.\n"
 "> G6PD 4세트 모두 **`10.1101/2025.08.11.669723` (Geck 외, bioRxiv 2025-08-11)**이 채워져 있었다 —\n"
 "> 즉 **2025년 8월부터 프리프린트가 데이터에 붙어 있었고**, 내가 안 읽은 필드에 답이 있었다.\n"
 "> ② **쿼리 실패.**"),
("> 교훈: 예탁 메타데이터의 결손을 출판 부재로 읽지 않는다. 동의어 변형(`functional`)을 끼운\n> 쿼리를 반드시 같이 돌린다.",
 "> 또 PubMed는 bioRxiv를 색인하지 않으므로 **PubMed 0건은 프리프린트 명제에 검정력이 없었고**,\n"
 "> 프리프린트를 잡을 수 있던 유일한 축(Europe PMC)은 이번 회차 내내 503이었다.\n"
 "> 교훈 셋: ① 빈 필드를 보면 **스키마에 다른 필드가 있는지 먼저 본다**. ② 동의어 변형(`functional`)을\n"
 "> 끼운 쿼리를 같이 돌린다. ③ **DB의 색인 범위를 모르면 0건을 근거로 쓰지 않는다.**"),

# 3+8. 관문 출처 명시 (reviewer 지적과 달리 20개 관문은 실재)
('저장소가 2026-12-10에 세운 관문("20개 미만이면 포기")에 **걸릴 수 있는 범위다** — 착수 전\n`allele_definition` 테이블로 변이 단위 매칭 수를 먼저 세야 한다.',
 '저장소가 2026-12-10에 세운 관문에 **걸릴 수 있는 범위다** — 착수 전 `allele_definition` 테이블로\n'
 '변이 단위 매칭 수를 먼저 세야 한다.\n'
 '[근거: `.worktrees/ai-genomics-patterns/resources/ai-genomics-patterns/directions.md:44` —\n'
 '"CYP2C9에서 기능 등급이 붙은 변이와 20개 미만이 겹치면 경계 보정을 포기하고 방향 2로 넘어간다".\n'
 '별개로 `…/05_pgx_function_translation/PLAN.md:75`에는 G6PD용 **50개** 관문이 따로 있다 — 두 숫자는\n'
 '유전자와 조치가 다르므로 섞지 않는다]'),
("**첫 관문 — 등급이 붙은 변이가 20개 미만으로\n겹치면 이 경로를 버린다**(이 저장소 2026-12-10 기록의 관문과 동일).",
 "**첫 관문 — 등급이 붙은 변이가 20개 미만으로\n"
 "겹치면 이 경로를 버린다**\n"
 "[근거: `.worktrees/ai-genomics-patterns/resources/ai-genomics-patterns/directions.md:44`]."),

# 9/16. G6PD 정답지 출처
("- 정답지가 둘이다: WHO Class I~IV와 CPIC 가이드라인(프리마퀸·타페노퀸·라스부리카제).",
 "- 정답지가 둘이다: WHO class와 CPIC 가이드라인(프리마퀸·타페노퀸·라스부리카제)\n"
 "  [근거: CPIC API 조회, 등급 문자열이 `I/Deficient with CNSHA`·`II/Deficient`·`III/Deficient`·`IV/Normal`.\n"
 "  **CPIC 표가 쓰는 범위가 I~IV라는 것까지가 근거이고**, WHO 고전 분류의 단계 수는 확인하지 않았다]."),

# 16. G1 OpenAlex 20/21
("- G1 교차(OpenAlex): 21건, 전부 PGx 구현·리뷰. 해당 없음.",
 "- G1 교차(OpenAlex): `meta.count` 21이지만 `per_page=20`이어서 **20건만 받았다(1건 미확인)**.\n"
 "  받은 20건은 PGx 구현·리뷰·학위논문·학회초록이고 해당 없음."),

# 10. ProteinGym 건수 성격
("| F3 | ProteinGym 질의 | OpenAlex | 지지 | 421건 (대규모 DMS 벤치마크 생태계 실재) |",
 "| F3 | ProteinGym 질의 | OpenAlex | 지지 | `meta.count` 421 — 단 OpenAlex `search`의 건수는 **관련도 매칭 수**이고 상위 10건만 받았다 |"),

# 9. D7 "데이터도 없다"
("데이터도 없다 — CYP2C9 활성 측정은\n모델 기질 하나의 수산화만 본다(G3 저자 명시). **판별 불가**: 다중 기질 MAVE가 공개되면 가능.",
 "데이터 쪽은 [모름] — **다중 기질 MAVE를 찾는 쿼리는 1차에서 돌리지 않았다(미검색)**.\n"
 "근거로 쓸 수 있는 것은 G3 저자가 CYP2C9 활성 측정이 모델 기질 하나의 수산화임을 명시한 것까지다.\n"
 "**판별 불가**: 다중 기질 MAVE의 공개 여부 확인이 먼저다. (→ 2차 라운드 D7에서 이 칸을 다시 쟀다)"),
]

missing = []
for old, new in R:
    n = t.count(old)
    if n != 1:
        missing.append((n, old[:70].replace("\n", "⏎")))
        continue
    t = t.replace(old, new)

if missing:
    for n, s in missing:
        print(f"  count={n}  {s}", file=sys.stderr)
    print(f"{len(missing)}/{len(R)} 치환 실패 — 파일을 쓰지 않았다", file=sys.stderr)
    sys.exit(1)

P.write_text(t)
print(f"{len(R)}건 치환 완료 → {P}")
