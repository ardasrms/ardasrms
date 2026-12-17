import pandas as pd, numpy as np, seaborn as sns, matplotlib.pyplot as plt, json
from wordcloud import WordCloud
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import PrecisionRecallDisplay, RocCurveDisplay
from sklearn.calibration import CalibrationDisplay
from pathlib import Path

out = Path("reports/eda")
out.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", palette=["#5755d9", "#15a59c", "#e98b3b"])


def plot(i, title, fn):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    fn(ax)
    ax.set_title(title, loc="left", pad=16, weight="bold")
    fig.tight_layout()
    fig.savefig(out / ("%02d.png" % i), dpi=145)
    plt.close(fig)


a = pd.concat(
    [
        pd.read_csv("data/processed/" + l + ".csv").assign(lang=l)
        for l in ["tr", "en", "liar"]
    ]
)
t = a[a.lang == "tr"].copy()
t["karakter"] = t.text.str.len()
t["kelime"] = t.text.str.split().str.len()
t["rakam"] = t.text.str.count(r"\d")
t["ünlem"] = t.text.str.count("!")
t["soru"] = t.text.str.count(r"\?")
plot(1, "Temiz kayıt sayısı", lambda ax: a.lang.value_counts().plot.barh(ax=ax))
plot(
    2,
    "Etiket dağılımı • 1 risk sınıfı",
    lambda ax: pd.crosstab(a.lang, a.y, normalize="index").plot.barh(
        stacked=True, ax=ax
    ),
)
plot(
    3,
    "TR • Yayın kanalı ve sınıf",
    lambda ax: pd.crosstab(t.source, t.y).plot.barh(ax=ax),
)
plot(
    4,
    "TR • Başlık uzunluğu",
    lambda ax: sns.histplot(t, x="karakter", hue="y", bins=30, ax=ax),
)
plot(5, "TR • Sözcük sayısı", lambda ax: sns.boxplot(t, x="kelime", y="source", ax=ax))
plot(
    6,
    "TR • Sayısal özellikler",
    lambda ax: sns.heatmap(
        t.select_dtypes("number").drop(columns="group").corr(),
        annot=True,
        cmap="coolwarm",
        center=0,
        ax=ax,
    ),
)
for n in [1, 2, 3]:
    vec = CountVectorizer(
        ngram_range=(n, n), min_df=4, stop_words=["ve", "bir", "ile", "bu", "için"]
    )
    freq = pd.Series(
        np.asarray(vec.fit_transform(t.key).sum(0))[0],
        index=vec.get_feature_names_out(),
    ).sort_values()
    plot(
        n + 6,
        "TR • En sık " + str(n) + "-gram",
        lambda ax: freq.tail(9).plot.barh(ax=ax),
    )
    if n == 1:
        wc = WordCloud(
            width=1100,
            height=500,
            background_color="white",
            random_state=42,
            font_path="assets/DejaVuSans.ttf",
            colormap="viridis",
        ).generate_from_frequencies(freq.to_dict())
        wc.to_file(str(out / "10.png"))
plot(
    11,
    "Ayrılan kayıtlar",
    lambda ax: pd.crosstab(a.lang, a.split).plot.barh(stacked=True, ax=ax),
)
plot(
    12,
    "TR • Sınıfa göre soru işareti görülme oranı",
    lambda ax: t.assign(s=t.soru.gt(0)).groupby("y").s.mean().plot.barh(ax=ax),
)
plot(
    13,
    "TR • Başlık başına rakam",
    lambda ax: t.groupby("source").rakam.mean().plot.barh(ax=ax),
)
plot(
    14,
    "TR • Sözcük ve karakter ilişkisi",
    lambda ax: sns.scatterplot(t, x="kelime", y="karakter", hue="y", alpha=0.3, ax=ax),
)
stats = pd.DataFrame(
    {l: json.load(open("reports/" + l + "_data.json")) for l in ["tr", "en", "liar"]}
).T
plot(
    15, "Temizlik • Yinelenen anahtarlar", lambda ax: stats.duplicates.plot.barh(ax=ax)
)
plot(
    16,
    "Boş başlık veya ifade",
    lambda ax: stats.missing.map(lambda d: d["text"]).plot.barh(ax=ax),
)
for i, d in enumerate(
    [PrecisionRecallDisplay, RocCurveDisplay, CalibrationDisplay], 17
):

    def chart(ax):
        for l in ["tr", "en", "liar"]:
            name = Path("models/" + l + ".txt").read_text()
            z = np.load("reports/" + l + name + ".npz")
            d.from_predictions(z["y"], z["p"], name=l + " / " + name, ax=ax)

    plot(i, ["Kesinlik ve duyarlılık", "ROC", "Kalibrasyon"][i - 17], chart)
