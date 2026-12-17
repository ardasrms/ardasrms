# Yerel API
127.0.0.1:8000/docs üzerinden POST /register isteğine {"email":"trial@example.org","password":"local-demo-846"} gönder. POST /login aynı biçimi kullanır. Dönen token değerini Authorize alanına yapıştır. HTTP için Authorization başlığında Bearer kullan. POST /analyze gövdesi {"text":"Earth orbits the Sun","lang":"en","mode":"title"} olabilir. Dönen id sayısını aşağıdaki isteklerde 1 yerine kullan.

|İşlem|Örnek gövde|Dönüş biçimi|
|---|---|---|
|POST /predict|{"text":"Bugün hava açık"}|Analiz nesnesi|
|POST /analyze-url|{"url":"https://science.nasa.gov/earth/facts/"}|Analiz veya 422|
|POST /batch-predict|[{"text":"Earth orbits the Sun"}]|Analiz listesi|
|POST /feedback|{"id":1,"rating":1}|true|
|POST /favorite|{"id":1}|Yeni boolean değer|
|POST /chat|{"id":1,"question":"Kaynak?","lang":"tr"}|answer alanı|
|GET /history, /chats, /models|Yok|Liste|
|GET /statistics, /admin, /health|Yok|JSON nesnesi|
|GET /report/1|Yok|application/pdf|

401 geçersiz oturum, 403 yetki, 404 sahiplik veya eksik kayıt, 409 yinelenen e-posta, 422 geçersiz girdi, 429 hız sınırı, 503 model yok. Tam sözleşme openapi.json ve ölçülmüş örnek example.json dosyalarında.
