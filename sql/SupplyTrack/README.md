# SupplyTrack — Stok açığı ve satın alma planı

Önümüzdeki yedi gün için kaç adet ürün sipariş edilmeli?

Her ürünün son 14 günlük satış ortalamasını yedi güne yansıttım. Güvenlik stoğunu ekleyip eldeki ve yedi gün içinde gelecek miktarı düştüm.

Açığı en yüksek grupta tedarik süresini doğrulayın. Talep tahmini son iki haftanın devam edeceğini varsayıyor.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_supplytrack`. Özet için `SELECT * FROM afs_supplytrack.report;`, ayrıntı için `SELECT * FROM afs_supplytrack.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from detail)=300 and (select min(need) from detail)>=0) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
