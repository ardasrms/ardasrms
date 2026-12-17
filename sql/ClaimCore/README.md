# ClaimCore — Benzer hasar ihbarlarının tespiti

Aynı poliçede hangi ihbarlar ikinci kez incelenmeli?

Aynı ilçe ve poliçe için önceki ihbarı buldum. En fazla üç gün arayla gelen ve tutarı önceki kayda göre en çok %5 değişen çiftleri işaretledim.

İşaretleri manuel inceleme kuyruğuna aktarın. Benzerlik tek başına ret gerekçesi oluşturmaz.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_claimcore`. Özet için `SELECT * FROM afs_claimcore.report;`, ayrıntı için `SELECT * FROM afs_claimcore.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF (exists(select 1 from detail where flag) and not exists(select 1 from detail where flag and prev_id is null)) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
