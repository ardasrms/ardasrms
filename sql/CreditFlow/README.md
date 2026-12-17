# CreditFlow — Kredi dosyalarında belge kontrolü

Hangi belge en çok başvuruyu bekletiyor?

Her ürünün zorunlu belgelerini başvurularla eşleştirdim. Yenilenen belgelerde yalnızca son sürümü saydım.

En çok eksik kalan belge için başvuru sırasında yükleme kontrolü ekleyip tamamlanma oranını izleyin.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_creditflow`. Özet için `SELECT * FROM afs_creditflow.report;`, ayrıntı için `SELECT * FROM afs_creditflow.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from detail)=5400) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
