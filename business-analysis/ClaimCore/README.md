# ClaimCore — Hasar dosyası yönetimi

Sigorta · Portfolyo için kurgusal vaka

## Problem

Aynı hasara ait fotoğraflar farklı kanallardan geldiğinde iki dosya açılabiliyor.

## Önerilen çözüm

Poliçe, olay tarihi ve hasar türü birlikte kontrol edilir. Olası eşleşmeyi hasar uzmanı değerlendirir.

## Rol

Hasar uzmanı

## Mevcut durum

Fotoğrafları dosya numarasına göre elle eşleştirir.

## Hedef akış

İhbarı al → Benzer kayıtları tara → Uzman kararını kaydet

## İş kuralı

Benzerlik tek başına birleştirme gerekçesi olamaz.

## Test senaryosu

Aynı poliçe ve tarihte iki farklı olay bildirilmiş

## Kabul ölçütü

Uzman ayrı olay seçtiğinde iki kayıt korunur ve gerekçe saklanır.

## Kullanıcı ihtiyacı

Benzer ihbarları yan yana görmek ve ilişkiyi gerekçemle kaydetmek istiyorum.

## Başarı göstergesi

Doğrulanan mükerrer dosya / açılan dosya

## Kapsam dışı

Tazminat hesabı ve ödeme

## Açık soru

İki ayrı olayı ayıran en güvenilir kanıt hangisi?
