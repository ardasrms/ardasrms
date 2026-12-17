# CargoRoute — Teslimat rotalarının karşılaştırılması

Hangi rotalarda planlanan süre daha sık aşılıyor?

Her gönderinin son rota atamasını aldım. Teslim süresini o rotanın hedefiyle karşılaştırıp gecikme oranına göre sıraladım.

En yüksek oranlı rotada yeniden atanan gönderileri ayrıca inceleyin. Son rota tüm gecikmeyi açıklamayabilir.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_cargoroute`. Özet için `SELECT * FROM afs_cargoroute.report;`, ayrıntı için `SELECT * FROM afs_cargoroute.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from detail where rev=2)=875) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
