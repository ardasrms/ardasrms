import pandas as pd, numpy as np, joblib, json
from sklearn.base import clone
from sklearn.metrics import f1_score, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit

a = pd.read_csv("data/processed/liar.csv").fillna("unknown")
i, j = next(
    GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42).split(
        a, groups=a.source
    )
)
b = a.iloc[j]
c = a.iloc[i]
c = c[~c.group.isin(b.group)]
lr = clone(joblib.load("models/liar_LR.joblib")).fit(c.text, c.y)
d = pd.read_csv("data/processed/tr.csv")
t = d[(d.split == "test") & d.source.str.startswith("Teyit")]
p = joblib.load("models/tr_SVM.joblib").predict(t.text)
json.dump(
    dict(
        speaker_holdout=dict(
            train=len(c),
            test=len(b),
            macro=f1_score(b.y, lr.predict(b.text), average="macro"),
            shared_speakers=len(set(b.source) & set(c.source)),
        ),
        teyit=dict(
            n=len(t),
            confusion=confusion_matrix(t.y, p).tolist(),
            macro=f1_score(t.y, p, average="macro"),
        ),
    ),
    open("reports/robustness.json", "w"),
    indent=2,
)
