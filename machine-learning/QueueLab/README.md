# QueueLab — Çağrı yoğunluğu tahmini

Konsept / sentetik veri. Problem — saatlik çağrı yükü.

Ridge

Girdiler 0–100 endeksli. İlk 600 kayıt eğitim, kalan 200 kayıt beş eşit test dilimi. Ortalama mutlak hata 10.25 MAE. Hedef sentetik bağıntıdan üretildi. Gerçek doğrulama gerekir.

Tahmini yükü vardiya kapasitesiyle karşılaştır.

Bu dizinde python main.py çalıştırın. c parametreleri — aktif müşteri;duyuru sayısı;çözüm oranı;Ridge. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
