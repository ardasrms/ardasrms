# Sadakat programı lansmanı · sentetik konsept
brand= 'LoyaltyPlus'
seed= 113
c= ['Kural tasarımı', 'Kasa entegrasyonu', 'Mobil akış', 'Puan testi', 'Pilot yayın']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
labels=c;v=rng.integers(2,12,5).tolist();a,b,d,e,f=v
starts=[0,a,a,a+max(b,d),a+max(b,d)+e]
save('jira',['Summary','Issue Type','Start day','Duration','Depends on'],zip(c,['Task']*5,starts,v,['','1','1','2,3','4']))
unit='gün';method='Kritik yol · Gantt'
note=f'2 ve 3 paralel, 4 ikisini bekler. Kritik yol 1 → {2 if b>=d else 3} → 4 → 5. En erken bitiş {starts[-1]+f}. gün. Paralel kolların süre farkı {abs(b-d)} gün. Kaynak kısıtı yok varsayıldı.'
flow=[c[0],c[1]+' / '+c[2],c[3],c[4]]

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
