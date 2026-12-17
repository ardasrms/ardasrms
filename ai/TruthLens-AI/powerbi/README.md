# Power BI
Veritabanı ilk çalıştırmada oluşturulur. Aynı veritabanında database/view.sql dosyasını bir kez çalıştır. PostgreSQL bağlayıcısından analysis_fact, feedback ve reports tablolarını içeri al. Power Query içinde body ve url alanlarını kaldırmadan önce URL'den yalnızca alan adını ayır. created sütununun ilk 10 karakterini gün türüne dönüştür. Takvim = CALENDARAUTO() ekle. Takvim[Date] → analysis_fact[created], analysis_fact[id] → feedback[analysis_id] ve reports[analysis_id] ilişkileri tek yönlü 1:N olsun. DAX dosyasındaki her satırı ayrı ölçü yap.
 
1. Özet sayfasında Analiz, Supheli, Oran ve OrtalamaRisk kartları kullan. Oran için yüzde biçimi seç.
2. Haber sayfasında Takvim ekseniyle Analiz ve kategori kırılımı göster.
3. Kaynak sayfasında alan adına göre hacim ve risk dağılımı göster. Metin girişini ayrı grupla.
4. Sözcükler için predictions.result JSON içindeki keywords ve flags listelerini ayrı sorgulara aç. Tahmin kimliğini koru ve analysis_history üzerinden bağla.
5. Model deneyleri için sonuç Excel'ini bağımsız içeri al. Dil filtresi ekle. Test makro F1 ve Brier değerini ayrı grafiklere koy.
6. Etkinlik sayfasında Aktif, Oy, NetOy, Rapor ve tarih filtresi kullan. Kişisel veriyi paylaşmadan önce kullanıcı kapsamı için rol güvenliğini ayrıca tanımla.
