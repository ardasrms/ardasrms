# Sipariş girişi otomasyonu · sentetik konsept
brand= 'OrderBot'
seed= 181
c= ['Form aktarımı', '3800', '9', '3', '220000']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
n,a,b,cost=map(float,c[1:]);labels=['%60','%70','%80','%90','%100']
v=n*(a-b)*np.arange(6,11)/600;unit='saat/ay'
save('roi',['benimseme','saat','geri dönüş (ay)'],zip(labels,v,cost/(v*200)))
method=c[0]+' · kapasite'
note=f'Ayda {n:g} işlem, işlem başına {a:g} → {b:g} dakika. Saat değeri 200 TL, yatırım {cost:g} TL. %80 kullanımda teorik geri dönüş {cost/(v[2]*200):.1f} ay. Boşalan süre nakit tasarrufu garantilemez.'
flow=['Mevcut',c[0],'Kapasite','Geri dönüş']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
