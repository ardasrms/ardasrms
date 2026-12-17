# CargoRoute — Teslimat ve yeniden planlama

Lojistik · Portfolyo için kurgusal vaka

## Problem

Başarısız teslimat sonrası paket hem eski hem yeni rotada görünebiliyor.

## Önerilen çözüm

Kurye teslim edememe nedenini kaydeder. Planlamacı paketi uygun rotaya tek işlemde aktarır.

## Rol

Rota planlamacısı

## Mevcut durum

Gün sonu listesinden paketleri yeniden dağıtır.

## Hedef akış

Nedeni kaydet → Uygun rotayı seç → Atamayı güncelle

## İş kuralı

Bir paket aynı anda yalnızca bir aktif rotada bulunabilir.

## Test senaryosu

İki planlamacı aynı paketi farklı rotalara atıyor

## Kabul ölçütü

İlk atama korunur. İkinci kullanıcıya güncel rota gösterilir.

## Kullanıcı ihtiyacı

Yeniden atanacak paketlerin güncel rotasını görmek istiyorum.

## Başarı göstergesi

Çift aktif ataması olan paket / yeniden atanan paket

## Kapsam dışı

Araç takibi ve güzergâh optimizasyonu

## Açık soru

Hangi nedenler aynı gün tekrar dağıtıma uygun?
