# BranchReady · 1B kabulü ve devir teslim

Bu rapor bir personel bilgisayarının üç kontrolünü kapsar. [Aşama 1](roadmap.md) ayrıca iki istemcinin farklı DHCP kiraları aldığını göstermeyi gerektirir. Tek istemcili rapor o aşamayı kapatmaz. [3 Aralık kaydı](../evidence/01b-router-readback-2026-12-03.txt) yalnızca başlangıç durumunu belgeler.

[16 Aralık kabul raporu](../evidence/branchready/kabul.md) · [DNS arıza deneyi](../evidence/branchready/dns-deneyi.md) · [İlk deneme](../evidence/branchready/kanit/ilk-deneme.txt)

## Çevrimdışı kullanım

Depo kökünde Python 3.9 veya üzeriyle çalıştır. Ek paket gerekmez. Araç yalnız yerel dosyaları okur. Packet Tracer, SSH veya harici hizmetlerle iletişim kurmaz.

```sh
python3 tools/branchready.py evidence/branchready/sonuc.json
python3 tools/branchready.py examples/branchready/ornek.json
python3 -m unittest discover -s tests -v
```

[Örnek girdi](../examples/branchready/ornek.json) ve yanındaki iki metin kurgudur. Örnek raporda T03 geçer, T04 başarısız olur ve T05 yapılmamıştır. Beklenen karar **Teslime hazır değil**.

Gerçek oturum için repo dışında ayrı bir klasör kullan. Aşağıdaki boş şemayı orada `sonuc.json` olarak sakla. Örnek gözlemleri veya örnek kanıtları taşımadan yalnız kendi çıktılarını ekle.

```json
{
  "example": false,
  "client": "PC-A",
  "tests": {
    "T03": {"status": "NOT_RUN"},
    "T04": {"status": "NOT_RUN"},
    "T05": {"status": "NOT_RUN"}
  }
}
```

- Her oturumda tek `client` seç (`PC-A` veya `PC-B`). Ayrı istemci veya tekrar için yeni kayıt tut.
- Yapılan teste `PASS` veya `FAIL` gir. `observed` alanına gözlemi, `evidence` alanına JSON'un bulunduğu klasöre göre kanıt yolunu yaz. Örneğin `kanit/T03.txt` kullan. Eksik test satırı `NOT_RUN` olur.
- Üç satır da `PASS` ve her kanıt okunabilir, boş olmayan bir dosyaysa karar **Teslime hazır** olur. Diğer geçerli kayıtlarda karar **Teslime hazır değil** olur. Kanıt eksikse elle girilen durum korunur. İçeriğin gerçekten sonucu desteklediğini devralan kişi denetler.
- Geçersiz girdi veya yazma hatası çıkış kodu 2 verir. Kod 0 raporun üretildiğini gösterir. Karar raporda yer alır. `-o` verilmezse rapor terminale yazılır. Mevcut raporun üzerine yazılmaz.

```sh
python3 tools/branchready.py ../branchready-yerel/sonuc.json -o ../branchready-yerel/kabul-01.md
```

## Devir teslim kontrol listesi

- [ ] Tarihi, Packet Tracer sürümünü, kullanılan 1B kopyasını ve personel bilgisayarını kaydet. Orijinal dosyaları koru. [Adres planını](roadmap.md#address-plan) kontrol et.
- [ ] **T03** · İstemcide DHCP seçimini ve `ipconfig /all` çıktısını R-HQ üzerindeki `show ip dhcp binding` ile karşılaştır. Tek metin kaydında kira, 10.10.10.100–199 aralığındaki tam adres, /24 maske, 10.10.10.1 ağ geçidi ve 10.10.20.53 DNS görünsün.
- [ ] **T04** · Aynı istemcide Web Browser ile `http://10.10.20.53` açıldığında adresi ve portal içeriğini birlikte kaydet.
- [ ] **T05** · Aynı bilgisayarda `http://portal.lab.test` ile açılan sayfayı T04 ile karşılaştır. Adres ve içerik görünür olsun. İlk hatayı ve tekrarları ayrı sakla.
- [ ] Üçü geçince çalışan kopyayı sakla. R-HQ yapılandırmasının kaydedildiğini ve yeniden açıldığında korunduğunu ayrı bir kopyada kontrol et.
- [ ] **DNS deneyi** · Yalnız üçü geçtikten sonra ayrı bir simülasyon kopyası kullan. Önce doğru A kaydını, DNS servisinin durumunu ve iki URL sonucunu `once/` altında sakla. Yalnız SRV-01 üzerindeki DNS hizmetini kapat. HTTP, adresler ve DHCP ayarları aynı kalsın.
- [ ] `ariza/` altında IP ile portalın açıldığını ve ad çözümlemesinin başarısız olduğunu ayrı ayrı belgele. Önbellek nedeniyle ad hâlâ çalışıyorsa arızayı doğrulanmış sayma. Yeni DNS sorgusu görmeden sonuç çıkarma.
- [ ] DNS hizmetini eski durumuna getir. Aynı istemcide iki URL'yi yeniden dene ve sonuçları `sonra/` altında sakla. Deney kayıtlarını kabul kanıtlarıyla karıştırma.
- [ ] Raporu tekrar üret ve her satırı kanıtıyla karşılaştır. Eksikleri, devralacak kişiyi ve sonraki işlemi kaydet. Teslim kararı yayın izni vermez. Paylaşım öncesi profil, e-posta, dosya yolları, parolalar, cihaz ayarları, görüntüler ve Git geçmişini incele. [Yayın kontrolünü](release-notes.md) tamamlayıp sahibinin açık onayını bekle.

## 90 saniyelik demo

| Süre | Gösterim |
| --- | --- |
| 0–15 sn | Mevcut topolojide istemciden R-HQ üzerinden SRV-01'e giden yolu göster. |
| 15–35 sn | T03 kaydında istemci adresi ile kirayı eşleştir. Ağ geçidi ve DNS alanlarını göster. |
| 35–55 sn | T04 ve T05 ekranlarında iki farklı URL ile aynı portal içeriğini karşılaştır. |
| 55–75 sn | Ayrı kopyadaki önce, arıza ve geri alma kayıtlarından DNS değişikliğinin etkisini anlat. |
| 75–90 sn | JSON'dan raporu üret. Kararı ve devralanın kontrol edeceği kanıt yolunu göster. |

Gerçek çıktı yoksa ilgili bölümü beklemede göster. Aracı tanıtırken örnek raporun başlığını görünür tut.
