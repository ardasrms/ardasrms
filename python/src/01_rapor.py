"""Haftalık KPI raporu. İsteğe bağlı giriş: satis.xlsx, Sayfa1."""
from pathlib import Path
from email.message import EmailMessage
import os
import smtplib
import pandas as pd
from openpyxl.chart import BarChart, Reference

if Path("satis.xlsx").exists():
    df = pd.read_excel("satis.xlsx")
else:
    df = pd.DataFrame({
        "tarih": pd.date_range("2026-01-05", periods=28),
        "ciro": [1800 + i * 43 + i % 4 * 200 for i in range(28)],
        "maliyet": [1400 + i * 20 for i in range(28)]
    })
df["tarih"] = pd.to_datetime(df.tarih)
df["kar"] = df.ciro - df.maliyet
weekly = df.resample("W", on="tarih")[["ciro", "kar"]].sum()
weekly["marj"] = weekly.kar / weekly.ciro.replace(0, float("nan"))
with pd.ExcelWriter("haftalik.xlsx", engine="openpyxl") as writer:
    weekly.to_excel(writer, sheet_name="KPI")
    sheet = writer.sheets["KPI"]
    for key in "ABCD":
        sheet.column_dimensions[key].width = 22
    for cell in sheet["D"][1:]:
        cell.number_format = "0.0%"
    chart = BarChart()
    chart.title = "Haftalık ciro ve kâr (TL)"
    chart.add_data(Reference(sheet, min_col=2, max_col=3,
                             min_row=1, max_row=len(weekly)+1), titles_from_data=True)
    chart.set_categories(Reference(sheet, min_col=1, min_row=2, max_row=len(weekly)+1))
    sheet.add_chart(chart, "F2")
print(weekly.round(3))

# Yalnızca açıkça etkinleştirildiğinde gönder.
if os.getenv("KPI_SEND") == "1":
    msg = EmailMessage()
    msg["From"], msg["To"] = os.environ["SMTP_USER"], os.environ["KPI_TO"]
    msg["Subject"] = "Haftalık satış raporu"
    msg.set_content("Ciro, kâr ve marj raporu ektedir.")
    msg.add_attachment(Path("haftalik.xlsx").read_bytes(), maintype="application",
                       subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                       filename="haftalik.xlsx")
    with smtplib.SMTP_SSL(os.environ["SMTP_HOST"], 465, timeout=20) as server:
        server.login(msg["From"], os.environ["SMTP_PASS"])
        server.send_message(msg)
