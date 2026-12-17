# Pazarlama kanalı seçimi · sentetik konsept
brand= 'ChannelMix'
seed= 146
c= ['Dönüşüm', 'Erişim', 'Harcama', '55', '15']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
w=np.array([int(c[3]),int(c[4]),100-int(c[3])-int(c[4])])
x=rng.integers(5,101,(5,3));save('options',['aday']+c[:3],zip(labels,*x.T))
r=(x-x.min(0))/np.maximum(np.ptp(x,axis=0),1);r[:,2]=1-r[:,2]
v=r@w;unit='puan';method='Ağırlıklı toplam'
note=f'İlk iki ölçüt fayda, üçüncü maliyet. Min–maks normalizasyonu sonrası ağırlıklar {w.tolist()}. İlk sırada {labels[v.argmax()]}. İlk ölçütten maliyete 10 puan aktarınca lider {labels[(r@(w+[-10,0,10])).argmax()]}.'
flow=c[:3]+['Sıralama']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
