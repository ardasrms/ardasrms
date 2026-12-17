# CampusFlow — Belge taleplerinde kohort analizi

İlk talebinden bir ay sonra tekrar belge isteyenlerin oranı nedir?

Ham dönem ve öğrenci alanlarını temizledim. Her öğrenciyi ilk geçerli talep ayına atadım. Aynı ay içindeki tekrarları tek saydım. Gözlem Kasım sonunda biter.

Düşük tekrar oranını doğrudan memnuniyetsizlik saymayın. Belge ihtiyacının akademik takvimle ilişkisini araştırın.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_campusflow`. Özet için `SELECT * FROM afs_campusflow.report;`, ayrıntı için `SELECT * FROM afs_campusflow.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from rejects)=2 and (select count(*) from detail)=1800) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
