"""LASSO가 왜 계수를 정확히 0으로 만드는지 실제 자료로 따라간다 (Chowell 훈련 964명).
지표: LORIS 5개 + 성별 + 약 종류 + 순수 난수 '잡음' 1개(반응과 무관하게 만든 가짜 지표). 암종은 그림을 단순하게 하려고 뺐다.
1) 원문 설정(C=0.1, 순수 L1, balanced)으로 맞춘다.
2) 각 지표에서 '계수를 0에서 조금 움직일 때 손실이 줄어드는 기울기' |g| 와 벌점 문턱 λ 를 비교한다.
3) 잡음 지표 하나만 0 주변으로 움직이며 (손실 + 벌점) 값을 직접 계산한다.
4) 벌점을 약하게(C를 키우며) 풀 때 각 지표가 0에서 살아나는 순서를 본다.
"""
import pathlib, warnings
import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression

warnings.simplefilter("ignore", ConvergenceWarning)
t = pd.read_excel(pathlib.Path(__file__).parent / "data/raw/AllData.xlsx", sheet_name="Chowell_train")
t["TMB"] = t.TMB.clip(upper=50); t["NLR"] = t.NLR.clip(upper=25); t["Age"] = t.Age.clip(upper=85)
t["Noise"] = np.random.default_rng(1).normal(size=len(t))
cols = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age", "Sex", "Drug", "Noise"]
X = t[cols].to_numpy(float); X = (X - X.mean(0)) / X.std(0); y = t.Response.to_numpy()
n = len(y)
sw = np.where(y == 1, n / (2 * y.sum()), n / (2 * (n - y.sum())))  # class_weight="balanced"


def fit(C):
    return LogisticRegression(solver="saga", penalty="l1", C=C, class_weight="balanced",
                              max_iter=100000, tol=1e-10).fit(X, y)


def obj(beta, b0, lam):  # 평균 가중 로그손실 + λ·Σ|β|  (sklearn 목적함수를 C·n 으로 나눈 것)
    s = b0 + X @ beta
    loss = np.mean(sw * (np.logaddexp(0, s) - y * s))
    return loss, loss + lam * np.abs(beta).sum()


C = 0.1; lam = 1 / (C * n)
m = fit(C); beta, b0 = m.coef_[0].copy(), m.intercept_[0]
p = 1 / (1 + np.exp(-(b0 + X @ beta)))
g = (sw * (p - y)) @ X / n  # 각 계수 방향의 손실 기울기 (현재 해에서)
print(f"lambda = 1/(C*n) = {lam:.5f}")
print(pd.DataFrame({"beta": beta.round(4), "|g|": np.abs(g).round(5),
                    "|g|<=lambda": np.abs(g) <= lam + 1e-6}, index=cols).to_string())

j = cols.index("Drug")
g0 = g[j]
print(f"\nDrug 계수만 움직이기 (다른 계수 고정). 0에서의 손실 기울기 g={g0:+.5f}, 문턱 lambda={lam:.5f}")
for d in [-0.02, -0.01, -0.005, 0, 0.005, 0.01, 0.02]:
    b = beta.copy(); b[j] = d
    loss, tot = obj(b, b0, lam)
    print(f"  beta_drug={d:+.3f}  loss={loss:.6f}  penalty_part={lam*abs(d):.6f}  total={tot:.6f}")

print("\n벌점을 약하게 풀 때(C 증가) 계수가 0이 아닌 지표")
for C2 in [0.003, 0.005, 0.01, 0.02, 0.05, 0.1, 0.3, 1, 10]:
    b = fit(C2).coef_[0]
    print(f"  C={C2:<6} lambda={1/(C2*n):.4f}  " + " ".join(f"{c}={v:+.3f}" for c, v in zip(cols, b) if abs(v) > 1e-6))
