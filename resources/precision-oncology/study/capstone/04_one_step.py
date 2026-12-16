"""회귀 학습 한 걸음을 손으로 따라가며 벌점이 어디에 붙는지 본다 (Chowell 훈련 964명, 지표 3개: TMB, 이전 치료 이력, 약 종류).
방법: 근접 경사하강(ISTA). 한 걸음 = ① 손실 기울기로 이동 → ② 벌점만큼 0 쪽으로 당김(넘어가면 0).
마지막에 scikit-learn(saga, 같은 목표식)과 결과를 비교한다.
"""
import pathlib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

t = pd.read_excel(pathlib.Path(__file__).parent / "data/raw/AllData.xlsx", sheet_name="Chowell_train")
t["TMB"] = t.TMB.clip(upper=50)
cols = ["TMB", "Systemic_therapy_history", "Drug"]
X = t[cols].to_numpy(float); X = (X - X.mean(0)) / X.std(0); y = t.Response.to_numpy()
n = len(y)
sw = np.where(y == 1, n / (2 * y.sum()), n / (2 * (n - y.sum())))   # class_weight="balanced"
C = 0.1; lam = 1 / (C * n); eta = 1.0                                 # 원문 C, 걸음 크기 η


def parts(b0, b):
    p = 1 / (1 + np.exp(-(b0 + X @ b)))
    loss = np.mean(sw * (-(y * np.log(p) + (1 - y) * np.log(1 - p))))
    return p, loss, lam * np.abs(b).sum()


b0, b = 0.0, np.zeros(3)
print(f"lambda = {lam:.5f}, eta = {eta}")
for it in range(1, 501):
    p, loss, pen = parts(b0, b)
    g = (sw * (p - y)) @ X / n           # 손실의 기울기 (벌점 없음)
    g0 = np.mean(sw * (p - y))           # 절편 기울기 (절편엔 벌점 없음)
    z = b - eta * g                      # ① 손실만 보고 한 걸음
    b_new = np.sign(z) * np.maximum(np.abs(z) - eta * lam, 0)   # ② 벌점: 0 쪽으로 eta*lam 당김
    if it <= 3:
        print(f"\n[걸음 {it}] 지금 beta={np.round(b, 4)}  손실={loss:.5f}  벌점={pen:.5f}  합={loss + pen:.5f}")
        print(f"  ① 손실 기울기 g={np.round(g, 4)} → z = beta - g = {np.round(z, 4)}")
        print(f"  ② 벌점 당김 {eta * lam:.5f} → beta_new = {np.round(b_new, 4)}")
    b, b0 = b_new, b0 - eta * g0
p, loss, pen = parts(b0, b)
print(f"\n[500걸음 뒤] beta={np.round(b, 4)}  손실={loss:.5f}  벌점={pen:.5f}  합={loss + pen:.5f}")
m = LogisticRegression(solver="saga", penalty="l1", C=C, class_weight="balanced", max_iter=100000, tol=1e-10).fit(X, y)
print(f"scikit-learn       beta={np.round(m.coef_[0], 4)}")
