import shap, joblib, json
from lime.lime_text import LimeTextExplainer


def explain(lang, s):
    vec, clf = [x[1] for x in joblib.load("models/" + lang + "_LR.joblib").steps]
    x = vec.transform([s])
    base = x * 0
    values = shap.LinearExplainer(clf, base)(x).values[0]
    result = dict(
        shap={str(vec.get_feature_names_out()[i]): float(values[i]) for i in x.indices}
    )
    model = joblib.load("models/" + lang + "_LR.joblib")
    result["lime"] = (
        LimeTextExplainer(random_state=42)
        .explain_instance(s, model.predict_proba, num_samples=400)
        .as_list()
    )
    return result


if __name__ == "__main__":
    print(
        json.dumps(
            explain("tr", "Son dakika yeni ekonomi kararı açıklandı"),
            ensure_ascii=False,
            indent=2,
        )
    )
