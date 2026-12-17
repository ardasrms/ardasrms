# HealthQueue — Randevu bekleme listesi

Sağlık · Portfolyo için kurgusal vaka

## Problem

İptal edilen randevu için aynı anda birden fazla kişiye söz verilebiliyor.

## Önerilen çözüm

Boş zaman dilimi sıradaki uygun kişiye süreli olarak teklif edilir. Süre dolunca teklif bir sonraki kişiye geçer.

## Rol

Randevu koordinatörü

## Mevcut durum

Bekleme listesindeki kişileri sırayla arar.

## Hedef akış

Boşluğu bul → Süreli teklif gönder → Kabulü doğrula

## İş kuralı

Süresi dolmuş teklif ile randevu oluşturma.

## Test senaryosu

İlk teklif sona ermiş ve ikinci kişiye teklif gönderilmiş

## Kabul ölçütü

İlk bağlantı geçersiz görünür. İkinci kişi kabul ederse tek randevu oluşur.

## Kullanıcı ihtiyacı

Aktif teklifin bitiş saatini görmek istiyorum.

## Başarı göstergesi

Listeden doldurulan boşluk / listeye sunulan boşluk

## Kapsam dışı

Tıbbi önceliklendirme ve tanı

## Açık soru

Teklif süresi randevu saatine göre değişmeli mi?
