"""İzinli HTML kataloglarını SKU bazında karşılaştırır."""
from html.parser import HTMLParser
from urllib.request import urlopen
from datetime import datetime, timezone
from pathlib import Path
import csv
import sys

class Catalog(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "article" and "data-sku" in data:
            self.rows.append((data["data-sku"], data["data-store"],
                              float(data["data-price"]), int(data["data-stock"]),
                              data.get("data-promo", "")))

parser = Catalog()
# Parametre verilmezse çevrimdışı katalog kullanılır.
if len(sys.argv) > 1:
    for url in sys.argv[1:]:
        if not url.startswith("https://"):
            raise ValueError("HTTPS katalog adresi gerekli")
        with urlopen(url, timeout=10) as response:
            parser.feed(response.read().decode("utf8"))
else:
    for store, price, stock, promo in [
        ("A", 899, 5, "Kupon"), ("B", 849, 0, ""),
        ("C", 879, 12, "Kargo ücretsiz"), ("D", 939, 8, "")]:
        parser.feed(f'<article data-sku="X1" data-store="{store}" data-price="{price}" '
                    f'data-stock="{stock}" data-promo="{promo}"></article>')
parser.close()
if not parser.rows:
    raise ValueError("Katalog şeması eşleşmedi")
path = Path("pazar.csv")
now = datetime.now(timezone.utc).isoformat()
with path.open("a", newline="", encoding="utf8") as out:
    writer = csv.writer(out)
    if out.tell() == 0:
        writer.writerow(["tarih", "sku", "magaza", "tl", "stok", "kampanya"])
    for row in parser.rows:
        writer.writerow([now, *row])
for sku in sorted({r[0] for r in parser.rows}):
    offers = [r for r in parser.rows if r[0] == sku and r[3] > 0]
    print(sku, min(offers, key=lambda r: r[2], default="Stok yok"))
