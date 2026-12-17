const AI46=(()=>{
const bytes=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0))
async function inflate(s){return new Response(new Blob([bytes(s)]).stream().pipeThrough(new DecompressionStream('gzip'))).text()}
let pdfLib,weights
async function reader(){
 if(!pdfLib)pdfLib=(async()=>{
 const make=async data=>URL.createObjectURL(new Blob([await inflate(data)],{type:'text/javascript'}))
 const mod=await import(await make(window.assets.reader))
 mod.GlobalWorkerOptions.workerSrc=await make(window.assets.worker)
 return mod
 })()
 return pdfLib
}
const fold=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i')
const tokens=s=>(fold(s).match(/[\p{L}\d]+/gu)||[]).filter(x=>x.length>1&&!['ile','bir','bu','ne','nedir','icin','mi','nasil','hangi','the','and','what','how','is','does','in','to','ist','wie','die','der','das','und','was','can','ich','biraz'].includes(x))
function rank(query,docs){
 const q=[...new Set(tokens(query))].slice(0,30)
 const all=docs.map(d=>new Set(tokens(d)))
 const scores=all.map(()=>0)
 for(const word of q){
 const sim=all.map(set=>set.has(word)?1:word.length>=4&&[...set].some(a=>a.length>=4&&(a.startsWith(word)||word.startsWith(a)))?.65:0)
 const idf=Math.log(1+(1+docs.length)/(1+sim.filter(Boolean).length))
 sim.forEach((x,i)=>scores[i]+=x*idf)
 }
 return scores.map((v,i)=>[i,v]).filter(a=>a[1]>0).sort((a,b)=>b[1]-a[1])
}
function init(root,type,t){
 const get=s=>root.querySelector(s),text=(el,s)=>el.textContent=s
 root.className='ai46'
 const kb=[
 ['Merhaba, selam, hello, hi, hallo',t('Merhaba! Portfolyo, staj ve projeler hakkında soru sorabilirsin.','Hello! Ask me about projects, internships or skills.','Hallo! Frag mich nach Projekten oder Praktika.')],
 ['Arda kim about who profil mezun eğitim university education okul OSTİM YBS Studium Abschluss',t('Arda Furkan Sararmış, OSTİM Teknik Üniversitesi Yönetim Bilişim Sistemleri mezunu. İş analizi ve proje yönetimine odaklanıyor.','Arda Furkan Sararmış studied Management Information Systems at OSTİM Technical University and focuses on business analysis and project management.','Arda Furkan Sararmış hat Wirtschaftsinformatik an der OSTİM Teknik Üniversitesi studiert. Sein Schwerpunkt liegt auf Geschäftsanalyse und Projektmanagement.')],
 ['VakıfBank staj deneyim banka iş analizi kariyer internship experience bank Praktikum Jira',t('VakıfBank stajında akıllı cüzdan için gereksinimleri belgeledi, Figma ekranlarını tasarladı ve ekibi Jira üzerinden koordine etti.','At VakıfBank he documented requirements, designed mobile wallet screens in Figma and coordinated the team in Jira.','Bei VakıfBank dokumentierte er Anforderungen, entwarf mobile Ansichten in Figma und koordinierte das Team mit Jira.')],
 ['SQL sorgu veri database PostgreSQL queries Datenbank',t('SQL bölümünde 10 PostgreSQL çalışması var. CreditFlow, başvurularda hangi belgelerin eksik olduğunu sorguluyor.','The SQL collection has ten PostgreSQL cases. CreditFlow identifies missing application documents.','Die SQL-Sammlung enthält zehn PostgreSQL-Fälle. CreditFlow ermittelt fehlende Unterlagen.')],
 ['power bi powerbi dashboard rapor iş zekası analytics',t('Power BI bölümünde satış, müşteri kaybı ve tedarik zinciri dahil 10 örnek pano var.','Ten Power BI dashboards cover sales, retention, supply chains and more.','Zehn Power-BI-Berichte behandeln Vertrieb, Kundenbindung und Lieferketten.')],
 ['Python otomasyon tahmin automation prediction',t('Python bölümünde haftalık rapor otomasyonu, müşteri kaybı tahmini ve süreç analizi dahil 10 çalışma var.','Ten Python cases include weekly reporting, churn prediction and process analysis.','Zehn Python-Projekte zeigen Wochenberichte, Abwanderungsprognosen und Prozessanalysen.')],
 ['SmartWallet mezuniyet bitirme cüzdan wallet graduation Abschlussprojekt',t('SmartWallet AI, işlemleri kurallara göre sınıflandıran bir mobil cüzdan. Mezuniyet Projesi bölümünde 65 sayfalık raporu bulabilirsin.','SmartWallet AI classifies transactions using rules. The graduation project includes a 65-page report.','SmartWallet AI kategorisiert Transaktionen anhand von Regeln. Der Abschlussbericht umfasst 65 Seiten.')],
 ['Figma arayüz tasarım UI UX design ekran screens',t('UI / UX bölümündeki yedi projede toplam 339 ekran var. Proje ayrıntısındaki PDF ile akışın tamamını inceleyebilirsin.','The seven UI/UX projects include 339 screens. Each project links to a PDF walkthrough.','Sieben UI/UX-Projekte umfassen 339 Ansichten. Zu jedem Projekt gibt es eine PDF.')],
 ['iletişim mail contact email LinkedIn kontakt ulaş',t('Üst menüdeki İletişim düğmesinden Arda’ya mesaj yazabilir veya LinkedIn profilini açabilirsin.','Use Contact or LinkedIn in the top navigation.','Nutze Kontakt oder LinkedIn im Hauptmenü.')],
 ['yapay zeka AI chatbot PDF TruthLens model',t('TruthLens haber dilini inceler, PDF Okuyucu belgede ilgili sayfaları bulur. Bu sohbet botu da yerel bilgi tabanındaki yanıtları eşleştirir.','TruthLens analyzes headlines, the reader searches PDF pages, and this chatbot retrieves local answers.','TruthLens analysiert Schlagzeilen, der PDF-Leser findet Seiten und der Chatbot durchsucht lokale Antworten.')],
 ['araştırma research yayın makale Forschung',t('Araştırmalarım bölümünde 30 çalışma var. Tarih sırasını sağ üstteki menüden değiştirebilirsin.','Browse 30 studies in Research and change the order using the date menu.','Die Forschungssammlung enthält 30 Beiträge mit Datumssortierung.')],
 ['CV özgeçmiş resume Lebenslauf',t('Üst menüde CV’yi seç. Sayfanın sonundaki düğme seçili dilde bir PDF indirir.','Open CV in the header and download the PDF in the selected language.','Öffne den Lebenslauf im Menü und lade die PDF in der gewählten Sprache herunter.')]
 ]
 if(type==='chat'){
 root.innerHTML='<h3>ArdaBot</h3><p>'+t('Yanıtları bu portfolyodaki bilgilerle sınırlıdır. Mesajlar sunucuya gönderilmez.','Answers are limited to this portfolio. Messages stay in this browser.','Antworten basieren auf dem Portfolio. Nachrichten bleiben lokal.')+'</p><div class="transcript" role="log"></div><div class="prompts"></div><form class="control"><input maxlength="320" required><button>'+t('Gönder','Send','Senden')+'</button></form><button class="quiet reset">'+t('Sohbeti temizle','Clear chat','Leeren')+'</button>'
 const input=get('input'),log=get('.transcript')
 input.placeholder=t('Bir soru yaz…','Ask a question…','Frage stellen…');input.ariaLabel=input.placeholder
 const say=(v,me=false)=>{const item=document.createElement('div');item.className='turn'+(me?' mine':'');item.textContent=v;log.append(item);log.scrollTop=log.scrollHeight}
 const ask=q=>{if(!q.trim())return;say(q,true);let best=rank(q,kb.map(r=>r[0]))[0];say(best?kb[best[0]][1]:t('Bu konuda bilgim yok. SQL, eğitim veya tasarımları sorabilirsin.','I do not have that information. Try SQL, education or design.','Dazu habe ich keine Informationen. Frag nach SQL, Ausbildung oder Design.'));input.value=''}
 get('form').onsubmit=e=>{e.preventDefault();ask(input.value)}
 for(const q of [t('VakıfBank stajı','VakıfBank internship','VakıfBank Praktikum'),'SmartWallet AI','SQL',t('İletişim','Contact','Kontakt')]){
 let b=document.createElement('button');b.className='quiet';b.textContent=q;b.onclick=()=>ask(q);get('.prompts').append(b)}
 get('.reset').onclick=()=>{log.replaceChildren();input.value='';say(kb[0][1])};get('.reset').click()
 }
 if(type==='pdf'){
 root.innerHTML='<h3>'+t('PDF Okuyucu','PDF Reader','PDF-Leser')+'</h3><p>'+t('Metin içeren PDF seç. Dosya cihazında işlenir. Taranmış görüntüler için OCR desteği yok.','Select a text PDF. Processing is local. Scanned images require OCR and are not supported.','Text-PDF auswählen. Die Verarbeitung erfolgt lokal, ohne OCR für Scans.')+' · 20 MB · 150 '+t('sayfa','pages','Seiten')+'</p><input type=file accept="application/pdf,.pdf" aria-label="PDF"><button class="sample quiet">'+t('Örnek PDF ile dene','Try sample PDF','Beispiel öffnen')+'</button><output aria-live="polite"></output><div class="loaded" hidden><form class=control><input type=search maxlength=160 required><button>'+t('Bul','Find','Suchen')+'</button></form><div class="hits"></div><label>'+t('Sayfa','Page','Seite')+'<select></select></label><div class=reading></div><button class=export>TXT ↓</button><button class="quiet clear">'+t('Kaldır','Remove','Entfernen')+'</button></div>'
 let pages=[],serial=0
 const file=get('input'),box=get('output'),list=get('select'),query=get('[type=search]'),body=get('.reading'),loaded=get('.loaded')
 query.placeholder=t('Soru veya anahtar kelime','Question or keyword','Frage oder Suchbegriff');query.ariaLabel=query.placeholder
 list.onchange=()=>{body.textContent=pages[list.value]||t('Bu sayfada metin yok.','No text on this page.','Kein Text auf dieser Seite.');body.scrollTop=0}
 const clear=()=>{serial++;pages=[];loaded.hidden=true;list.replaceChildren();get('.hits').replaceChildren();body.textContent=box.textContent=query.value=''}
 async function read(data){
  clear();const id=serial;let task
  try{
   if(data.byteLength>20e6)throw Error('size')
   box.textContent=t('Okunuyor…','Reading…','Lese…')
   const lib=await reader();task=lib.getDocument({data,isEvalSupported:false,disableFontFace:true,useSystemFonts:false})
   const doc=await task.promise
   if(doc.numPages>150)throw Error('size')
   let results=[],count=0
   for(let j=1;j<=doc.numPages;j++){
    if(id!==serial||!root.isConnected)return
    const page=await doc.getPage(j),txt=(await page.getTextContent()).items.map(x=>x.str+(x.hasEOL?'\n':' ')).join('').trim()
    results.push(txt);count+=txt.length;if(count>3000000)throw Error('size');page.cleanup()
   }
   if(id!==serial)return
   if(!count){box.textContent=t('Metin bulunamadı. Metin katmanlı bir PDF seç.','No text found. Choose a text PDF.','Kein Text gefunden.');return}
   pages=results;pages.forEach((s,i)=>list.add(new Option(String(i+1),i)));list.onchange();loaded.hidden=false
   box.textContent=pages.length+t(' sayfa · ',' pages · ',' Seiten · ')+count+t(' karakter',' characters',' Zeichen')
  }catch(e){if(id===serial)box.textContent=e.message==='size'?t('Dosya sınırı aşıldı.','File limit exceeded.','Dateilimit überschritten.'):t('PDF okunamadı. Şifresiz ve geçerli bir belge seç.','Cannot read PDF. Choose a valid unencrypted file.','Bitte eine gültige unverschlüsselte PDF wählen.')}
  finally{if(task)await task.destroy().catch(()=>{})}
 }
 file.onchange=async()=>{const f=file.files[0];if(f)await read(f.size>20e6?{byteLength:f.size}:new Uint8Array(await f.arrayBuffer()))}
 get('.sample').onclick=()=>{file.value='';read(bytes(window.assets.sample))}
 get('.clear').onclick=()=>{clear();file.value=''}
 get('form').onsubmit=e=>{e.preventDefault();const hits=get('.hits');hits.replaceChildren();const found=rank(query.value,pages).slice(0,5)
 if(!found.length)hits.textContent=t('Eşleşme bulunamadı.','No match.','Kein Treffer.')
 for(let [i] of found){let b=document.createElement('button');b.className='quiet';b.textContent=t('Sayfa ','Page ','Seite ')+(i+1);b.onclick=()=>{list.value=i;list.onchange();let a=rank(query.value,pages[i].split('\n'))[0];if(a){const lines=pages[i].split('\n');body.replaceChildren(document.createTextNode(lines.slice(0,a[0]).join('\n')+'\n'));let mark=document.createElement('mark');mark.textContent=lines[a[0]];body.append(mark,document.createTextNode('\n'+lines.slice(a[0]+1).join('\n')));body.scrollTop=mark.getBoundingClientRect().top-body.getBoundingClientRect().top-30}};hits.append(b)}
 hits.firstElementChild?.click()}
 get('.export').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([pages.join('\n\n')],{type:'text/plain;charset=utf-8'}));a.download='metin.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}
 }
 if(type==='risk'){
 const model={
  "intercept": -4.3531550458245665,
  "weights": [
    3.003701949273009,
    2.475950980807931,
    1.8323036920704001
  ],
  "synthetic_test_auc": 0.7951085714285714
}
 root.innerHTML='<h3>'+t('Kredi riski simülasyonu','Credit risk simulation','Kreditrisiko-Simulation')+'</h3><p>'+t('Sentetik verilerle eğitilmiş lojistik regresyon. Eğitim amaçlıdır. Gerçek kredi kararlarında kullanılamaz.','Logistic regression on synthetic data. For education only. Never use for credit decisions.','Logistische Regression mit synthetischen Daten. Nur zur Veranschaulichung, nicht für Kreditentscheidungen.')+'</p>'
 const fields=[t('Borç ödemesi / gelir','Debt service / income','Schuldendienst / Einkommen'),t('Gecikme sayısı','Late payments','Zahlungsverzug'),t('Limit kullanımı','Credit utilization','Kreditauslastung')]
 fields.forEach((f,i)=>{root.innerHTML+='<label>'+f+' · <b></b><input type=range min=0 max='+(i===1?6:100)+' value='+[25,1,40][i]+'></label>'})
 root.innerHTML+='<div class="score" aria-live="polite"></div><p>'+t('Model çıktısı · 2.400 eğitim ve 600 test örneği','Model output · 2,400 training and 600 test cases','Modellwert · 2.400 Trainings- und 600 Testfälle')+' · ROC AUC '+model.synthetic_test_auc.toFixed(3)+'</p>'
 const update=()=>{let z=model.intercept;root.querySelectorAll('input').forEach((a,i)=>{a.previousElementSibling.textContent=a.value+(i===1?'':'%');z+=model.weights[i]*a.value/a.max});get('.score').textContent=(100/(1+Math.exp(-z))).toFixed(1)+'%'}
 root.oninput=update;update()
 }
 if(type==='lens'){
 root.innerHTML='<h3>TruthLens AI</h3><p>'+t('Başlık dilini değerlendirir. Skor, haberin yanlış olma olasılığı değildir. Kaynağı ve bağımsız kanıtları ayrıca kontrol et.','A language-pattern score, not a probability of falsehood. Check sources and independent evidence.','Sprachmusterwert, keine Wahrheitsprüfung. Quellen und Belege separat prüfen.')+'</p><select aria-label="Language"><option value=tr>Türkçe</option><option value=en>English</option></select><textarea rows=3 maxlength=1800 aria-label="Headline"></textarea><button>'+t('Analiz et','Analyze','Analysieren')+'</button><output aria-live=polite></output>'
 const lang=get('select'),field=get('textarea'),result=get('output')
 lang.onchange=()=>{result.textContent='';field.value=lang.value==='tr'?'Son dakika: Türkiye için yeni karar açıklandı':'Breaking news: new report released today'}
 lang.value=t('tr','en','en');lang.onchange()
 get('button').onclick=async()=>{
 weights??=JSON.parse(await inflate(window.assets.lens))
 const m=weights[lang.value],terms=field.value.toLowerCase().match(/[\p{L}\p{N}_]{2,}/gu)||[],v=new Map()
 for(const w of terms.concat(terms.slice(1).map((w,i)=>terms[i]+' '+w)))if(Object.hasOwn(m.v,w))v.set(w,(v.get(w)||0)+1)
 if(!v.size){result.textContent=t('Modelde eşleşen ifade yok.','No matching model terms.','Keine passenden Begriffe.');return}
 const a=[...v].map(([w,n])=>[w,(1+Math.log(n))*m.v[w][0],m.v[w][1]]),norm=Math.sqrt(a.reduce((s,x)=>s+x[1]**2,0))||1,imp=a.map(([w,n,c])=>[w,n*c/norm]).sort((a,b)=>Math.abs(b[1])-Math.abs(a[1])),score=1/(1+Math.exp(-m.b-imp.reduce((s,x)=>s+x[1],0)))
 result.textContent=t('Dil kalıbı skoru','Language pattern score','Sprachmusterwert')+' · '+(100*score).toFixed(1)+'/100\n'+t('En etkili ifadeler','Top contributions','Stärkste Beiträge')+' · '+imp.slice(0,4).map(([w,n])=>w+' ('+(n>=0?'+':'')+n.toFixed(2)+')').join(', ')
 }
 }
}
return {init,reader}
})()
