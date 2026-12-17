import re, time, joblib, functools, collections, math
from pathlib import Path
from src.preprocessing.data import clean
from src.chatbot.lens import closest, evidence


def language(t):
    if re.search("[ıİŞşğĞçÇöÖüÜ]", t):
        return "tr"
    words = set(t.lower().split())
    return (
        "tr"
        if words.intersection(
            "ve bir bu son haber yeni dolar oldu ile var yok kadar daha ilk sonra ne neden mi ediyor arttı".split()
        )
        else "en"
    )


@functools.lru_cache(8)
def get(lang):
    name = Path("models/" + lang + ".txt").read_text().strip()
    return name, joblib.load("models/" + lang + "_" + name + ".joblib")


def analyze(text, lang, old, mode):
    start = time.perf_counter()
    t = clean(text)
    if len(t) < 3:
        raise ValueError("text")
    lang = language(t) if lang == "auto" else lang
    en = lang == "en"
    dataset = (
        ("en" if Path("models/en.txt").exists() and mode != "claim" else "liar")
        if en
        else "tr"
    )
    name, model = get(dataset)
    sentences = re.split(r"(?<=[.!?])\s+", t)
    sample = " ".join(sentences[:2])[:450]
    tokens = re.findall(r"\w+", t.lower())
    count = collections.Counter(
        w
        for w in tokens
        if len(w) > 2
        and w
        not in "this that the for from with and bir olan için daha ile gibi çok".split()
    )
    words = list(count)[:24]
    p, *rest = model.predict_proba(
        [sample]
        + [re.sub(r"\b" + re.escape(w) + r"\b", "", sample, flags=re.I) for w in words]
    )[:, 1]
    impact = dict(
        sorted(
            [
                (w, round(float(p - v), 5))
                for w, v in zip(words, rest)
                if abs(p - v) > 0.00001
            ],
            key=lambda x: -abs(x[1]),
        )[:7]
    )
    flags = re.findall(
        r"\b(?:şok|flaş|inanılmaz|gizli|kesinlikle|skandal|son dakika|hemen paylaş|shocking|secret|unbelievable|guaranteed|breaking|click here)\b|!{2,}",
        t,
        re.I,
    )
    pos = sum(
        tokens.count(i)
        for i in "başarı barış kazandı umut iyi peace success great wins hope".split()
    )
    neg = sum(
        tokens.count(i)
        for i in "kriz kötü öldü kayıp savaş tehlike crisis war death loss danger".split()
    )
    cat = {
        "Economy": "faiz ekonomi piyasa banka dolar market bank economy prices",
        "Science": "bilim nasa ay dünya teknoloji uzay earth sun space moon research",
        "Politics": "seçim meclis başkan bakan election president government congress",
        "Sport": "gol lig maç futbol league football goal",
        "Health": "sağlık aşı hastane health vaccine hospital",
    }
    scores = {k: sum(x in tokens for x in v.split()) for k, v in cat.items()}
    status, sources = evidence(t, en)
    similar = [
        dict(text=old[i][:160], score=round(s, 3))
        for i, s in closest(t[:1000], [v[:1000] for v in old])
    ]
    return dict(
        text=t,
        mode=mode,
        lang=lang,
        model=dataset + " / " + name,
        risk=float(p),
        uncertainty=1 - abs(2 * float(p) - 1),
        impact=impact,
        flags=flags,
        clickbait=bool(flags or t.count("?") > 1),
        sentiment="positive" if pos > neg else "negative" if neg > pos else "neutral",
        category=max(scores, key=scores.get) if max(scores.values()) else "General",
        keywords=[w for w, _ in count.most_common(8)],
        summary=sample,
        status=status,
        sources=sources,
        similar=similar,
        ms=round(1000 * (time.perf_counter() - start), 2),
    )
