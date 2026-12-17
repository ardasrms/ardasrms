# StoreWave — Mağaza açılış koordinasyonu

Konsept / sentetik veri. Problem — açılıştan önce tamamlanmayan hazırlıklar.

Kritik yol · Gantt

2 ve 3 paralel, 4 ikisini bekler. Kritik yol 1 → 2 → 4 → 5. En erken bitiş 34. gün. Paralel kolların süre farkı 4 gün. Kaynak kısıtı yok varsayıldı.

Eksik ürün listesini açılış kararına ekle.

Bu dizinde python main.py çalıştırın. c parametreleri — Yer teslimi;Mağaza kurulumu;Ürün temini;Kontrol turu;Açılış. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
