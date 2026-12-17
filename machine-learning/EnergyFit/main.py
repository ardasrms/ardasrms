# Enerji tüketim tahmini · sentetik konsept
brand= 'EnergyFit'
seed= 135
c= ['çalışma saati', 'üretim hacmi', 'yalıtım skoru', 'Forest']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.tree import DecisionTreeClassifier,DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier,RandomForestRegressor
from sklearn.neighbors import KNeighborsClassifier
m=c[-1];reg=m in ['Ridge','Forest','TreeR']
model=dict(Logit=LogisticRegression(),Tree=DecisionTreeClassifier(max_depth=4,random_state=seed),TreeR=DecisionTreeRegressor(max_depth=5,random_state=seed),Forest=RandomForestRegressor(n_estimators=50,random_state=seed),ForestC=RandomForestClassifier(n_estimators=50,random_state=seed),KNN=KNeighborsClassifier(9),Ridge=Ridge())[m]
x=rng.integers(0,101,(800,3));z=x@rng.uniform(.2,.9,3)*1.-x[:,2]+rng.normal(0,13,800)
y=100+z if reg else (z>np.median(z[:600])).astype(int)
p=model.fit(x[:600],y[:600]).predict(x[600:])
save('data',c[:3]+['hedef','tahmin'],[list(a)+[b,d] for a,b,d in zip(x,y,['']*600+list(p))])
loss=np.abs(y[600:]-p) if reg else 100*(y[600:]==p)
v=loss.reshape(5,-1).mean(axis=1);unit='MAE' if reg else '%'
method=type(model).__name__
note=f'Girdiler 0–100 endeksli. İlk 600 kayıt eğitim, kalan 200 kayıt beş eşit test dilimi. {"Ortalama mutlak hata" if reg else "Doğruluk"} {loss.mean():.2f} {unit}. Hedef sentetik bağıntıdan üretildi. Gerçek doğrulama gerekir.'
flow=['Endeks','600 / 200',m,unit]

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
