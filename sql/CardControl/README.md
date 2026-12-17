# CardControl — Kart tercihleri ve sorgu performansı

Bir kartın son 20 değişikliği nasıl hızlı getirilebilir?

İki milyon olayda aynı sorguyu bileşik indeks öncesinde ve sonrasında ölçtüm. Grafik, kanal başına kapatma sayısını gösteriyor.

Okuma kazancını indeksin yazma maliyetiyle birlikte değerlendirin. Planlar sekmesinde tek koşunun ölçümleri yer alıyor.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_cardcontrol`. Özet için `SELECT * FROM afs_cardcontrol.report;`, ayrıntı için `SELECT * FROM afs_cardcontrol.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select sum(n) from detail)=2000000) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
