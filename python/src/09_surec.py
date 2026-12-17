"""Başlangıç ve bitiş kayıtlarından işlem süresi ve tekrar maliyeti."""
import pandas as pd

events = []
for case in range(1, 101):
    time = pd.Timestamp("2026-02-01") + pd.Timedelta(hours=case)
    steps = ["Kayıt", "Kontrol", "Onay", "Sevk"]
    if case % 5 == 0:
        steps.insert(2, "Kontrol")
    for step in steps:
        minutes = {"Kayıt": 3, "Kontrol": 14, "Onay": 7, "Sevk": 5}[step] + case % 3
        finish = time + pd.Timedelta(minutes=minutes)
        events.append((case, step, time, finish))
        time = finish
df = pd.DataFrame(events, columns=["dosya", "adim", "basla", "bitir"])
df = df.sort_values(["dosya", "basla"])
df["dk"] = (df.bitir - df.basla).dt.total_seconds()/60
df["tekrar"] = df.duplicated(["dosya", "adim"])
df["ek_maliyet"] = df.dk * df.tekrar * 4  # dakika başına 4 TL
report = df.groupby("adim").agg(ortalama=("dk","mean"), toplam=("dk","sum"),
                                tekrar=("tekrar","sum"), ek_tl=("ek_maliyet","sum"))
print(report.sort_values("toplam", ascending=False))
report.to_csv("surec.csv")
