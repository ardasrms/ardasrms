import re, html, unicodedata, zipfile, json
import pandas as pd, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedGroupKFold
from scipy.sparse.csgraph import connected_components
from scipy.sparse import vstack


def clean(t):
    return " ".join(
        re.sub("<[^>]*>", " ", unicodedata.normalize("NFC", html.unescape(t))).split()
    )


def load(lang):
    if lang == "tr":
        a = pd.read_csv("data/raw/tr.csv")
        return pd.DataFrame(dict(text=a.title, y=1 - a.status, source=a.Resource))
    if lang == "liar":
        z = zipfile.ZipFile("data/raw/liar.zip")
        a = pd.concat(
            [
                pd.read_csv(
                    z.open(i + ".tsv"),
                    sep="\t",
                    header=None,
                    quoting=3,
                    usecols=[1, 2, 4],
                )
                for i in ("train", "valid", "test")
            ]
        )
        return pd.DataFrame(
            dict(
                text=a[2],
                y=a[1].map({"false": 1, "pants-fire": 1, "true": 0, "mostly-true": 0}),
                source=a[4],
            )
        )
    a = pd.read_csv("data/raw/w.csv")
    assert a.label.value_counts().to_dict() == {1: 37106, 0: 35028}
    print(
        a.assign(reuters=a.text.fillna("").str.contains("Reuters"))
        .groupby("label")
        .reuters.sum()
    )
    return pd.DataFrame(dict(text=a.title, y=a.label, source="WELFake"))


def prepare(lang):
    a = load(lang)
    stats = dict(
        raw=len(a),
        missing=a.isna().sum().to_dict(),
        labels=a.y.value_counts().to_dict(),
    )
    a = a.dropna(subset=["text", "y"]).copy()
    a["text"] = a.text.map(clean)
    a["key"] = a.text.str.lower().str.replace(r"[\W_]+", " ", regex=True).str.strip()
    a = a[a.key.str.len() > 8]
    stats["duplicates"] = int(a.key.duplicated().sum())
    a = (
        a[a.groupby("key").y.transform("nunique") == 1]
        .drop_duplicates("key")
        .reset_index(drop=True)
    )
    a.y = a.y.astype(int)
    x = TfidfVectorizer(
        ngram_range=(1, 2), max_df=0.04, dtype=np.float32
    ).fit_transform(a.key)

    def block(b):
        v = b @ x.T
        v.data[v.data < 0.72] = 0
        v.eliminate_zeros()
        return v

    a["group"] = connected_components(
        vstack([block(x[i : i + 512]) for i in range(0, len(a), 512)]), directed=False
    )[1]
    for i, (_, idx) in enumerate(
        StratifiedGroupKFold(6, shuffle=True, random_state=42).split(a, a.y, a.group)
    ):
        a.loc[idx, "split"] = ["test", "valid", "train", "train", "train", "train"][i]
    assert a.groupby("group").split.nunique().max() == 1
    stats.update(
        used=len(a),
        groups=int(a.group.nunique()),
        split=a.split.value_counts().to_dict(),
    )
    print(stats)
    json.dump(stats, open("reports/" + lang + "_data.json", "w"))
    a.to_csv("data/processed/" + lang + ".csv", index=False)
    return a


if __name__ == "__main__":
    import sys

    prepare(sys.argv[1])
