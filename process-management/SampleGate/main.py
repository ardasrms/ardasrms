# Numune kalite kontrolü · sentetik konsept
brand= 'SampleGate'
seed= 196
c= ['Numune al', 'Ölçüm yap', 'Partiyi kabul et', 'Yeniden örnekle']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
labels=['%5','%10','%15','%20','%25'];a,b=rng.integers(5,30,2)
x=a+b*(rng.geometric(1-np.arange(1,6)[:,None]*.05,(5,500))-1)
save('times',['iade oranı','dakika'],[(l,n) for l,r in zip(labels,x) for n in r])
v=x.mean(1);unit='dk';method='İade döngüsü · BPMN'
note=f'İlk geçiş {a} dk, her tekrar {b} dk. İade olasılığı başına 500 işlem. Ortalama süre farkı {v[-1]-v[0]:.2f} dk. Kuyruk beklemesi dahil edilmedi.'
flow=c
nodes=['startEvent','task','task','exclusiveGateway','task','task','endEvent']
edges=[(0,1),(1,2),(2,3),(3,4),(4,6),(3,5),(5,2)]
Path('process.bpmn').write_text('<definitions xmlns="http://www.omg.org/spec/BPMN/20100524/MODEL" targetNamespace="urn:afs"><process id="'+brand+'">'+''.join(f'<{n} id="n{i}" name="{l}"/>' for i,(n,l) in enumerate(zip(nodes,['Başla',c[0],c[1],'Uygun mu?',c[2],c[3],'Bitir'])))+''.join(f'<sequenceFlow id="f{i}" sourceRef="n{a}" targetRef="n{b}" name="{ {3:"Evet",5:"Hayır"}.get(i,"") }"/>' for i,(a,b) in enumerate(edges))+'</process></definitions>')

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
