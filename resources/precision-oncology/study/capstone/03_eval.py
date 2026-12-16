"""LORIS 재현 — 결과 정리. results/의 A~E CSV와 AllData.xlsx로 계획 5·6·8단계를 계산하고 loris_results.md를 쓴다.
실행: micromamba run -n precision-oncology python -I 03_eval.py   (몇 분, 없는 단계는 '미완'으로 적는다)
씨앗: 부트스트랩 default_rng(0), RF6 최종 학습 random_state=0.
"""
import glob, pathlib, warnings
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, roc_auc_score

warnings.simplefilter("ignore")
HERE = pathlib.Path(__file__).parent
R = HERE / "results"
X = pd.read_excel(HERE / "data/raw/AllData.xlsx", sheet_name=None)
CT = [f"CancerType{i}" for i in range(1, 17)]
CT_NAMES = ["방광", "유방", "대장", "자궁내막", "식도", "위", "두경부", "간담도", "흑색종", "중피종", "NSCLC", "난소", "췌장", "신장", "육종", "SCLC"]
F5 = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age"]
PAPER = dict(zip(F5, [0.0371, -0.8775, 0.5382, -0.033, 0.0049]))
PAPER.update(dict(zip(CT, [-0.3323, -0.3323, -0.102, -0.0079, 0.55, 0.2306, 0.0678, -0.1189, -0.0086, 0.1255,
                          0.0008, -0.052, -1.1169, 0.5451, 0.0542, -0.0033])))
PAPER["intercept"] = -2.0886
out = []
w = out.append


def load(prefix):
    fs = sorted(glob.glob(str(R / f"{prefix}*.csv")))
    return (pd.concat(map(pd.read_csv, fs)), len(fs)) if fs else (None, 0)


def prep(d):
    d = d.copy()
    d["TMB"] = d.TMB.clip(upper=50); d["NLR"] = d.NLR.clip(upper=25); d["Age"] = d.Age.clip(upper=85)
    return d


def loris(d, coef):
    s = coef["intercept"] + sum(coef[k] * d[k] for k in F5 + CT)
    return 1 / (1 + np.exp(-s))


def delong(y, a, b):  # 두 점수의 AUC 차이 p값 (DeLong, 짝지은 자료)
    pos, neg = y == 1, y == 0
    def comp(s):
        sp, sn = s[pos][:, None], s[neg][None, :]
        k = (sp > sn) + 0.5 * (sp == sn)
        return k.mean(1), k.mean(0), k.mean()
    (va, wa, A), (vb, wb, B) = comp(a), comp(b)
    sx, sy = np.cov(np.vstack([va, vb])), np.cov(np.vstack([wa, wb]))
    var = (sx[0, 0] + sx[1, 1] - 2 * sx[0, 1]) / pos.sum() + (sy[0, 0] + sy[1, 1] - 2 * sy[0, 1]) / neg.sum()
    return A, B, 2 * stats.norm.sf(abs(A - B) / np.sqrt(var))


def boot_ci(y, s, n=1000):
    rng = np.random.default_rng(0); v = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].min() != y[i].max():
            v.append(roc_auc_score(y[i], s[i]))
    return np.percentile(v, [2.5, 97.5])


def odds_ratio(y, hi):
    a, b = ((y == 1) & hi).sum(), ((y == 0) & hi).sum()
    c, d = ((y == 1) & ~hi).sum(), ((y == 0) & ~hi).sum()
    return (a * d) / (b * c) if b * c else np.nan


def cox_hr(df, tcol, ecol, low):
    from lifelines import CoxPHFitter
    d = pd.DataFrame({"T": df[tcol], "E": df[ecol], "low": low.astype(int)}).dropna()
    m = CoxPHFitter().fit(d, "T", "E")
    s = m.summary.loc["low"]
    return s["exp(coef)"], s["exp(coef) lower 95%"], s["exp(coef) upper 95%"], s["p"], len(d)


w("# LORIS 재현 결과\n")
w(f"자동 생성: `03_eval.py` · 원문 값은 Chang 외 2024 (PMID 38831056). 기록 문서는 [loris_report.md](loris_report.md).\n")

