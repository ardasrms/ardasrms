from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
import numpy as np,json
rng=np.random.default_rng(2026)
# Synthetic, independent observations: debt-service share, late payments, utilization.
x=rng.uniform(size=(3000,3));x[:,1]=rng.integers(0,7,len(x))/6
prob=1/(1+np.exp(4.5-x@[3.2,2.7,1.8]))
y=rng.binomial(1,prob)
model=LogisticRegression().fit(x[:2400],y[:2400])
test=model.predict_proba(x[2400:])[:,1]
result=dict(intercept=model.intercept_[0],weights=model.coef_[0].tolist(),synthetic_test_auc=roc_auc_score(y[2400:],test))
Path('model.json').write_text(json.dumps(result,indent=2))
print(result)
