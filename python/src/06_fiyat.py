"""Kontrollü fiyat denemesinden günlük katkı payı tahmini."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(36)
price = rng.integers(70, 141, 300)
units = rng.poisson(650 * (price/100)**-2.2)
model = LinearRegression().fit(np.log(price[:, None]), np.log(units))
print("Esneklik", round(model.coef_[0], 2))
cost = 55
grid = np.arange(price.min(), price.max()+1)
demand = np.exp(model.predict(np.log(grid[:, None])))
result = pd.DataFrame({"fiyat": grid, "adet": demand, "ciro": grid*demand,
                       "katki": (grid-cost)*demand})
print(result.loc[result.katki.idxmax()].round(2))
print(result[result.fiyat.isin([75, 100, 125, 140])].round())
result.to_csv("fiyat.csv", index=False)