# ---- A
a, na = load("A_llr6_search_")
w("## A. LLR6 하이퍼파라미터 탐색 (770조합)\n")
if a is not None:
    a = a.sort_values("cv_auc_mean", ascending=False)
    best = a.iloc[0]; pap = a[(a.C == 0.1) & (a.l1 == 1.0) & (a.it == 100)].iloc[0]
    w(f"- 재현 최고: C={best.C}, l1_ratio={best.l1}, max_iter={int(best.it)} → CV AUC {best.cv_auc_mean:.4f}")
    w(f"- 원문 최적(C=0.1, l1_ratio=1, max_iter=100)의 재현 CV AUC {pap.cv_auc_mean:.4f} (순위 {int((a.cv_auc_mean > pap.cv_auc_mean).sum()) + 1}/770)\n")

# ---- B
b, nb = load("B_llr6_rep")
w(f"## B. LLR6 계수 (학습 {0 if b is None else len(b):,}회 평균) vs 원문\n")
coef = None
if b is not None:
    coef = {k: b[f"coef_{k}"].mean() for k in F5 + CT}; coef["intercept"] = b.coef_intercept.mean()
    names = dict(zip(F5, ["TMB", "이전 치료 이력", "알부민", "NLR", "나이"])); names.update(dict(zip(CT, CT_NAMES))); names["intercept"] = "절편"
    w("| 계수 | 재현 | 원문 | 차이 |\n|---|---|---|---|")
    for k in F5 + ["intercept"] + CT:
        w(f"| {names[k]} | {coef[k]:.4f} | {PAPER[k]:.4f} | {coef[k] - PAPER[k]:+.4f} |")
    w("")

# ---- B/C/D 비교
w("## B·C·D. 교차검증 성능 (5겹 × 2,000회, 같은 분할)\n")
runs = {"LLR6": b, "RF16": load("C_rf16_rep")[0], "RF6": load("D_rf6_rep")[0]}
ms = ["auc", "auprc", "acc", "f1", "mcc", "bacc"]
w("| 모형 | 학습 수 | " + " | ".join(f"CV {m}" for m in ms) + " | 과적합(학습−CV AUC) |")
w("|---|---|" + "---|" * (len(ms) + 1))
for name, d in runs.items():
    if d is None:
        w(f"| {name} | 미완 |" + " |" * (len(ms) + 1)); continue
    w(f"| {name} | {len(d):,} | " + " | ".join(f"{d[f'cv_{m}'].mean():.3f}" for m in ms) + f" | {(d.train_auc - d.cv_auc).mean():.3f} |")
if all(v is not None for v in runs.values()):
    j = runs["LLR6"].merge(runs["RF16"], on=["rep", "fold"], suffixes=("", "_rf"))
    w(f"\nLLR6가 RF16보다 CV 지표가 높은 비율(같은 조각끼리 짝): " +
      ", ".join(f"{m} {(j[f'cv_{m}'] > j[f'cv_{m}_rf']).mean():.0%}" for m in ms) + f" (짝 {len(j):,}개)")
    w("원문: LLR6가 7개 지표 중 5개에서 RF16보다 유의하게 높고, 학습−CV 차이가 0에 가깝다.\n")

# ---- E
e, ne = load("E_rf6_search_")
w("## E. RF6 하이퍼파라미터 탐색 (10,000조합)\n")
if e is not None:
    e = e.sort_values("cv_auc_mean", ascending=False); top = e.iloc[0]
    pr = e[(e.n_estimators == 900) & (e.max_depth == 8) & (e.min_samples_leaf == 8) & (e.min_samples_split == 20)]
    w(f"- 완료 {len(e):,}/10,000조합. 재현 최고: n_estimators={int(top.n_estimators)}, max_depth={int(top.max_depth)}, "
      f"min_samples_leaf={int(top.min_samples_leaf)}, min_samples_split={int(top.min_samples_split)} → CV AUC {top.cv_auc_mean:.4f}")
    if len(pr):
        w(f"- 원문 최적(900, 8, 8, 20)의 재현 CV AUC {pr.cv_auc_mean.iloc[0]:.4f} (순위 {int((e.cv_auc_mean > pr.cv_auc_mean.iloc[0]).sum()) + 1})\n")
else:
    w("미완\n")

