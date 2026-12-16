"""LORIS 재현 — 오래 걸리는 교차검증 계산만 모은 스크립트. 원문 Methods(PMC11962634)만 보고 짰다.

단계 (앞 단계가 끝나야 다음으로, 각 단계는 이어서 돌리기 가능):
  A  LLR6 하이퍼파라미터 탐색 (원문 격자 770조합 전부, 5겹 CV, 기준 AUC)       → results/A_llr6_search.csv
  B  LLR6 평가: 5겹 CV 2,000회 반복 (학습 10,000회), 지표 + 원래 단위 계수     → results/B_llr6_rep*.csv
  C  RF16 평가: Chowell 원래 설정, 같은 분할로 2,000회 반복                     → results/C_rf16_rep*.csv
  D  RF6 평가: 원문 최적 설정, 같은 분할로 2,000회 반복                         → results/D_rf6_rep*.csv
  E  RF6 하이퍼파라미터 탐색 (원문 격자 10,000조합, 5겹 CV)                     → results/E_rf6_search_*.csv

실행: nohup micromamba run -n precision-oncology python -I 01_cv_long.py > results/run.log 2>&1 &
선택(원문에 없음, diff.md에 기록): StratifiedKFold(shuffle, seed=반복 번호). 정확도·F1·MCC·균형 정확도의
기준값은 학습 조각에서 Youden 지수 최대값. 표준화는 학습 조각 평균·표준편차.
"""
import pathlib, sys, time, warnings
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, balanced_accuracy_score,
                             f1_score, matthews_corrcoef, roc_auc_score, roc_curve)
from sklearn.model_selection import ParameterGrid, StratifiedKFold

HERE = pathlib.Path(__file__).parent
OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
T0 = time.time()
N_REP, CHUNK = 2000, 100
CT = [f"CancerType{i}" for i in range(1, 17)]
F6 = ["TMB", "Systemic_therapy_history", "Albumin", "NLR", "Age"] + CT
F16 = ["TMB", "FCNA", "HED", "HLA_LOH", "MSI", "Sex", "Age", "Systemic_therapy_history", "BMI",
       "Stage", "Drug", "NLR", "Albumin", "Platelets", "HGB"] + CT


def log(msg):
    print(f"[{time.time() - T0:8.0f}s] {msg}", flush=True)


def load():
    t = pd.read_excel(pathlib.Path(__import__("os").environ.get("ALLDATA", HERE / "data/raw/AllData.xlsx")), sheet_name="Chowell_train")
    t["TMB"] = t.TMB.clip(upper=50); t["NLR"] = t.NLR.clip(upper=25); t["Age"] = t.Age.clip(upper=85)
    return t, t.Response.to_numpy()


def metrics(y, p, thr, tag):
    yhat = (p >= thr).astype(int)
    return {f"{tag}_auc": roc_auc_score(y, p), f"{tag}_auprc": average_precision_score(y, p),
            f"{tag}_acc": accuracy_score(y, yhat), f"{tag}_f1": f1_score(y, yhat),
            f"{tag}_mcc": matthews_corrcoef(y, yhat), f"{tag}_bacc": balanced_accuracy_score(y, yhat)}


def youden(y, p):
    fpr, tpr, thr = roc_curve(y, p)
    return thr[np.argmax(tpr - fpr)]


def llr(X, y, C=0.1, l1=1.0, it=100):
    return LogisticRegression(solver="saga", penalty="elasticnet", class_weight="balanced",
                              C=C, l1_ratio=l1, max_iter=it)


def fit_eval(kind, X, y, tr, va, params):
    warnings.simplefilter("ignore", ConvergenceWarning)
    Xtr, Xva = X[tr], X[va]
    row = {}
    if kind == "llr":
        mu, sd = Xtr.mean(0), Xtr.std(0); sd[sd == 0] = 1
        m = llr(None, None, **params).fit((Xtr - mu) / sd, y[tr])
        ptr = m.predict_proba((Xtr - mu) / sd)[:, 1]; pva = m.predict_proba((Xva - mu) / sd)[:, 1]
        b = m.coef_[0] / sd
        row.update({f"coef_{n}": v for n, v in zip(F6, b)})
        row["coef_intercept"] = m.intercept_[0] - np.sum(m.coef_[0] * mu / sd)
    else:
        m = RandomForestClassifier(n_jobs=1, random_state=0, **params).fit(Xtr, y[tr])
        ptr = m.predict_proba(Xtr)[:, 1]; pva = m.predict_proba(Xva)[:, 1]
    thr = youden(y[tr], ptr)
    row.update(metrics(y[tr], ptr, thr, "train")); row.update(metrics(y[va], pva, thr, "cv"))
    return row


