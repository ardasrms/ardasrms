# StockShift — Depo taşıma planı

Konsept / sentetik veri. Problem — taşınma sırasında stok kaybı.

Kritik yol · Gantt

2 ve 3 paralel, 4 ikisini bekler. Kritik yol 1 → 3 → 4 → 5. En erken bitiş 18. gün. Paralel kolların süre farkı 1 gün. Kaynak kısıtı yok varsayıldı.

Farklı çıkan raflarda ikinci sayım yap.

Bu dizinde python main.py çalıştırın. c parametreleri — Sayım;Raf kodlama;Nakliye;Mutabakat;Sevk açılışı. seed rastgelelik tohumudur. CSV ve results.json yeniden yazılır. SVG sabit bir örnek çıktıdır.

![Akış](flow.svg)
