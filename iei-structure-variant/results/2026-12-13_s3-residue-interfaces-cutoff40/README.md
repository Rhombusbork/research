# 2026-12-13 · 민감도 S-a: 접촉 문턱 4.0 Å로 다시 계산한 결합면

[iei_stage2-design.md](../../iei_stage2-design.md) 4절 "대조와 민감도" S-a. 1차는 4.5 Å이고
([results/2026-12-13_s3-residue-interfaces/](../2026-12-13_s3-residue-interfaces/)) 문턱만 바꿨다.
다른 규칙(조립체 1, hetero·수소 제외, SIFTS 번호 이동)은 모두 같다.

```bash
~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
    --sel results/2026-12-13_s2-complex-selection \
    --outdir results/2026-12-13_s3-residue-interfaces-cutoff40 --cutoff 4.0
```

- 항목 상태는 1차와 같다: ok 3,296 · too_large 8 · no_gene_chain_mapped 6.
- 구조 영역 R은 1차와 **같은 잔기 집합**이다(155,785잔기 / 376유전자). 문턱은 결합면 판정만 바꾼다 [검산].
- 1차 결합면(`iface_protein` 또는 `iface_na`) 잔기 **22008개** (4.0 Å 22,008 · 4.5 Å 24,767 · 5.0 Å 27,190).
- 결합면 집합은 문턱 순서대로 포함 관계다: 4.0 ⊆ 4.5 ⊆ 5.0 [검산].

검정 결과는 [../2026-12-13_s5-primary/README.md](../2026-12-13_s5-primary/README.md) "S6 민감도"에 있다.