def repeated_cv(stage, kind, cols, params, only=None):
    t, y = load(); X = t[cols].to_numpy(float)
    for start in range(0, N_REP, CHUNK):
        f = OUT / f"{stage}_rep{start:04d}.csv"
        if f.exists() or (only is not None and start != only):
            continue
        jobs = []
        for rep in range(start, start + CHUNK):
            for k, (tr, va) in enumerate(StratifiedKFold(5, shuffle=True, random_state=rep).split(X, y)):
                jobs.append((rep, k, tr, va))
        rows = Parallel(n_jobs=-1)(delayed(fit_eval)(kind, X, y, tr, va, params) for _, _, tr, va in jobs)
        df = pd.DataFrame(rows); df.insert(0, "fold", [j[1] for j in jobs]); df.insert(0, "rep", [j[0] for j in jobs])
        df.to_csv(f, index=False)
        log(f"{stage} reps {start}-{start + CHUNK - 1} done")


def search(stage, kind, cols, grid, chunk, only=None):
    t, y = load(); X = t[cols].to_numpy(float)
    folds = list(StratifiedKFold(5, shuffle=True, random_state=0).split(X, y))
    combos = list(ParameterGrid(grid))
    rng = np.random.default_rng(0); order = rng.permutation(len(combos))[:10000]
    for start in range(0, len(order), chunk):
        f = OUT / f"{stage}_search_{start:05d}.csv"
        if f.exists() or (only is not None and start != only):
            continue
        idx = order[start:start + chunk]
        res = Parallel(n_jobs=-1)(delayed(fit_eval)(kind, X, y, tr, va, combos[i]) for i in idx for tr, va in folds)
        rows = []
        for j, i in enumerate(idx):
            aucs = [r["cv_auc"] for r in res[j * 5:(j + 1) * 5]]
            rows.append({**combos[i], "cv_auc_mean": np.mean(aucs)})
        pd.DataFrame(rows).to_csv(f, index=False)
        log(f"{stage} search {start + len(idx)}/{len(order)} done")


GRID_A = {"C": [10.0 ** k for k in range(-3, 4)], "l1": list(np.round(np.arange(0, 1.01, 0.1), 1)),
          "it": list(range(100, 1001, 100))}
GRID_E = {"n_estimators": list(range(100, 1001, 100)), "max_depth": list(range(2, 21, 2)),
          "min_samples_leaf": list(range(2, 21, 2)), "min_samples_split": list(range(2, 21, 2))}
STAGES = {
    "A": lambda o: search("A_llr6", "llr", F6, GRID_A, chunk=770, only=o),
    "B": lambda o: repeated_cv("B_llr6", "llr", F6, {"C": 0.1, "l1": 1.0, "it": 100}, only=o),
    "C": lambda o: repeated_cv("C_rf16", "rf", F16, {"n_estimators": 1000, "max_depth": 8, "min_samples_leaf": 20, "min_samples_split": 2}, only=o),
    "D": lambda o: repeated_cv("D_rf6", "rf", F6, {"n_estimators": 900, "max_depth": 8, "min_samples_leaf": 8, "min_samples_split": 20}, only=o),
    "E": lambda o: search("E_rf6", "rf", F6, GRID_E, chunk=200, only=o),
}

if __name__ == "__main__":
    # 인자 없음: A→E 전부 순서대로(노트북). 인자 "C 1500": C단계의 rep 1500 묶음 하나만(Actions 행렬 작업).
    log("start")
    if len(sys.argv) == 3:
        STAGES[sys.argv[1]](int(sys.argv[2]))
    else:
        for k in "ABCDE":
            STAGES[k](None)
    log("all done")
