from pathlib import Path
import joblib, json

weights = {}
for l in ("tr", "en"):
    vec, clf = joblib.load("models/" + l + "_LR.joblib").steps
    weights[l] = dict(
        b=clf[1].intercept_[0],
        v={
            t: [round(v, 6), round(w, 6)]
            for t, v, w in zip(
                vec[1].get_feature_names_out(), vec[1].idf_, clf[1].coef_[0]
            )
        },
    )
Path("frontend/TruthLens_AI_Demo.html").write_text(
    Path("frontend/index.html")
    .read_text(encoding="utf8")
    .replace(
        "demo=false,weights=null",
        "demo=true,weights=" + json.dumps(weights).replace("<", r"\u003c"),
    ),
    encoding="utf8",
)
