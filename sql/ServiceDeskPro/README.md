# ServiceDesk Pro — Destek taleplerinde SLA takibi

Hangi ekiplerde ilk yanıt hedefi daha sık aşılıyor?

İlk yanıtı her talep için ayrı buldum. Açık taleplerin süresini 1 Aralık 2026 saat 12.00 itibarıyla hesapladım. Süreler takvim dakikasıdır.

İhlal oranı yüksek ekiplerde vardiya kapasitesini P90 yanıt süresiyle birlikte inceleyin.

## Kullanım

Boş bir deneme veritabanında model.sql dosyasını çalıştırın. Şema adı `afs_servicedeskpro`. Özet için `SELECT * FROM afs_servicedeskpro.report;`, ayrıntı için `SELECT * FROM afs_servicedeskpro.detail LIMIT 100;` sorgusunu kullanın.

## Kontrol

PostgreSQL 16.2 üzerinde örnek veriyle geçti.

```sql
IF ((select count(*) from detail where pending)=108) IS NOT TRUE OR NOT EXISTS(SELECT FROM report) THEN
 RAISE EXCEPTION 'Kontrol başarısız'; END IF;
```
