# Bilgi yoğunluğu ve karar süresi · sentetik konsept
brand= 'InfoLoad'
seed= 163
c= ['4 gösterge', '12 gösterge', 'saniye', '38', '7']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
a,b,unit,m,d=c;labels=[a,b]
x=rng.normal([[float(m)],[float(m)+float(d)]],float(m)*.25,(2,80));v=x.mean(1)
save('experiment',['grup',unit],[(l,t) for l,r in zip(labels,x) for t in r])
h=1.96*np.sqrt(x.var(1,ddof=1).sum()/80);delta=v[1]-v[0]
method='Bağımsız gruplar · A/B'
note=f'Her kolda 80 simülasyon. B − A = {delta:.2f} {unit}. Normal yaklaşımla %95 güven aralığı [{delta-h:.2f}, {delta+h:.2f}]. Etki, veri üretiminde varsayıldı. Katılımcı verisi veya saha bulgusu değildir.'
flow=['Hipotez','A / B','Fark','%95 GA']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