# ---- 5단계: 시험 집단
if coef is not None:
    tr = prep(X["Chowell_train"])
    rf6 = RandomForestClassifier(900, max_depth=8, min_samples_leaf=8, min_samples_split=20, random_state=0, n_jobs=-1)
    rf6.fit(tr[F5 + CT], tr.Response)
    w("## 5단계. 처음 보는 집단에서의 반응 예측\n")
    w("LORIS = B단계 평균 계수 식. 기준값 LORIS 0.5, RF6 0.27, TMB 10. 오즈비 = 고점수군 대 저점수군의 반응 오즈비.\n")
    w("| 집단 | n (반응) | LORIS AUC [95% CI] | 원문 식 AUC | TMB AUC | DeLong p (LORIS vs TMB) | RF6 AUC | LORIS AUPRC | 오즈비 LORIS / RF6 / TMB |")
    w("|---|---|---|---|---|---|---|---|---|")
    for k in ["Chowell_test", "MSK1", "MSK2", "Kato_panCancer", "Pradat_panCancer"]:
        d = prep(X[k]).dropna(subset=F5)
        y = d.Response.to_numpy(); s = loris(d, coef).to_numpy(); sp = loris(d, PAPER).to_numpy(); tmb = d.TMB.to_numpy()
        prf = rf6.predict_proba(d[F5 + CT])[:, 1]
        A, B, p = delong(y, s, tmb); lo, hi = boot_ci(y, s)
        w(f"| {k} | {len(d)} ({y.sum()}) | {A:.3f} [{lo:.3f}–{hi:.3f}] | {roc_auc_score(y, sp):.3f} | {B:.3f} | {p:.2g} | "
          f"{roc_auc_score(y, prf):.3f} | {average_precision_score(y, s):.3f} | "
          f"{odds_ratio(y, s >= 0.5):.1f} / {odds_ratio(y, prf >= 0.27):.1f} / {odds_ratio(y, tmb >= 10):.1f} |")
    w("\n원문: LLR6 AUC가 RF6보다 1–39%, TMB보다 15–68% 높다. 오즈비 LORIS 1.4–4.1, RF6 1.1–3.5, TMB 0.8–2.6. "
      "MSK2는 지표 결측 행을 뺐다.\n")

    # ---- 6단계: 생존
    w("## 6단계. 생존 (Chowell_test + MSK1, 단변량 콕스, 저점수군 대 고점수군 HR)\n")
    sv = prep(pd.concat([X["Chowell_test"], X["MSK1"]]))
    sv["L"] = loris(sv, coef)
    w("| 기준 | 결과 | HR [95% CI] | p | n | 원문 |\n|---|---|---|---|---|---|")
    for lab, low in [("LORIS < 0.5", sv.L < 0.5), ("TMB < 10", sv.TMB < 10)]:
        for oc, ref in [("OS", {"LORIS < 0.5": "3.2 (2.6–3.9)", "TMB < 10": "1.3 (1.1–1.6)"}),
                        ("PFS", {"LORIS < 0.5": "2.6 (2.2–3.0)", "TMB < 10": "1.5 (1.2–1.8)"})]:
            h, l, u, p, n = cox_hr(sv, f"{oc}_Months", f"{oc}_Event", low)
            w(f"| {lab} | {oc} | {h:.2f} [{l:.2f}–{u:.2f}] | {p:.1g} | {n} | {ref[lab]} |")
    w("")

    # ---- 8단계: 예후 대조
    w("## 8단계. 예후 대조 — 면역항암제 비투여 841명 vs 투여군\n")
    nn = prep(X["MSK_nonICB"]); nn["L"] = loris(nn, coef)
    w(f"- 재현 LORIS와 저자 파일의 LORIS 상관: r = {np.corrcoef(nn.L, nn.LORIS)[0, 1]:.4f}, 최대 절대 차이 {np.abs(nn.L - nn.LORIS).max():.4f}")
    w("\n| t년 생존 | 비투여 AUC | 투여군 AUC (Chowell_test+MSK1) |\n|---|---|---|")
    for t, col in [(0.5, "OS0.5yr"), (1, "OS1yr"), (2, "OS2yr"), (3, "OS3yr")]:
        m = nn[col].notna(); a1 = roc_auc_score(nn.loc[m, col], nn.loc[m, "L"])
        alive = np.where(sv.OS_Months >= 12 * t, 1.0, np.where(sv.OS_Event == 1, 0.0, np.nan))
        k = ~np.isnan(alive); a2 = roc_auc_score(alive[k], sv.L[k])
        w(f"| {t} | {a1:.3f} (n={m.sum()}) | {a2:.3f} (n={k.sum()}) |")
    w("\n원문: 비투여 0.60–0.61, 투여군 0.73–0.83.\n")

w("## 이어지는 결과\n- NSCLC 전용 모형: [results/nsclc.md](results/nsclc.md) · 원문과 다른 점과 원인: [diff.md](diff.md)\n- 안 한 것: 암종별 다변량 콕스, 단조성 그림, Kaplan–Meier 그림.\n")
(HERE / "loris_results.md").write_text("\n".join(out), encoding="utf8")
print("wrote loris_results.md")
