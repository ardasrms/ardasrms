# İzin talebi yanıt süresi · sentetik konsept
brand= 'LeavePlan'
seed= 125
c= ['saat', '48', '54']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
unit,t,m=c;t=int(t);m=float(m)
x=rng.poisson(np.linspace(.8,1.2,5)[:,None]*m,(5,40))
v=x.mean(axis=1);ok=v<=t if t>0 else v>=-t
save('teams',['ekip','kayıt',unit],[(l,i+1,n) for l,r in zip(labels,x) for i,n in enumerate(r)])
method='Ekip ortalaması · hedef kontrolü'
note=f'Her ekip için 40 gözlem. Hedef {"≤" if t>0 else "≥"} {abs(t)} {unit}. Hedefi karşılayan ekip sayısı {sum(ok)}/5. Ortalamalar bireysel değerlendirme için kullanılamaz.'
flow=['Kayıt','Ekip','Ortalama','Hedef']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
