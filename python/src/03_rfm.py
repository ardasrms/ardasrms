"""Sepet başına tek kayıt üzerinden RFM kümeleri."""
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(29)
end = pd.Timestamp("2026-12-01")
sales = pd.DataFrame({
    "id": rng.integers(1, 501, 3200),
    "tarih": end - pd.to_timedelta(rng.integers(1, 366, 3200), unit="D"),
    "tutar": rng.integers(50, 950, 3200)
})
rfm = sales.groupby("id").agg(R=("tarih", "max"), F=("tutar", "size"), M=("tutar", "sum"))
rfm.R = (end - rfm.R).dt.days
features = StandardScaler().fit_transform(np.log1p(rfm))
rfm["kume"] = KMeans(n_clusters=3, n_init=20, random_state=4).fit_predict(features)
summary = rfm.groupby("kume").agg(gun=("R","mean"), adet=("F","mean"),
                                 tutar=("M","mean"), kisi=("M","size"))
# Kampanya önceliğini küme ortalamaları belirler.
summary["oneri"] = np.where(summary.gun > rfm.R.mean(), "Geri kazan",
                            np.where(summary.tutar > rfm.M.mean(), "Sadakat", "Çapraz satış"))
print(summary.round(1))
rfm.join(summary.oneri, on="kume").to_csv("segment.csv")
