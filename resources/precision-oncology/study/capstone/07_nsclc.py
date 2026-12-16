"""LORIS 재현 8단계(나머지) — 비소세포폐암(NSCLC) 전용 LLR6. 원문 Methods + 저자 코드(08_4, 09_1)의 자료 정의를 따른다.
학습: Chowell 전체(train+test) 중 NSCLC, 지표 6개 결측 없는 324명. 지표: TMB, PD-L1 TPS, 이전 치료 이력, 알부민, NLR, 나이.
계수: 무작위 80% 분할 10,000회(train_test_split random_state=i)마다 표준화 → LASSO(C=0.1, balanced, saga) → 원래 단위 계수 평균.
시험: MSK1·Shim·Vanguri·Ravi의 NSCLC(결측 없는 행). 기준값 LORIS 0.44, PD-L1 50%, TMB 10.
"원문 OR" = 고점수군 반응률 / 저점수군 반응률 (저자 코드의 정의, 진짜 오즈비 아님).
결과는 results/nsclc.md 로 쓴다. 실행: micromamba run -n precision-oncology python -I 07_nsclc.py
"""
import pathlib, warnings
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from scipy import stats

warnings.simplefilter("ignore")
HERE = pathlib.Path(__file__).parent
X = pd.read_excel(HERE / "data/raw/AllData.xlsx", sheet_name=None)
F = ["TMB", "PDL1_TPS(%)", "Systemic_therapy_history", "Albumin", "NLR", "Age"]
PAPER = {"TMB": 0.0353, "PDL1_TPS(%)": 0.0111, "Systemic_therapy_history": -0.375, "Albumin": 0.2924,
         "NLR": -0.0103, "Age": 0.0, "intercept": -1.5593}
CT = [f"CancerType{i}" for i in range(1, 17)]


def prep(d):
    d = d[d.CancerType == "NSCLC"].copy()
    d = d.dropna(subset=F + CT + ["Response"])
    d["TMB"] = d.TMB.clip(upper=50); d["NLR"] = d.NLR.clip(upper=25); d["Age"] = d.Age.clip(upper=85)
    return d


def fit_one(i, Xa, y):
    warnings.simplefilter("ignore")
    tr, _ = train_test_split(np.arange(len(y)), test_size=0.2, random_state=i)
    mu, sd = Xa[tr].mean(0), Xa[tr].std(0)
    m = LogisticRegression(penalty="l1", C=0.1, class_weight="balanced", solver="saga").fit((Xa[tr] - mu) / sd, y[tr])
    b = m.coef_[0] / sd
    return np.r_[m.intercept_[0] - np.sum(m.coef_[0] * mu / sd), b]


def score(d, c):
    s = c["intercept"] + sum(c[k] * d[k] for k in F)
    return 1 / (1 + np.exp(-s))


def delong(y, a, b):
    pos, neg = y == 1, y == 0
    def comp(s):
        k = (s[pos][:, None] > s[neg][None, :]) + 0.5 * (s[pos][:, None] == s[neg][None, :])
        return k.mean(1), k.mean(0), k.mean()
    (va, wa, A), (vb, wb, B) = comp(a), comp(b)
    sx, sy = np.cov(np.vstack([va, vb])), np.cov(np.vstack([wa, wb]))
    var = (sx[0, 0] + sx[1, 1] - 2 * sx[0, 1]) / pos.sum() + (sy[0, 0] + sy[1, 1] - 2 * sy[0, 1]) / neg.sum()
    return 2 * stats.norm.sf(abs(A - B) / np.sqrt(var))


def rate_ratio(y, hi):
    return y[hi].mean() / y[~hi].mean() if (~hi).sum() and y[~hi].mean() > 0 else np.nan


def cox_hi(d, oc, hi):
    from lifelines import CoxPHFitter
    z = pd.DataFrame({"T": d[f"{oc}_Months"], "E": d[f"{oc}_Event"], "hi": hi.astype(int),
                      "Sex": d.Sex, "Age": d.Age})
    z = pd.concat([z, pd.get_dummies(d.Drug.astype(int), prefix="Drug", drop_first=True).astype(int)], axis=1).dropna()
    keep = ["T", "E"] + [c for c in z.columns if c not in ("T", "E") and z[c].nunique() > 1]
    z = z[keep]
    s = CoxPHFitter().fit(z, "T", "E").summary.loc["hi"]
    return f"{s['exp(coef)']:.2f} [{s['exp(coef) lower 95%']:.2f}–{s['exp(coef) upper 95%']:.2f}]"


tr = prep(pd.concat([X["Chowell_train"], X["Chowell_test"]]))
Xa, y = tr[F].to_numpy(float), tr.Response.to_numpy()
P = np.array(Parallel(n_jobs=-1)(delayed(fit_one)(i, Xa, y) for i in range(10000)))
coef = dict(zip(["intercept"] + F, P.mean(0)))
out = ["# NSCLC 전용 LLR6 재현 (07_nsclc.py)\n", f"학습 {len(tr)}명 (원문 324), 반응 {y.sum()}명. 10,000회 계수 평균.\n",
       "| 계수 | 재현 | 원문 |", "|---|---|---|"]
for k in ["intercept"] + F:
    out.append(f"| {k} | {coef[k]:.4f} | {PAPER[k]:.4f} |")
out += ["", "| 집단 | n (반응) | LORIS AUC (원문 식) | PD-L1 AUC | TMB AUC | DeLong p vs PD-L1 / TMB | 반응률 비 LORIS / PD-L1 / TMB | PFS HR 고LORIS | OS HR 고LORIS |",
        "|---|---|---|---|---|---|---|---|---|"]
for k, d in [("Chowell (학습)", tr)] + [(k, prep(X[k])) for k in ["MSK1", "Shim_NSCLC", "Vanguri_NSCLC", "Ravi_NSCLC"]]:
    yy = d.Response.to_numpy(); s = score(d, coef).to_numpy(); sp = score(d, PAPER).to_numpy()
    pdl, tmb = d["PDL1_TPS(%)"].to_numpy(), d.TMB.to_numpy()
    hi = s >= 0.44
    out.append(f"| {k} | {len(d)} ({yy.sum()}) | {roc_auc_score(yy, s):.3f} ({roc_auc_score(yy, sp):.3f}) | "
               f"{roc_auc_score(yy, pdl):.3f} | {roc_auc_score(yy, tmb):.3f} | {delong(yy, s, pdl):.2g} / {delong(yy, s, tmb):.2g} | "
               f"{rate_ratio(yy, hi):.1f} / {rate_ratio(yy, pdl >= 50):.1f} / {rate_ratio(yy, tmb >= 10):.1f} | "
               f"{cox_hi(d, 'PFS', hi)} | {cox_hi(d, 'OS', hi)} |")
out.append("\n원문: 외부 집단에서 LLR6 AUC가 TMB보다 4–17%, PD-L1보다 5–23% 높다. 반응률 비('odds ratio') LORIS 2.5–4.7, TMB 1.1–2.1, PD-L1 1.7–2.9. "
           "고LORIS는 모든 집단에서 PFS·OS HR < 1 (성별·나이·약 종류 보정).")
(HERE / "results/nsclc.md").write_text("\n".join(out), encoding="utf8")
print("\n".join(out))
