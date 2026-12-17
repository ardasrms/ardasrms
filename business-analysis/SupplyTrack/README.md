# SupplyTrack — Stok ve satın alma talepleri

Tedarik · Portfolyo için kurgusal vaka

## Problem

Açık siparişler dikkate alınmadığında aynı malzeme için gereksiz talepler açılıyor.

## Önerilen çözüm

Kullanılabilir stok ve zamanında gelecek siparişler birlikte değerlendirilir. Eksik miktar satın alma uzmanına önerilir.

## Rol

Satın alma uzmanı

## Mevcut durum

Stok ve sipariş listelerini ayrı ayrı inceler.

## Hedef akış

İhtiyacı gir → Zamanında gelecek miktarı ekle → Açığı öner

## İş kuralı

Öneri, ihtiyacı aşan arzda sıfırdır. Geç teslimatlar hesaba katılmaz.

## Test senaryosu

İhtiyaç 100, serbest stok 40, zamanında teslim 35, geç teslim 20

## Kabul ölçütü

Sistem 25 birim önerir ve geç gelecek 20 birimi ayrıca gösterir.

## Kullanıcı ihtiyacı

Önerilen miktarın hangi siparişlere dayandığını görmek istiyorum.

## Başarı göstergesi

Mükerrer olduğu için iptal edilen talep / tüm talepler

## Kapsam dışı

Tedarikçi ihalesi ve fatura işlemleri

## Açık soru

Teslim tarihi belirsiz siparişler nasıl ele alınmalı?
