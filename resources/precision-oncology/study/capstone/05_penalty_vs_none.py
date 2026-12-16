"""벌점 없음 vs LASSO(C=0.1, 원문) vs 너무 센 LASSO(C=0.02): 계수와 처음 보는 집단 AUC 비교. 학습은 Chowell 훈련 964명, 1회 적합.
실행: micromamba run -n precision-oncology python -I 05_penalty_vs_none.py
"""
import pathlib, warnings
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
warnings.simplefilter("ignore")
x = pd.read_excel(pathlib.Path(__file__).parent / "data/raw/AllData.xlsx", sheet_name=None)
CT = [f"CancerType{i}" for i in range(1, 17)]; F = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age"] + CT
def prep(d):
    d = d.copy(); d["TMB"] = d.TMB.clip(upper=50); d["NLR"] = d.NLR.clip(upper=25); d["Age"] = d.Age.clip(upper=85); return d
tr = prep(x["Chowell_train"]); mu, sd = tr[F].mean(), tr[F].std(ddof=0)
Z = lambda d: ((d[F] - mu) / sd).to_numpy()
res = {}
for name, kw in [("none", dict(penalty=None)), ("lasso C=0.1", dict(penalty="l1", C=0.1)), ("lasso C=0.02", dict(penalty="l1", C=0.02))]:
    m = LogisticRegression(solver="saga", class_weight="balanced", max_iter=100000, tol=1e-8, **kw).fit(Z(tr), tr.Response)
    res[name] = m.coef_[0] / sd.to_numpy()
    aucs = [f"{k} {roc_auc_score(d.Response, m.predict_proba(Z(d))[:, 1]):.3f}"
            for k in ["Chowell_test", "MSK1", "MSK2", "Kato_panCancer", "Pradat_panCancer"]
            for d in [prep(x[k]).dropna(subset=F)]]
    print(name, "| nonzero", int((abs(m.coef_[0]) > 1e-6).sum()), "|", " ".join(aucs))
names = ["TMB", "PSTH", "Alb", "NLR", "Age"] + [c for c in sorted(tr.CancerType.unique())]
print(pd.DataFrame(res, index=names).round(3).to_string())
print(tr.CancerType.value_counts().to_dict())
