# Otel rezervasyon mimarisi · sentetik konsept
brand= 'RoomStack'
seed= 155
c= ['Müsaitlik ara', 'Odayı tut', 'Konaklama aç', 'Envanter', 'Rezervasyon', 'Resepsiyon']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
labels=c[3:];v=[len(labels)-j for j in range(len(labels))];unit='süreç'
save('mapping',['iş','uygulama','teknoloji','etkilenen'],zip(c,labels,['Web','API','DB'],v))
method='İş / Uygulama / Teknoloji'
note='Her uygulama bir adımı destekler. Kesinti halinde o adım ve sonraki adımlar durur. Etki sayısı bağımlılık zincirinden gelir. Önbellek ve yedeklilik varsayılmadı.'
flow=c[:3]

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
