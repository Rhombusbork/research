"""Chowell 훈련 자료(964명)에서 지표별 반응률과, 지표 8개 LASSO 한 번 적합 결과를 본다.
실행: micromamba run -n precision-oncology python -I 00_indicator_look.py
주의: Drug는 0/1/2 숫자 그대로 넣었다(부호 의미 미확인). 계수는 1회 적합이며 원문의 10,000회 평균이 아니다.
"""
import pathlib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

f = pathlib.Path(__file__).parent / "data/raw/AllData.xlsx"
t = pd.read_excel(f, sheet_name="Chowell_train")
r = t.Response

print("PSTH", t.groupby("Systemic_therapy_history").Response.agg(["mean", "size"]).round(2).to_dict())
print("TMB>=10", t.groupby(t.TMB >= 10).Response.mean().round(2).to_dict())
print("Albumin>=4", t.groupby(t.Albumin >= 4).Response.mean().round(2).to_dict())
print("NLR>=5", t.groupby(t.NLR >= 5).Response.mean().round(2).to_dict())
print("Sex", t.groupby("Sex").Response.mean().round(2).to_dict())
print("Drug", t.groupby("Drug").Response.agg(["mean", "size"]).round(2).to_dict())
print("CancerType", t.groupby("CancerType").Response.mean().round(2).sort_values().to_dict())

d = t.copy()
d["TMB"] = d.TMB.clip(upper=50)
d["NLR"] = d.NLR.clip(upper=25)
d["Age"] = d.Age.clip(upper=85)
ct = [f"CancerType{i}" for i in range(1, 17)]
cols = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age", "Sex", "Drug"] + ct
X = StandardScaler().fit_transform(d[cols])
m = LogisticRegression(solver="saga", penalty="elasticnet", l1_ratio=1, C=0.1,
                       class_weight="balanced", max_iter=5000).fit(X, r)
print({c: round(b, 3) for c, b in zip(cols, m.coef_[0]) if not c.startswith("CancerType")})
print("CancerType |coef| sum", round(np.abs(m.coef_[0][7:]).sum(), 3))
