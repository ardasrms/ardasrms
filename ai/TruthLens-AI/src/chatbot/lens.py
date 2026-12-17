import re, json, os, functools
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

cards = json.load(open("data/external/evidence.json", encoding="utf8"))


def key(t):
    return re.sub(r"[^\w ]", "", t.lower().strip().rstrip(".").replace("’", "'"))


@functools.lru_cache(1)
def encoder():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(os.environ["EMBED"])


def closest(query, items):
    if not items:
        return []
    if os.getenv("EMBED"):
        import faiss

        vectors = encoder().encode([query] + items, normalize_embeddings=True)
        ix = faiss.IndexFlatIP(vectors.shape[1])
        ix.add(vectors[1:])
        scores, ids = ix.search(vectors[:1], min(4, len(items)))
        return [(int(i), float(v)) for i, v in zip(ids[0], scores[0]) if v > 0.48]
    mat = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(
        [query] + items
    )
    s = (mat[1:] @ mat[0].T).toarray().ravel()
    return [(int(i), float(s[i])) for i in s.argsort()[::-1][:4] if s[i] > 0.23]


def evidence(t, en):
    for c in cards:
        for i, v in enumerate(c[:4]):
            if t.strip().rstrip(".").lower().replace("’", "'") == v.lower():
                return ("supported" if i < 2 else "contradicted"), [
                    dict(text=c[int(en)], url=c[-1])
                ]
    ids = closest(t, [c[int(en)] for c in cards])
    return "unknown", [
        dict(text=cards[i][int(en)], url=cards[i][-1]) for i, _ in ids[:2]
    ]


def answer(q, r, en):
    q = q.lower()

    def tr(a, b):
        return b if en else a

    refs = " ".join(dict.fromkeys(i["url"] for i in r["sources"]))
    if re.search("özet|summar", q):
        return r["summary"]
    if re.search("benzer|similar", q):
        return " • ".join(i["text"] for i in r["similar"]) or tr(
            "Benzer kayıt yok.", "No similar records."
        )
    if re.search("nasıl|how", q):
        return tr(
            "Özgün açıklamayı bul, tarih ve bağlamı karşılaştır, bağımsız ikinci kaynak ara.",
            "Find the original statement, check dates and context, then look for independent coverage.",
        )
    if re.search("kaynak|source|kanıt|evidence|support|destek|doğru|true", q):
        status = {
            "supported": tr("Kart destekliyor.", "Supported by card."),
            "contradicted": tr("Kartla çelişiyor.", "Card contradicts claim."),
            "unknown": tr("Doğrulanamadı.", "Unverified."),
        }[r["status"]]
        return (
            status
            + " "
            + tr(
                "Yayıncı puanlanmadı. İlgili kayıtlar: ",
                "Publisher unrated. Related records: ",
            )
            + refs
        )
    return (
        tr("Dil işaretleri: ", "Language cues: ")
        + (", ".join(r["flags"]) or "—")
        + tr(". Modeli etkileyen sözcükler: ", ". Influential words: ")
        + ", ".join(r["impact"])
        + tr(". Bunlar kanıt değildir.", ". These are not evidence.")
    )
