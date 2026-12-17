# HealthQueue — Randevu bekleme listesi

Boşalan saatler için ilk teklif hangi sırayla gönderilmeli?

Her klinikte başvuru zamanına göre sıra oluşturdum. Aynı anda gelen başvurularda küçük kayıt numarası önce gelir. İlk beş kişi için teklif kaydı açtım.

Teklif yanıtlarını izleyip kapasiteyi sıradaki kişilere kademeli açın. Örnek yalnızca idari sıra yönetimini kapsıyor.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_healthqueue`. Özet için `SELECT * FROM afs_healthqueue.report;`, ayrıntı için `SELECT * FROM afs_healthqueue.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from offer)=25) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
