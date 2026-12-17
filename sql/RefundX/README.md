# RefundX — Kısmi iadeler ve müşteri segmentasyonu

İadeler düşüldüğünde hangi müşteriler en değerli grupta kalıyor?

1 Aralık itibarıyla net tutarı pozitif siparişlerden gün, sıklık ve harcama puanlarını hesapladım. Eşit değerlere aynı yüzdelik puanı verdim.

En üst grupta sadakat teklifini küçük bir kontrol grubuyla karşılaştırın. Ek sorguda iade sonrası ürün çiftlerini inceleyin.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_refundx`. Özet için `SELECT * FROM afs_refundx.report;`, ayrıntı için `SELECT * FROM afs_refundx.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select sum(m) from detail)=(select sum(net) from retained)) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
