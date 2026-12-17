"""Bağımsız ziyaretçiler, tek gösterim ve ikili dönüşüm."""
import numpy as np
from scipy.stats import chi2_contingency, norm

# Satırlar A ve B, sütunlar dönüşen ve dönüşmeyen ziyaretçiler.
table = np.array([[408, 3592], [476, 3524]])
n = table.sum(axis=1)
rates = table[:, 0] / n
delta = rates[1] - rates[0]
se = np.sqrt(np.sum(rates * (1-rates) / n))
low, high = delta + np.array([-1, 1]) * norm.ppf(.975) * se
chi, p, _, expected = chi2_contingency(table, correction=False)
if expected.min() < 5:
    raise ValueError("Küçük örneklem için kesin test kullanın.")
print("A ve B", rates)
print(f"Fark {100*delta:.2f} yüzde puan")
print(f"%95 yaklaşık güven aralığı [{100*low:.2f}, {100*high:.2f}]")
print(f"p = {p:.5f}")
print("Anlamlı fark" if p < .05 else "Fark için yeterli kanıt yok")
