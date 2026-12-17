# PriceStudy — Konut fiyat endeksi

Konsept / sentetik veri. Problem — konut fiyat endeksi.

DecisionTreeRegressor

Girdiler 0–100 endeksli. İlk 600 kayıt eğitim, kalan 200 kayıt beş eşit test dilimi. Ortalama mutlak hata 13.71 MAE. Hedef sentetik bağıntıdan üretildi. Gerçek doğrulama gerekir.

Hata payını bölge bazında tekrar değerlendir.

Bu dizinde python main.py çalıştırın. c parametreleri — alan;oda sayısı;bina yaşı;TreeR. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
