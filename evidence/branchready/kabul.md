# BranchReady · 1B kabul raporu

**Teslime hazır**

Personel istemcisi · PC-A

| Test | Beklenen | Gözlenen | Durum | Kanıt dosyası |
| --- | --- | --- | --- | --- |
| T03 | DHCP ile 10.10.10.100–10.10.10.199/24, ağ geçidi 10.10.10.1, DNS 10.10.20.53 | 10.10.10.100/24, geçit 10.10.10.1 ve DNS 10.10.20.53. R-HQ kirası PC-A ile eşleşti. | PASS | kanit/once/T03.txt |
| T04 | http://10.10.20.53 üzerinden portal açılır | IP ile Cisco Packet Tracer karşılama sayfası ve dört bağlantı açıldı. | PASS | kanit/once/T04.txt |
| T05 | http://portal.lab.test üzerinden aynı portal açılır | İlk sorguda zaman aşımı görüldü. DNS hizmeti açılınca ad 10.10.20.53 adresine çözüldü ve aynı sayfa açıldı. | PASS | kanit/once/T05.txt |

Durumlar elle girildi. Araç kanıt dosyasının varlığını ve boş olmadığını kontrol eder. İçeriği ve gözlemi devralan kişi karşılaştırmalıdır.
