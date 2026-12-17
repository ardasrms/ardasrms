from pathlib import Path
from urllib.request import urlretrieve
import hashlib

urls = {
    "tr.csv": "https://huggingface.co/datasets/isakulaksiz/turkish-fake-news-detection/resolve/main/dataset.csv",
    "liar.zip": "https://www.cs.ucsb.edu/~william/data/liar_dataset.zip",
    "w.csv": "https://zenodo.org/records/4561253/files/WELFake_Dataset.csv",
}
for name, url in urls.items():
    p = Path("data/raw") / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        q = p.with_suffix(".part")
        urlretrieve(url, q)
        q.replace(p)
    print(name, hashlib.sha256(p.read_bytes()).hexdigest())
    if (
        name == "w.csv"
        and hashlib.md5(p.read_bytes()).hexdigest()
        != "73c9675a4b3d09f86a6933d0b8d7d908"
    ):
        raise ValueError("WELFake checksum")
