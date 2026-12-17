"""Trend ve yıllık mevsimsellik ile aylık tahmin."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(14)
def design(t):
    angle = 2*np.pi*t/12
    return np.column_stack([t, np.sin(angle), np.cos(angle)])

t = np.arange(60)
sales = 700 + 8*t + 130*np.sin(2*np.pi*t/12) + rng.normal(0, 30, len(t))
# Son yılı eğitimden ayır ve geçen yılın aynı ayıyla karşılaştır.
model = LinearRegression().fit(design(t[:-12]), sales[:-12])
pred = model.predict(design(t[-12:]))
print("Model MAE", round(mean_absolute_error(sales[-12:], pred), 2))
print("Baz MAE", round(mean_absolute_error(sales[-12:], sales[-24:-12]), 2))
model.fit(design(t), sales)
future = model.predict(design(np.arange(60, 64)))
report = pd.DataFrame({"ay": pd.date_range("2027-01", periods=4, freq="MS"),
                       "adet": future.round().astype(int)})
print(report)
report.to_csv("tahmin.csv", index=False)
