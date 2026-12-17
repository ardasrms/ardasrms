import os, sys, time, joblib, torch
from torch import nn
import numpy as np, pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from src.training.train import score


class Net(nn.Module):
    def __init__(self, n):
        super().__init__()
        self.embedding = nn.Embedding(n, 48, padding_idx=0)
        self.rnn = nn.LSTM(48, 48, batch_first=True)
        self.head = nn.Linear(48, 2)

    def forward(self, x):
        values = self.rnn(self.embedding(x))[0]
        return self.head(values[torch.arange(len(x)), (x != 0).sum(1).clamp(min=1) - 1])


class Recurrent:
    def encode(self, x):
        tokenize = self.vec.build_analyzer()
        return torch.tensor(
            [
                ([self.vec.vocabulary_.get(t, -1) + 2 for t in tokenize(s)] + [0] * 40)[
                    :40
                ]
                for s in x
            ]
        )

    def fit(self, a):
        self.vec = CountVectorizer(max_features=18000).fit(a.text)
        self.model = Net(len(self.vec.vocabulary_) + 2)
        opt = torch.optim.Adam(self.model.parameters(), lr=0.004)
        x = self.encode(a.text)
        y = torch.tensor(a.y.to_numpy(), dtype=torch.long)
        for _ in range(5):
            for i in torch.randperm(len(y)).split(64):
                opt.zero_grad()
                loss = nn.functional.cross_entropy(self.model(x[i]), y[i])
                loss.backward()
                opt.step()
        self.model.eval()

    @torch.inference_mode()
    def predict_proba(self, x):
        return torch.cat(
            [self.model(t).softmax(1) for t in self.encode(x).split(128)]
        ).numpy()


class Frozen:
    def __init__(self, l):
        self.name = (
            "dbmdz/bert-base-turkish-cased"
            if l == "tr"
            else "google-bert/bert-base-uncased"
        )
        self.net = None

    def encode(self, x):
        if self.net is None:
            from transformers import AutoTokenizer, AutoModel

            path = os.path.join(os.getenv("WEIGHTS", ""), self.name)
            self.tok = AutoTokenizer.from_pretrained(
                path, do_lower_case="uncased" in self.name
            )
            self.net = (
                AutoModel.from_pretrained(path)
                .eval()
                .to("cuda" if torch.cuda.is_available() else "cpu")
            )
        rows = []
        with torch.inference_mode():
            for i in range(0, len(x), 24):
                b = self.tok(
                    list(x)[i : i + 24],
                    padding=True,
                    truncation=True,
                    max_length=40,
                    return_tensors="pt",
                ).to(self.net.device)
                h = self.net(**b).last_hidden_state
                mask = b.attention_mask.unsqueeze(-1)
                rows.append(((h * mask).sum(1) / mask.sum(1)).cpu().numpy())
        return np.vstack(rows)

    def fit(self, a):
        self.head = LogisticRegression(max_iter=500).fit(self.encode(a.text), a.y)
        self.net = self.tok = None

    def predict_proba(self, x):
        return self.head.predict_proba(self.encode(x))


def run(lang, bert=False, limit=0):
    torch.manual_seed(42)
    torch.set_num_threads(2)
    d = pd.read_csv("data/processed/" + lang + ".csv", keep_default_na=False)
    name = ("BERTurk" if lang == "tr" else "BERT") if bert else "LSTM"
    if limit:
        d = (
            d.groupby("split")
            .sample(frac=1, random_state=42)
            .groupby("split")
            .head(limit)
        )
    t = time.perf_counter()
    model = Frozen(lang) if bert else Recurrent()
    model.fit(d[d.split == "train"])
    file = "models/" + lang + "_" + name + ".joblib"
    joblib.dump(model, file, compress=3)
    score(
        joblib.load(file),
        d,
        name,
        lang,
        t,
        params={
            "limit_per_split": limit,
            "frozen": bert,
            "train_n": sum(d.split == "train"),
        },
    )
