"""CRM ve ERP dışa aktarımlarını SQLite tablosunda birleştirir."""
from io import StringIO
from pathlib import Path
import sqlite3
import pandas as pd

def read(name, sample):
    source = name if Path(name).exists() else StringIO(sample)
    return pd.read_csv(source, dtype={"id": "string"})

crm = read("crm.csv", "id,il\n01, Ankara\n02,Bursa\n03,İzmir\n04,Van\n")
erp = read("erp.csv", "id,tutar\n01,240\n02,180\n02,180\n03,90\n04,?\n09,15\n")
for df in [crm, erp]:
    df["id"] = df.id.str.strip().replace("", pd.NA)
crm["il"] = crm.il.str.strip()
erp["tutar"] = pd.to_numeric(erp.tutar, errors="coerce")
print("Girdi", len(erp))
# Bu aktarımda her müşteri için tek bakiye bulunur.
unique = erp.drop_duplicates()
print("Tekil", len(unique))
valid = unique.dropna(subset=["id", "tutar"])
print("Geçerli", len(valid))
merged = valid.merge(crm.dropna().drop_duplicates(), on="id", validate="one_to_one")
print("Eşleşen", len(merged))
if merged.empty:
    raise ValueError("Boş aktarım durduruldu")
with sqlite3.connect("analiz.db") as db:
    merged.to_sql("bakiye", db, if_exists="replace", index=False)
    print(pd.read_sql("SELECT il, SUM(tutar) AS toplam FROM bakiye GROUP BY il", db))
