# 선행연구 탐색 — 보고

## 2026-12-13 — 계획 작성

- 현재 상태: **계획 문서만 있다.** 수집 코드·결과 없음.
- 계획: [prior-research_plan.md](prior-research_plan.md). 수집은 GitHub Actions에서 코드로만 돌고, 결과는 파일에 쌓아 5분마다 커밋한다.
- 확인한 사실(계획서 각주): Papers with Code는 2025-07 종료(2차 자료), 아카이브는 Hugging Face에 보존. Springer Nature는 GitHub 링크만으로는 부족하다고 명시해 Zenodo DOI 추출이 필요. GitHub 호스트 러너 작업 한도 6시간, `schedule`은 기본 브랜치에서만 실행.
- 미확인: `workflow_dispatch` 자기 재호출이 main에 없는 워크플로에서 되는지, 공개 저장소 러너 무료 여부. 둘 다 구현 첫 시험 실행에서 확인한다(계획서 §8).
- 다음: 요청이 오면 계획서 §8 순서로 구현 → 시험 실행(N=20) → F1 PGx.
