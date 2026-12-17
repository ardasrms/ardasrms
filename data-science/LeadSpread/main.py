# Tedarik süresi oynaklığı · sentetik konsept
brand= 'LeadSpread'
seed= 192
c= ['teslim günü', 'sapma', '18']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
unit,m,t=c;t=float(t);x=rng.lognormal(np.log(t),.45,(5,100));y=x+rng.normal(0,t*.4,x.shape)
if m in ['eksik','oran']:x=(rng.random(x.shape)<t/100).astype(int)
save('observations',['grup','x','y'],[(l,a,b) for l,r,s in zip(labels,x,y) for a,b in zip(r,s)])
v=[{'oran':r.mean()*100,'eksik':r.mean()*100,'medyan':np.median(r),'aykırı':sum(r>np.percentile(r,75)+1.5*np.ptp(np.percentile(r,[25,75]))),'pay':100*r.sum()/x.sum(),'P95':np.percentile(r,95),'korelasyon':np.corrcoef(r,s)[0,1],'ortalama':r.mean(),'sapma':np.std(r,ddof=1)}[m] for r,s in zip(x,y)]
method=unit+' · '+m
unit={'oran':'%','eksik':'%','pay':'%','aykırı':'adet','korelasyon':'r'}.get(m,unit)
note='Beş grupta 100’er gözlem. '+dict(oran='1 aktif üyeyi gösterir.',eksik='1 eksik alanı gösterir.',medyan='Sıralı dizinin ortası raporlanır.',aykırı='Q3 + 1,5 × IQR üstündeki kayıtlar sayılır.',pay='Grup toplamı genel toplama bölünür.',P95='95. yüzdelik değer kullanılır.',korelasyon='x ile y arasında Pearson katsayısı hesaplanır.',ortalama='Toplam kayıt sayısına bölünür.',sapma='Örneklem standart sapması kullanılır.')[m]+' Grup farkları nedensellik göstermez.'
flow=['Örnek','Grupla',m,'Karşılaştır']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
