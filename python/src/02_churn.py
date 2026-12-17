"""Geçmiş müşteri davranışlarından terk olasılığı."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(41)
x = pd.DataFrame({
    "pasif_gun": rng.integers(0, 60, 1500),
    "destek_talebi": rng.poisson(2, 1500),
    "uyelik_ay": rng.integers(1, 49, 1500)
})
logit = -3 + .065*x.pasif_gun + .45*x.destek_talebi - .04*x.uyelik_ay
y = rng.binomial(1, 1 / (1 + np.exp(-logit)))
train, test, a, b = train_test_split(x, y, stratify=y, random_state=8)
model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(train, a)
risk = model.predict_proba(test)[:, 1]
print("Test ROC AUC", round(roc_auc_score(b, risk), 3))
report = test.assign(risk=risk)
report["grup"] = pd.cut(risk, [0, .3, .7, 1], labels=["Düşük", "Orta", "Yüksek"])
print(report.grup.value_counts())
report.sort_values("risk", ascending=False).to_csv("risk.csv", index_label="id")
