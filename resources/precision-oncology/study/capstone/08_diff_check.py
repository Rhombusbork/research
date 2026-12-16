"""9단계 — 원문과 다른 숫자의 원인을 저자 코드(rootchang/LORIS code/05_2, 06_1, 08_4, 09_1)의 설정으로 다시 재서 확인한다.
(a) 반응 '오즈비': 저자 정의 = 고점수군 반응률 / 저점수군 반응률.
(b) LLR6 vs RF16/RF6 교차검증: 저자 설정 = RepeatedKFold(5, random_state=1, 층화 없음), 정확도·F1·MCC 등은 predict()(기준값 0.5),
    랜덤 포레스트의 암종 = CancerType_grouped(흑색종 0 / NSCLC 1 / 나머지 2 — 한 열), 지표 7개 + 정밀도·재현율. 진단용으로 40회 반복(200 학습)만.
(c) RF6 시험 AUC를 CancerType_grouped로 다시.
(d) A단계 탐색을 저자 분할(RepeatedKFold 1회, random_state=1)로 다시.
결과: results/diff_check.md. 실행: micromamba run -n precision-oncology python -I 08_diff_check.py (약 1~2분)
"""
import pathlib, warnings
import numpy as np, pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, balanced_accuracy_score, f1_score,
                             matthews_corrcoef, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import ParameterGrid, RepeatedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

warnings.simplefilter("ignore")
HERE = pathlib.Path(__file__).parent
X = pd.read_excel(HERE / "data/raw/AllData.xlsx", sheet_name=None)
CT = [f"CancerType{i}" for i in range(1, 17)]
F6 = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age"] + CT
RF16 = ["CancerType_grouped", "Albumin", "HED", "TMB", "FCNA", "BMI", "NLR", "Platelets", "HGB", "Stage", "Age", "Drug",
        "Systemic_therapy_history", "HLA_LOH", "MSI", "Sex"]
RF6 = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age", "CancerType_grouped"]
B = pd.concat(map(pd.read_csv, sorted((HERE / "results").glob("B_llr6_rep*.csv"))))
COEF = {k: B[f"coef_{k}"].mean() for k in F6}; COEF["intercept"] = B.coef_intercept.mean()


def prep(d):
    d = d.copy(); d["TMB"] = d.TMB.clip(upper=50); d["NLR"] = d.NLR.clip(upper=25); d["Age"] = d.Age.clip(upper=85); return d


def loris(d):
    return 1 / (1 + np.exp(-(COEF["intercept"] + sum(COEF[k] * d[k] for k in F6))))


def rr(y, hi):
    return y[hi].mean() / y[~hi].mean() if y[~hi].mean() > 0 else np.nan


def odds(y, hi):
    a, b, c, d = (y[hi] == 1).sum(), (y[hi] == 0).sum(), (y[~hi] == 1).sum(), (y[~hi] == 0).sum()
    return a * d / (b * c) if b * c else np.nan


tr = prep(X["Chowell_train"]); y = tr.Response.to_numpy()
out = ["# 9단계 진단 (08_diff_check.py)\n", "## (a) 반응 '오즈비' — 진짜 오즈비 vs 저자 정의(반응률 비)\n",
       "| 집단 | LORIS 오즈비 | LORIS 반응률 비 | TMB 오즈비 | TMB 반응률 비 |", "|---|---|---|---|---|"]
for k in ["Chowell_test", "MSK1", "MSK2", "Kato_panCancer", "Pradat_panCancer"]:
    d = prep(X[k]).dropna(subset=F6); yy = d.Response.to_numpy(); s = loris(d).to_numpy(); t = d.TMB.to_numpy()
    out.append(f"| {k} | {odds(yy, s >= .5):.1f} | {rr(yy, s >= .5):.1f} | {odds(yy, t >= 10):.1f} | {rr(yy, t >= 10):.1f} |")
out.append("\n원문(그림 2c): LORIS 1.4–4.1, RF6 1.1–3.5, TMB 0.8–2.6.\n")

# (b)
ms = {"AUC": None, "AUPRC": None, "Accuracy": accuracy_score, "F1": f1_score, "Precision": precision_score,
      "Recall": recall_score, "MCC": matthews_corrcoef, "BA": balanced_accuracy_score}


