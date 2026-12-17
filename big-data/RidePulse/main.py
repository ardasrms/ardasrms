# İstasyon geçiş sayımı · sentetik konsept
brand= 'RidePulse'
seed= 210
c= ['istasyon', 'COUNT', 'geçiş']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
from pyspark.sql import SparkSession
spark=SparkSession.builder.master('local[2]').appName(brand).config('spark.ui.enabled','false').getOrCreate()
key,op,unit=c
query=f"""WITH events AS (SELECT id, pmod(id*id + id*{seed}+floor(id/31), 17)%5 AS bucket,
pmod(id*{seed}+floor(id/17), 997)+1+17*(pmod(id*id + id*{seed}+floor(id/31), 17)%5) AS value FROM range(1000000))
SELECT bucket, {op}(value) AS metric FROM events GROUP BY bucket ORDER BY bucket"""
Path('aggregate.sql').write_text(query)
rows=spark.sql(query).collect()
v=[x.metric for x in rows]
i=np.arange(1000000);b=(i*i+i*seed+i//31)%17%5;x=(i*seed+i//17)%997+1+17*b
assert np.allclose(v,[dict(COUNT=len,SUM=sum,MAX=max,MIN=min,AVG=np.mean)[op](x[b==j]) for j in range(5)])
save('sample',['id',key,unit],zip(i[:500],b,x))
labels=[key+' '+str(j) for j in range(5)]
method=f'Spark SQL · {op} / {key}'
note='1.000.000 olay beş gruba ayrıldı. Spark SQL çıktısı NumPy ile doğrulandı. CSV ilk 500 olayı içerir. Yerel test küme performansını göstermez.'
flow=['range(1M)',key,op,'NumPy']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
