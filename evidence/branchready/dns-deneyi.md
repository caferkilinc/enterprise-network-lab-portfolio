# BranchReady · DNS arıza ve geri alma testi

**PASS · 16 Aralık 2026** — PC-A portalı IP ile açabiliyorken DNS hizmetinin durması yalnızca adla erişimi bozdu. Hizmet geri geldiğinde iki adres de aynı sayfayı açtı.

| Aşama | IP ile HTTP | Adla HTTP | DNS sorgusu |
| --- | --- | --- | --- |
| Kabul [T04](kanit/once/T04.txt) ve [T05](kanit/once/T05.txt) | Açıldı | Açıldı | 10.10.20.53 |
| DNS kapalı [IP](kanit/ariza/ip.txt) ve [ad](kanit/ariza/ad.txt) | Açıldı | Sayfa yüklenmedi | Üç kez 15 saniye zaman aşımı |
| [DNS geri açıldı](kanit/sonra/tekrar.txt) | Açıldı | Açıldı | 10.10.20.53 |

Çalışan lab üzerinde kabul tamamlandıktan sonra deney kopyasında yalnız SRV-01 → Services → DNS → DNS Service seçimi On → Off → On olarak değiştirildi. [Başlangıç](kanit/once/deney-baslangici.txt) ve [arıza ayarı](kanit/ariza/dns-secimi.txt) ayrı kaydedildi. HTTP açık kaldı. A kaydı korundu.

Aynı PC-A üzerinde IP ile erişimin sürmesi, iki alt ağ arasındaki yolun ve HTTP hizmetinin çalıştığını gösterdi. Tarayıcı boş kaldığında komut isteminde `nslookup portal.lab.test` ile DNS zaman aşımı doğrulandı. Geri alma sonrasında yeni sorgu ve iki ayrı tarayıcı denemesi başarılı oldu.

Kanıtlar simülatör ekranından alınan metin kayıtlarıdır. [İlk kurulum denemesi](kanit/ilk-deneme.txt) kontrollü arıza deneyinden ayrıdır. [Üç zorunlu kontrolün raporu](kabul.md)
