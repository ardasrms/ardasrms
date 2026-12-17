"""Türkçe yorumlar için açıklanabilir bir sözlük tabanı."""
import re
from collections import Counter
from pathlib import Path
import pandas as pd

sample = ["Kargo geç geldi", "Kargo yavaş", "Ürün iyi değil",
          "Destek harika", "Kargo hızlı", "Ürün kırık",
          "Kargo gecikti", "Destek kötü", "Ürün iyi", "Kargo geldi"]
path = Path("yorumlar.txt")
comments = path.read_text(encoding="utf8").splitlines() if path.exists() else sample
weights = dict.fromkeys("iyi hızlı harika güzel".split(), 1)
weights.update(dict.fromkeys("geç yavaş kırık gecikti kötü".split(), -1))
issues = Counter()
rows = []
for comment in comments:
    words = re.findall(r"[a-zçğıöşü]+", comment.translate(str.maketrans("İI","iı")).lower())
    score = sum(weights.get(w, 0) * (-1 if words[i+1:i+2] == ["değil"] else 1)
                for i, w in enumerate(words))
    tag = "Olumsuz" if score < 0 else "Olumlu" if score > 0 else "Nötr"
    if score < 0:
        issues.update(set(words) & {"ürün", "destek", "kargo"})
    rows.append((comment, tag))
df = pd.DataFrame(rows, columns=["yorum", "duygu"])
print(df.duygu.value_counts())
print(issues.most_common())
df.to_csv("duygu.csv", index=False)
