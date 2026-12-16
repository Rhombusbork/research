"""벌점이 상수(+1)라면 최솟점이 안 움직이고, 계수 크기에 비례하는 벌점(λ|β|)이면 최솟점이 0 쪽으로 움직임을 보인다.
지표 1개(TMB, z-점수) 로지스틱. β마다 절편은 손실이 최소가 되게 맞춘다. 가중치 balanced.
"""
import pathlib
import numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
t = pd.read_excel(pathlib.Path(__file__).parent / "data/raw/AllData.xlsx", sheet_name="Chowell_train")
x = t.TMB.clip(upper=50).to_numpy(float); x = (x - x.mean()) / x.std(); y = t.Response.to_numpy(); n = len(y)
sw = np.where(y == 1, n / (2 * y.sum()), n / (2 * (n - y.sum())))
def loss(b):
    f = lambda b0: np.mean(sw * (np.logaddexp(0, b0 + b * x) - y * (b0 + b * x)))
    return minimize_scalar(f).fun
lam = 0.1
bs = np.round(np.arange(0, 0.61, 0.05), 2)
rows = [(b, loss(b)) for b in bs]
print(f"{'β':>5} {'손실':>8} {'손실+1':>8} {'벌점 λ|β|':>9} {'손실+벌점':>9}")
for b, L in rows:
    print(f"{b:5.2f} {L:8.4f} {L+1:8.4f} {lam*b:9.4f} {L+lam*b:9.4f}")
fine = np.linspace(0, 0.8, 801)
L = np.array([loss(b) for b in fine])
print("최솟점: 손실", fine[L.argmin()].round(3), "| 손실+1", fine[(L + 1).argmin()].round(3), "| 손실+λ|β|", fine[(L + lam * fine).argmin()].round(3))
