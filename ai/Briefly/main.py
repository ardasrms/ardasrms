# Toplantı notlarından eylem çıkarımı · sentetik konsept
brand= 'Briefly'
seed= 105
c= ['Karar:onaylandı seçildi kararlaştırıldı kesinleşti', 'Görev:hazırla gönder incele planla', 'Risk:engel gecikme bağımlılık belirsizlik']
import numpy as np, csv,json
from pathlib import Path
rng=np.random.default_rng(seed)
def save(name,header,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
labels=list('ABCDE')
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
labels=[s.split(':')[0] for s in c];words=[s.split(':')[1].split() for s in c]
train=[];test=[]
for j,w in enumerate(words):
 for i in range(80):
  a,b=rng.choice(w,2,replace=False);noise=rng.choice(words[(j+1)%len(c)])
  (train if i<60 else test).append((a+' '+(b if i<60 or rng.random()>.4 else noise),labels[j]))
save('train',['mesaj','sınıf'],train)
model=make_pipeline(TfidfVectorizer(),MultinomialNB()).fit(*zip(*train))
x,y=zip(*test);p=model.predict(x)
save('test',['mesaj','sınıf','tahmin'],zip(x,y,p))
v=[100*np.mean(p[np.array(y)==l]==l) for l in labels];unit='%'
method='TF-IDF + Multinomial NB'
note=f'Sınıf başına 60 eğitim ve 20 test mesajı. Yakalama oranı = doğru tanınan / ilgili sınıftaki mesajlar. Genel doğruluk %{100*np.mean(p==y):.1f}. Ortak sözcük havuzu sonucu iyimser kılabilir.'
flow=['Metin','TF-IDF','Bayes','Sınıf']

assert len(labels)==len(v) and np.isfinite(v).all()
result=dict(labels=labels,values=[round(float(t),3) for t in v],unit=unit,method=method,note=note,flow=flow,starts=globals().get('starts',[]))
Path('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(brand,result['values'])
