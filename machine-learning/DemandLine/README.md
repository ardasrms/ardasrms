# DemandLine — Günlük talep tahmini

Konsept / sentetik veri. Problem — stok ihtiyacı.

Ridge

Girdiler 0–100 endeksli. İlk 600 kayıt eğitim, kalan 200 kayıt beş eşit test dilimi. Ortalama mutlak hata 10.94 MAE. Hedef sentetik bağıntıdan üretildi. Gerçek doğrulama gerekir.

Siparişten önce tahmini güvenlik stoğuyla karşılaştır.

Bu dizinde python main.py çalıştırın. c parametreleri — ziyaret;kampanya saati;fiyat;Ridge. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
