# TalentBridge — İşe alım sürecinde aşama süreleri

Adaylar hangi aşamada daha uzun bekliyor?

Bir sonraki aşamaya geçiş süresini saat cinsinden ölçtüm. Sonraki adımı olmayan kayıtlar medyana girmiyor. Geçiş oranının paydasında ise tüm girişler var.

En uzun medyan süreye sahip aşama için görüşme takvimini ve değerlendirici kapasitesini inceleyin.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_talentbridge`. Özet için `SELECT * FROM afs_talentbridge.report;`, ayrıntı için `SELECT * FROM afs_talentbridge.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from detail where hours is null)=1600) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