def fold(name, tri, vai):
    warnings.simplefilter("ignore")
    if name == "LLR6":
        m = make_pipeline(StandardScaler(), LogisticRegression(penalty="elasticnet", l1_ratio=1, C=0.1, max_iter=100,
                                                               class_weight="balanced", solver="saga"))
        cols = F6
    else:
        cols = RF16 if name == "RF16" else RF6
        kw = dict(n_estimators=1000, max_depth=8, min_samples_leaf=20, min_samples_split=2) if name == "RF16" else \
             dict(n_estimators=900, max_depth=8, min_samples_leaf=8, min_samples_split=20)
        m = RandomForestClassifier(random_state=1, n_jobs=1, **kw)
    Xa = tr[cols].to_numpy(float); m.fit(Xa[tri], y[tri])
    p = m.predict_proba(Xa[vai])[:, 1]; yh = m.predict(Xa[vai]); yv = y[vai]
    r = {"AUC": roc_auc_score(yv, p), "AUPRC": average_precision_score(yv, p)}
    r.update({k: f(yv, yh) for k, f in ms.items() if f is not None})
    return r


splits = list(RepeatedKFold(n_splits=5, n_repeats=40, random_state=1).split(tr))
res = {n: pd.DataFrame(Parallel(n_jobs=-1)(delayed(fold)(n, a, b) for a, b in splits)) for n in ["LLR6", "RF16", "RF6"]}
out += ["## (b) LLR6 vs RF — 저자 설정으로 교차검증 (40회 반복 × 5겹 = 200)\n",
        "| 지표 | LLR6 | RF16 | RF6 | LLR6 > RF16 비율 | Mann–Whitney p (LLR6 vs RF16) |", "|---|---|---|---|---|---|"]
for k in ms:
    a, b, c = res["LLR6"][k], res["RF16"][k], res["RF6"][k]
    out.append(f"| {k} | {a.mean():.3f} | {b.mean():.3f} | {c.mean():.3f} | {(a > b).mean():.0%} | {stats.mannwhitneyu(a, b).pvalue:.2g} |")
out.append("\n원문(확장 그림 2a): LLR6가 7개 지표 중 5개에서 RF16보다 유의하게 높다.\n")

# (c)
rf6 = RandomForestClassifier(900, max_depth=8, min_samples_leaf=8, min_samples_split=20, random_state=1, n_jobs=-1)
rf6.fit(tr[RF6], y)
out += ["## (c) RF6 시험 AUC — 암종 한 열(grouped) vs 원-핫\n", "| 집단 | LORIS | RF6 (grouped) |", "|---|---|---|"]
for k in ["Chowell_test", "MSK1", "MSK2", "Kato_panCancer", "Pradat_panCancer"]:
    d = prep(X[k]).dropna(subset=F6 + ["CancerType_grouped"]); yy = d.Response
    out.append(f"| {k} | {roc_auc_score(yy, loris(d)):.3f} | {roc_auc_score(yy, rf6.predict_proba(d[RF6])[:, 1]):.3f} |")
out.append("\n원문: LLR6 AUC가 RF6보다 1–39% 높다.\n")

# (d)
sp = list(RepeatedKFold(n_splits=5, n_repeats=1, random_state=1).split(tr)); Xa = tr[F6].to_numpy(float)
grid = list(ParameterGrid({"C": [10.0 ** k for k in range(-3, 4)], "l1_ratio": list(np.round(np.arange(0, 1.01, .1), 1)),
                           "max_iter": list(range(100, 1001, 100))}))


def cv_auc(g):
    warnings.simplefilter("ignore")
    v = []
    for a, b in sp:
        m = make_pipeline(StandardScaler(), LogisticRegression(penalty="elasticnet", class_weight="balanced", solver="saga", **g))
        v.append(roc_auc_score(y[b], m.fit(Xa[a], y[a]).predict_proba(Xa[b])[:, 1]))
    return np.mean(v)


A = pd.DataFrame(grid); A["auc"] = Parallel(n_jobs=-1)(delayed(cv_auc)(g) for g in grid)
A = A.sort_values("auc", ascending=False).reset_index(drop=True)
pr = A[(A.C == 0.1) & (A.l1_ratio == 1.0) & (A.max_iter == 100)]
out += ["## (d) LLR6 설정 탐색을 저자 분할로\n", f"- 최고: C={A.C[0]}, l1_ratio={A.l1_ratio[0]}, max_iter={A.max_iter[0]} → AUC {A.auc[0]:.4f}",
        f"- 원문 최적(C=0.1, l1_ratio=1, max_iter=100): AUC {pr.auc.iloc[0]:.4f}, 순위 {pr.index[0] + 1}/770"]
(HERE / "results/diff_check.md").write_text("\n".join(out), encoding="utf8")
print("\n".join(out))
