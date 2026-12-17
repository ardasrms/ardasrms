# Veri kartları • 15 Aralık 2026

## TR-FakeNews
https://huggingface.co/datasets/isakulaksiz/turkish-fake-news-detection
Kart lisansı MIT. Kulaksız ve Coşkunçay, 2015–2023 TRT gündem ve Teyit.org içerikleri. Kartta 5.325 yazarken indirilen CSV'de 5.326 satır sayıldı. title, description, status (0 sahte, 1 gerçek), update_log ve Resource. Yalnız başlık kullanıldı, hedef ters çevrildi. TRT 2.270 olumlu, Teyit 211 olumlu ve 2.845 olumsuz. Yayın ve etiket bağımlılığı ciddi bir kısayol oluşturuyor. 35 yinelenen anahtar elendi.

## WELFake
https://zenodo.org/records/4561253
Verma, Agrawal ve Prodan (2021). Zenodo API lisans kaydı CC BY 4.0. Kaggle, McIntire, Reuters ve BuzzFeed Political birleştirilmiş. İngilizce CSV sıra, title, text ve label içerir. 72.134 satır, 558 boş başlık. Ham dosya MD5 73c9675a4b3d09f86a6933d0b8d7d908.
**Etiket uyuşmazlığı**. Sayfa 0 sahte ve 1 gerçek yazıyor. Aynı açıklamada sahte sayısı 37.106, gerçek sayısı 35.028. Dosyada 1 tam 37.106, 0 tam 35.028 kez var. Reuters geçen metinlerin 21.637'si 0 ve 597'si 1. Bu sürümde dosyadaki 1 sınıfını risk kabul ettik. Bu yorum yazar onayı almadı. Ters yorum puanın anlamını değiştirir. Tür ve kaynak kısayolları olasıdır. Başlıkları temizledik, ikili skorları ve türetilmiş modelleri ürettik. https://creativecommons.org/licenses/by/4.0/

## LIAR
https://aclanthology.org/P17-2067/ • https://www.cs.ucsb.edu/~william/data/liar_dataset.zip
Wang (2017). İngilizce PolitiFact kısa siyasi beyanları. 12.836 satır. Açık yeniden dağıtım izni tespit edilmedi. Araştırma için kullanıldı. id, label, statement, subject, speaker, job, state, party, beş geçmiş sayacı ve context. Sayaçlar mevcut etiketi içerdiği için dışarıda bırakıldı. false ve pants-fire risk, true ve mostly-true diğer sınıf. barely-true ve half-true dışarıda. 4.746 eksik y bu dönüşümden kaynaklanır. Özgün bölümler birleştirilip yeniden ayrıldı. Sonuçlar özgün altı sınıflı ölçütle kıyaslanamaz.

## Alternatifler • eğitime dahil edilmedi
- ISOT, https://onlineacademiccommunity.uvic.ca/isot/wp-content/uploads/sites/7295/2023/02/ISOT_Fake_News_Dataset_ReadMe.pdf . İngilizce 21.417 gerçek ve 23.481 sahte. True ve Fake CSV dosyalarında title, text, subject ve date. Reuters ile işaretlenmiş sitelerin üslup farkı ve WELFake ile örtüşme riski. Yeniden dağıtım koşulları doğrulanmadı.
- FakeNewsNet, https://github.com/KaiDMML/FakeNewsNet . PolitiFact ve GossipCop tabanlı İngilizce haber ve sosyal etkileşim verisi. Özgün yayın istatistiği 23.196 haber (1.056 ve 22.140), canlı erişilebilir sayı ölçülmedi. id, news_url, title, tweet_ids ve dosya bazlı fake/real. Bağlantı kaybı ve platform örneklemi yanlılığı var. Tam içeriğin dağıtımı sağlayıcı koşullarına bağlı.
- Hugging Face https://huggingface.co/datasets/davanstrien/WELFake aynı veri ailesi olarak değerlendirildi. Boyut ve şema için yukarıdaki birincil sürüm esas alındı. Ayrı veri olarak toplanmadı.
- NASA Earth Facts ve Moon Facts bilgi sayfalarından elle özetlenmiş üç çift dilli iddia çifti data/external/evidence.json içinde. İlk iki alan desteklenen TR/EN, ardından iki karşıt önerme ve URL. Genel doğrulama kapsamı sağlamaz. Metin örnekleri eğitimden ayrıdır.

Ham veriler ve önceden eğitilmiş Transformer ağırlıkları arşiv dışında tutuldu. Kodu dağıtma izni haber metinleri, gömülü sözcükler veya üçüncü taraf model haklarını otomatik olarak kapsamaz. Özellikle LIAR türevlerini herkese açmadan önce izinleri kontrol edin.
