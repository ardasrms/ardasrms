# RefundX — Kısmi iade ve geri ödeme

E-ticaret · Portfolyo için kurgusal vaka

## Problem

Çok ürünlü siparişlerde tekrar gelen depo bildirimi ikinci bir ödeme talebi doğurabiliyor.

## Önerilen çözüm

İade satırı ile ödeme talebi eşleştirilir. Müşteri yalnızca kabul edilen ürünün iade durumunu görür.

## Rol

İade uzmanı

## Mevcut durum

Depo listesini ödeme ekranıyla karşılaştırır.

## Hedef akış

Ürünü doğrula → İade satırını kontrol et → Ödeme talebi aç

## İş kuralı

Aynı iade satırı için ikinci ödeme talebi oluşturma.

## Test senaryosu

Üç üründen biri kabul edilmiş ve aynı olay iki kez gelmiş

## Kabul ölçütü

Tek ürün için tek ödeme talebi açılır. Diğer iki satır değişmez.

## Kullanıcı ihtiyacı

İade edilen ürünün ödeme durumunu siparişin kalanından ayrı izlemek istiyorum.

## Başarı göstergesi

Birden fazla ödeme talebi açılan satır / kabul edilen satır

## Kapsam dışı

Kargo ücretinin paylaştırılması

## Açık soru

Depo tekrar bildirimlerinde hangi kimlik sabit kalıyor?
