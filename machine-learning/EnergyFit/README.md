# EnergyFit — Enerji tüketim tahmini

Konsept / sentetik veri. Problem — elektrik tüketimi.

RandomForestRegressor

Girdiler 0–100 endeksli. İlk 600 kayıt eğitim, kalan 200 kayıt beş eşit test dilimi. Ortalama mutlak hata 11.72 MAE. Hedef sentetik bağıntıdan üretildi. Gerçek doğrulama gerekir.

Tepe saatleri için tüketim planını incele.

Bu dizinde python main.py çalıştırın. c parametreleri — çalışma saati;üretim hacmi;yalıtım skoru;Forest. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
