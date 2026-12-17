import time, psutil, sys, json, joblib
import pandas as pd, numpy as np
from sklearn import metrics as m
from sklearn.calibration import calibration_curve, CalibratedClassifierCV
from sklearn.model_selection import GridSearchCV, StratifiedGroupKFold
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC
from xgboost import XGBClassifier


def score(model, d, name, lang, start, cv=None, params=None):
    r = dict(
        lang=lang, model=name, train_s=time.perf_counter() - start, cv=cv, params=params
    )
    for part in ["valid", "test"]:
        a = d[d.split == part]
        t = time.perf_counter()
        p = model.predict_proba(a.text)[:, 1]
        pred = (p >= 0.5).astype(int)
        y = a.y
        r[part + "_ms"] = 1000 * (time.perf_counter() - t) / len(y)
        r[part + "_macro"] = m.f1_score(y, pred, average="macro")
        if part == "test":
            r.update(
                n=len(y),
                accuracy=m.accuracy_score(y, pred),
                precision=m.precision_score(y, pred, zero_division=0),
                recall=m.recall_score(y, pred),
                f1=m.f1_score(y, pred),
                auc=m.roc_auc_score(y, p),
                logloss=m.log_loss(y, p),
                brier=m.brier_score_loss(y, p),
                confusion=m.confusion_matrix(y, pred).tolist(),
                report=m.classification_report(
                    y, pred, output_dict=True, zero_division=0
                ),
                rss_MB=psutil.Process().memory_info().rss / 1e6,
            )
            if lang == "tr":
                mask = a.source.str.startswith("Teyit")
                r["teyit_macro"] = m.f1_score(y[mask], pred[mask], average="macro")
            np.savez("reports/" + lang + name + ".npz", y=y, p=p)
            r["calibration"] = [v.tolist() for v in calibration_curve(y, p, n_bins=10)]
    print(name, r["valid_macro"], r["test_macro"], flush=True)
    json.dump(
        r, open("reports/" + lang + "_" + name + ".json", "w"), indent=2, default=float
    )
    return r["valid_macro"]


def train(lang):
    d = pd.read_csv("data/processed/" + lang + ".csv", keep_default_na=False)
    a = d[d.split == "train"]
    best = -1
    for name, clf, k, v in [
        ("LR", LogisticRegression(max_iter=500), "C", [1, 8]),
        ("NB", MultinomialNB(), "alpha", [0.2, 1]),
        (
            "SVM",
            CalibratedClassifierCV(LinearSVC(random_state=42), cv=3),
            "estimator__C",
            [0.5, 2],
        ),
        ("Tree", DecisionTreeClassifier(random_state=42), "max_depth", [12, 40]),
        (
            "RF",
            RandomForestClassifier(
                n_estimators=55, max_depth=60, random_state=42, n_jobs=2
            ),
            "min_samples_leaf",
            [1, 2],
        ),
        (
            "XGB",
            XGBClassifier(n_estimators=80, n_jobs=2, random_state=42),
            "max_depth",
            [4, 8],
        ),
        ("KNN", KNeighborsClassifier(metric="cosine"), "n_neighbors", [7, 21]),
    ]:
        start = time.perf_counter()
        pipe = Pipeline(
            [
                (
                    "vec",
                    TfidfVectorizer(
                        min_df=2,
                        ngram_range=(1, 2),
                        max_features=20000,
                        sublinear_tf=True,
                    ),
                ),
                ("clf", clf),
            ]
        )
        grid = GridSearchCV(
            pipe,
            {"clf__" + k: v},
            scoring="f1_macro",
            cv=StratifiedGroupKFold(3, shuffle=True, random_state=42),
            error_score="raise",
        )
        grid.fit(a.text, a.y, groups=a.group)
        file = "models/" + lang + "_" + name + ".joblib"
        joblib.dump(grid.best_estimator_, file, compress=3)
        val = score(
            joblib.load(file), d, name, lang, start, grid.best_score_, grid.best_params_
        )
        if val > best:
            best = val
            open("models/" + lang + ".txt", "w").write(name)


if __name__ == "__main__":
    train(sys.argv[1])
