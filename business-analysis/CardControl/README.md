# CardControl — Kart kullanım tercihleri

Bankacılık · Portfolyo için kurgusal vaka

## Problem

Kart sahibi internet alışverişini kapattığında değişikliğin hangi karta uygulandığını göremiyor.

## Önerilen çözüm

Kartın son dört hanesi ve işlem tercihi birlikte gösterilir. Yeni durum, kart servisinin yanıtıyla kesinleşir.

## Rol

Kart operasyon uzmanı

## Mevcut durum

Müşterinin talebini çağrı merkezi kaydından doğrular.

## Hedef akış

Kartı seç → Tercihi değiştir → Servis yanıtını göster

## İş kuralı

Yanıt gecikirse son doğrulanmış tercihi koru ve bekleyen talebi göster.

## Test senaryosu

İki karttan yalnızca 4821 için kapatma talebi var

## Kabul ölçütü

Onay geldiğinde 4821 kapalı görünür. İkinci kartın tercihi değişmez.

## Kullanıcı ihtiyacı

Seçtiğim kartın internet alışverişi durumunu doğrulamak istiyorum.

## Başarı göstergesi

Sonucu belirsiz kalan talep / tüm tercih talepleri

## Kapsam dışı

Kart basımı ve limit tahsisi

## Açık soru

Geciken yanıtları ekip bugün nasıl uzlaştırıyor?
