# Wave durum defteri

Başlangıç: paket oluşturuldu; kod/araştırma/test uygulanmadı. Luna her wave sonrası durum, commit SHA ve rapor yolu ekleyecek. Bu tablo plan durumudur, repo test sonucu değildir.

| Wave | Görev | Başlangıç bağımlılığı | Durum |
|---|---|---|---|
| W00 | Baseline, kapsam ve araç hazırlığı | Yok | PARTIAL |
| W01 | New Document ve güvenli belge yaşam döngüsü | W00 yerel baseline | PASS |
| W02 | Command Browser context menu ve tree state | W00 | PASS |
| W03 | Registry v2 şeması ve migration | W00 | PASS |
| W04 | Parametre, prompt ve journal render motoru | W03 | PASS |
| W05 | Insert Command ve Insert with Edit GUI | W01,W02,W03,W04 | PASS |
| W06 | Fluent Meshing 25.2 tam envanter ve parametre araştırması | W03,W04; GUI W05 ile entegrasyon | PARTIAL |
| W07 | Fluent Solution 25.2 tam envanter ve parametre araştırması | W03,W04 | PARTIAL |
| W08 | Fluent sürüm farkları 24.2, 25.1, 25.2, 26.1 | W06,W07 | PARTIAL |
| W09 | MAPDL / APDL komut kütüphanesi | W03,W04 | PARTIAL |
| W10 | Mechanical, Workbench, SpaceClaim/Discovery, DesignModeler | W03,W04 | PARTIAL |
| W11 | CFX, CFD-Post, ICEM CFD, TurboGrid | W03,W04 | PARTIAL |
| W12 | AEDT, AQWA, Motion, System Coupling ve kapsam kapanışı | W03,W04 | PARTIAL |
| W13 | İş akışı ontolojisi ve sıralama veri motoru | W03,W06–W12 araştırma çıktıları; partial data ile geliştirilebilir | PARTIAL |
| W14 | Workflow / Command Tree / A–Z ve filtre arayüzü | W02,W05,W13 | PARTIAL |
| W15 | Journal bağımlılık ve parametre linter entegrasyonu | W04,W13 | PARTIAL |
| W16 | Büyük katalog performansı, erişilebilirlik, i18n ve offline | W05,W14 | PARTIAL |
| W17 | Registry kalite kapısı, kaynak lisansı ve kapsam denetimi | W06–W16 | PARTIAL |
| W18 | Paketleme, CLI ve HPC Client GUI plugin sözleşmesi | W03–W17 implemented subset | PASS |
| W19 | Gerçek ANSYS lokal doğrulama ve uçtan uca senaryolar | W05,W06–W18 relevant scope | BLOCKED |
| W20 | Luna bağımsız final audit, düzeltmeler ve teslim | W00–W19; blockers allowed for reporting not GO | PARTIAL |

## Önceki durum kayıtları
- Başlangıç repo HEAD: `4c3dbf919035104e2e6e526c1fb13a8433f11898`.
- W00: yerel baseline doğrulandı; HY4 web probe HTTP 429. Rapor `reports/command-builder/W00/`.
- W01 implementation: `4af2d4d1b77cdc54ebc43c85c4a6f37c5b0ad074`. Rapor `reports/command-builder/W01/`.
- W02 implementation: `8f04d8d94b31b0b94e928c2dbbcf52a32b289b8d`. Rapor `reports/command-builder/W02/`.
- W03 implementation: `11c96632926de6c28b1497363bc3492ff0dee130`. Rapor `reports/command-builder/W03/`.
- W04 implementation: `30e53634a59a97e26b1b28ad8f5e02b7ca434717`. Rapor `reports/command-builder/W04/`.
- W05 implementation: `ac9f218f700df32d8a30329162b2095d9e18383e`. Rapor `reports/command-builder/W05/`.
- W08 implementation: `d29062baab29bf0a96d19f433411a8b00faf2734`. Rapor `reports/command-builder/W08/`.
- W09 implementation: `5014aa6029821b8023209c7aed7436adbb5d7582`. Rapor `reports/command-builder/W09/`.
- W13 implementation: `126130c597a5e2bd0df9741e1e14c1f27b4e1b7e`. Rapor `reports/command-builder/W13/`.
- W14 implementation: `ad8b94ccc8a8eff137ac2dd81e351126d769eeb7`. Rapor `reports/command-builder/W14/`.
- W15 implementation: `2e96cd2e7828e01987a1de2c14b4f765b3524173`. Rapor `reports/command-builder/W15/`.
- W16 implementation: `299ff87829e42b6fc6aa5d24743fc419f74ca651`. Rapor `reports/command-builder/W16/`.
- W17 implementation: `55876b2f7a6b35572b28130f95abb86e67da2fa6`. Rapor `reports/command-builder/W17/`.
- W18 implementation: `8bb0945`. Rapor `reports/command-builder/W18/`.
- W19 implementation: `587aa14`. Rapor `reports/command-builder/W19/`.
- W20 implementation: `57a1172`. Rapor `reports/command-builder/W20/`.
- W06 araştırma paket planı: `5f936c9`. HY4 ikinci deneme HTTP 429.
- W06 devam: `413c504`, `46ebedf`, `0b0b2f1`, `960f9d0`, `3cdbda6`. Son HY4 denemesi HTTP 429.
- Son implementation commit: `3cdbda6`.
- Son audit: PARTIAL, W20 ikinci geçiş ve devam doğrulaması.
- Offline editor readiness: OFFLINE_EDITOR_NO-GO (tam kapsam).
- Runtime readiness: ANSYS_RUNTIME_NO-GO; gerçek çalışma NOT_RUN.
- Sonraki wave: W06 (HY4 erişimi sonrası).

## Güncel durum · 2026-12-19

- Dal `codex/ansys-command-builder-waves`. Son uygulama commit'i
  `599c0d8`. Ayrıntılı audit `reports/command-builder/W20/CONTINUATION_AUDIT.md`.
- OpenCode Go `opencode-go/hy4-flash` ile araştırma çalıştı. Önceki
  HTTP 429 kayıtları Free sağlayıcısına aittir. Araştırma çıktıları aday
  kanıt olarak değerlendirildi ve resmî kaynaklar ayrıca açıldı.
- W06/W07 PARTIAL. Fluent 25.2 içinde 4.882 yolun 129'u kaynakla
  sınıflandırıldı. Tam imza doğrulanmadı. Seçili beş bölümde 1.305
  başlık yerel yollarla eşleşti. Bu sayı tüm TUI kapsamını göstermiyor.
- W09 PARTIAL. MAPDL 25.2 sözlük başlıklarının 1.370'i yerel
  katalogda bulunuyor. Beş ek eski yol korunuyor. 10 tam imza ve
  13 kısmi kayıt kaynakla incelendi.
- W10/W11/W12 PARTIAL. Ürün kılavuzları kaydedildi. System Coupling
  için iki komut incelendi. Diğer ürünlerde komut envanteri eksik.
- W13/W14 PARTIAL. 16 kılavuz başvurusu ve iki seçili komut iş akışı
  var. MAPDL işlemci geçişleri ve Fluent başlatma yöntemleri gösteriliyor.
- W17 PARTIAL. 6.259 kayıt, 11 tam imza, varsayılan girdilerle
  10 render sonucu ve 6.234 çözümlenmemiş kayıt var. Kaynak kullanım
  hakları ve tüm ürünlerin resmî paydaları doğrulanmadı.
- W18 uygulanan paketleme sözleşmesi PASS. Çevrimdışı wheel kuruldu,
  6.259 kayıt ve 18 iş akışı yüklendi. Plugin export PASS.
- W19 BLOCKED. Yerel lisans ve kullanım izni doğrulanamadı.
  ANSYS çalışma testleri NOT_RUN.
- W20 PARTIAL. Windows wxPython ile 198 test geçti, Ruff ve diff
  kontrolleri geçti. Tam kapsam için OFFLINE_EDITOR_NO-GO ve
  ANSYS_RUNTIME_NO-GO. Ayrıntılar W20 audit kaydında.
- Sıradaki işler W06/W07 ve W09–W12 için kaynakla doğrulanmış
  imzalar ve eksik envanterler. W19 için izinli yerel lisans kanıtı gerekiyor.
  Araştırma paketi dizini `reports/command-builder/W06/research-packet-index-v7.json`.

## Güncel durum · 2026-12-20

- Uygulama `9f6ca04` üzerinde 205 native Windows testi geçti. Ruff, diff, çevrimdışı wheel ve plugin export kontrolleri geçti.
- W06/W07, W09/W10 ve W13 kaynak destekli yeni kayıtlarla ilerledi. W06–W17 ve W20 PARTIAL. W18 uygulanan sözleşme kapsamında PASS. W19 BLOCKED, gerçek ANSYS NOT_RUN.
- 6.269 kayıt içinde 23 tam imza ve 19 varsayılanlarla render edilebilir kayıt var. 6.226 kayıt çözümlenmedi. 21 iş akışının 16'sı yalnızca kılavuz başvurusu.
- Ayrıntılar `reports/command-builder/W20/AUDIT-20261220.md`, `W17/coverage-20261220.json` ve `W06/research-packet-index-v8.json` içinde. Tam kapsam OFFLINE_EDITOR_NO-GO ve ANSYS_RUNTIME_NO-GO.
- Sıradaki işler W06/W07 ve W09–W12 için kaynak destekli imzalar ve eksik ürün envanterleri. Yerel lisans ve kullanım izni doğrulanmadan W19 çalıştırılmayacak. Kaynak hakları açık.

## Güncel durum · 2026-12-20 ikinci geçiş

- Son uygulama `78f1dad`. Tam native Windows testinde 222 geçti. Ruff, diff, çevrimdışı wheel ve plugin export kontrolleri geçti.
- W11 CFD-Post için dört belgelenmiş işlem, CFX-Pre için üç imzası eksik referans ekledi. W10 Workbench CFX çağrılarını ve türlenmiş `CreateSystem` başvurularını ekledi. W13 örnek akışları eşledi.
- 6.281 kayıtta 33 tam imza ve 27 varsayılanlarla render edilebilir kayıt var. 6.228 kayıt çözümlenmedi. 24 iş akışının 16'sı kılavuz başvurusu. 199 araştırma paketi açık.
- W06–W17 ve W20 PARTIAL, W18 uygulanan sözleşme kapsamında PASS, W19 BLOCKED. Yerel lisans ve izin doğrulanmadı, gerçek ANSYS NOT_RUN. Tam kapsam OFFLINE_EDITOR_NO-GO ve ANSYS_RUNTIME_NO-GO.
- Ayrıntılar `reports/command-builder/W20/AUDIT-20261220-r2.md`, `W17/coverage-20261220-r5.json` ve `W06/research-packet-index-v12.json` içinde. Sıradaki işler W06/W07 ve W09–W12 için kaynak destekli imzalar ve ürün envanterleri.

## Güncel durum · 2026-12-20 AEDT geçişi

- W12-C01/C02: AEDT 25.2 HFSS için sekiz belgelenmiş çağrı, GUI yönlendirmesi ve zorunlu sabit argüman desteği. W13-C11: örnek tasarım sırası ve nesne atamaları.
- 6.289 kayıt, 41 tam imza, varsayılanlarla render edilebilen 30 kayıt var. 6.228 kayıt çözümlenmedi. 25 iş akışının 16'sı kılavuz başvurusu. 199 araştırma paketi açık.
- W06–W17 ve W20 PARTIAL. W18 uygulanan sözleşme kapsamında PASS. W19 BLOCKED ve gerçek ANSYS NOT_RUN. Yerel lisans ve kullanım izni doğrulanmadı.
- 225 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin export kontrolleri geçti. Audit `reports/command-builder/W20/AUDIT-20261220-r3.md`, kapsam `W17/coverage-20261220-r7.json`, araştırma dizini `W06/research-packet-index-v13.json`.
- Tam kapsam OFFLINE_EDITOR_NO-GO ve ANSYS_RUNTIME_NO-GO. Sıradaki işler W09 MAPDL modelleme imzaları ve diğer ürünlerin resmî envanterleri.

## Güncel durum · 2026-12-20 MAPDL geçişi

- W09-C13–C16: N, K, L, E, A, MP, D, F ve ET sayısal çağrıları belgelendi. Yapısal yükler, malzeme etiketleri ve eleman seçeneklerinde desteklenen alt küme sınırlı.
- 6.289 kayıt, 50 tam imza, varsayılanlarla render edilebilen 30 kayıt var. 6.219 kayıt çözümlenmedi. 25 iş akışının 16'sı kılavuz başvurusu. 199 araştırma paketi açık.
- W06–W17 ve W20 PARTIAL. W18 uygulanan sözleşme kapsamında PASS. W19 BLOCKED, gerçek ANSYS NOT_RUN. Yerel lisans ve kullanım izni doğrulanmadı.
- 229 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin export kontrolleri geçti. Audit `reports/command-builder/W20/AUDIT-20261220-r4.md`, kapsam `W17/coverage-20261220-r10.json`, araştırma dizini `W06/research-packet-index-v16.json`.
- Tam kapsam OFFLINE_EDITOR_NO-GO ve ANSYS_RUNTIME_NO-GO. Sıradaki bağımsız işler W06/W09–W12 kaynak destekli imzalar ve resmî envanter karşılaştırmaları.

## Güncel durum · 2026-12-20 AQWA ve çözüm ayarları

- W10/W13 Mechanical çağrıları ve sonuç akışı eklendi. SpaceClaim kılavuzları doğrulandı. Sürümle eşleşen yerel sınıf kitaplığı veya kayıt oturumu bulunamadığı için çalıştırılabilir imza eklenmedi.
- W04/W12 AQWA DPTH, DENS ve ACCG GLOB kayıtlarını sabit sütunlarda biçimlendiriyor. W13 isteğe bağlı GLOB grubu eklendi. Yeniden açma tanıması sınırlı, yerel AQWA lint doğrulaması yok.
- W09 CMSEL alt kümesi ve PSTRES, ERESX, TREF çağrıları eklendi. CM, CP, CE, DDELE, FDELE, LUMPM, TUNIF, RSYS ve EQSLV kısmi. SSTIF aktif başvuruda bulunamadı.
- 6.298 kayıt, 63 tam imza ve varsayılanlarla 39 render sonucu var. 6.215 kayıt çözümlenmedi. 28 akışın 17'si kılavuz başvurusu. 199 araştırma paketi açık. Tüm resmî paydalar ve kaynak kullanım hakları doğrulanmadı.
- W06–W17 ve W20 `PARTIAL`. W18 uygulanan paketleme sözleşmesi kapsamında `PASS`. W19 `BLOCKED`, gerçek ANSYS `NOT_RUN`. İzinli yerel lisans ve kurulum doğrulanmadı.
- 251 native Windows testi, Ruff, diff, çevrimdışı wheel kurulumu ve plugin export doğrulaması geçti. Audit `reports/command-builder/W20/AUDIT-20261220-r5.md`, kapsam `W17/coverage-20261220-r14.json`, araştırma dizini `W06/research-packet-index-v20.json`.
- Tam kapsam `OFFLINE_EDITOR_NO-GO` ve `ANSYS_RUNTIME_NO-GO`. Sıradaki bağımsız işler W06/W09–W12 kaynak incelemesi ve resmî envanter karşılaştırmalarıdır. W19 izinli yerel kurulum ve lisans kanıtını bekliyor.

### Belge bağlamı düzeltmesi

- W04-C04/C05 Mechanical yeniden açma ve etkin belge ürün seçimini düzeltti. `f1c3c50` ve `0e4cb72` üzerinde 254 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin export kontrolleri geçti.
- İkinci geçiş `reports/command-builder/W20/AUDIT-20261220-r6.md` içinde. Kapsam ve engeller r5 ile aynı.

## Güncel durum · 2026-12-20 Fluent başlangıç örneği

- W07-C16 üç belgelenmiş satır içi örneği düzenlenebilir kıldı. Tam prompt ve varsayılanlar bilinmiyor. W13-C15 kaynaklı başlangıç sırasını eşledi.
- W17-C20 kısmi örnekleri varsayılanlı tam imza sayısından ayırdı. 6.298 kayıt, 63 tam imza, 39 varsayılanlı render, 3 kısmi satır içi örnek ve 6.215 çözümlenmemiş kayıt var. 29 akışın 17'si kılavuz başvurusu. 199 araştırma paketi açık.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan paketleme sözleşmesi kapsamında `PASS`. W19 `BLOCKED`, gerçek ANSYS `NOT_RUN`. Yerel lisans ve kurulum doğrulanmadı.
- 260 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin export geçti. Audit `reports/command-builder/W20/AUDIT-20261220-r7.md`, kapsam `W17/coverage-20261220-r15.json`, araştırma dizini `W06/research-packet-index-v21.json`.
- Tam kapsam `OFFLINE_EDITOR_NO-GO` ve `ANSYS_RUNTIME_NO-GO`. Sıradaki bağımsız işler W06/W07 kaynak incelemesi ve diğer ürünlerin envanter karşılaştırmalarıdır.

## Güncel durum · 2026-12-20 Meshing geçişi

- W06-C23 rapid-octree için üç kısmi ayar kaydetti. Ortak günlük sürümü örneği
  25.2 ile sınırlandı. Tam prompt ve varsayılanlar doğrulanmadı.
- 6.298 kayıt, 63 tam imza, 39 varsayılanlı render ve 4 kısmi satır içi örnek var.
  6.215 kayıt çözümlenmedi. 29 akışın 17'si kılavuz başvurusu, 199 araştırma
  paketi açık. W17 dökümü `W17/coverage-20261220-r16.json`.
- 261 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin export geçti.
  Audit `reports/command-builder/W20/AUDIT-20261220-r8.md`, araştırma dizini
  `W06/research-packet-index-v22.json`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşme kapsamında `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. Tam kapsam `OFFLINE_EDITOR_NO-GO` ve
  `ANSYS_RUNTIME_NO-GO`. Sıradaki bağımsız işler diğer kaynaklı imzalar ve
  ürün envanter karşılaştırmalarıdır.

## Güncel durum · 2026-12-20 CFD-Post geçişi

- W11-C05/C06, belgelenmiş `>print` ve `>chart` biçimlerini ekledi. W11-C07
  dört kısmi komutu ve aranabilir kaynak alanlarını kaydetti. Eksik imzalar
  render edilmiyor. W11-C08 kaynak ve sınır denetimini kaydetti.
- 6.304 kayıt, 65 tam imza, 40 varsayılanlı render, 4 kısmi satır içi örnek ve
  6.219 çözümlenmemiş kayıt var. 29 akışın 17'si kılavuz başvurusu. 200 araştırma
  paketi açık. Kapsam `W17/coverage-20261220-r17.json` içinde.
- 265 Windows testi, Ruff, diff, çevrimdışı wheel kurulumu ve plugin export
  doğrulaması geçti. Denetim `reports/command-builder/W20/AUDIT-20261220-r9.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşme kapsamında `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. `OFFLINE_EDITOR_NO-GO` ve
  `ANSYS_RUNTIME_NO-GO` sürüyor. Sıradaki bağımsız işler kaynaklı imzalar ve
  ürün envanter karşılaştırmalarıdır.

## Güncel durum · 2026-12-20 ICEM geçişi

- W11-C09–C14, ICEM Tcl desteğini ve altı kaynaklı imzayı ekledi. Yedi seçili
  bölümde 799 başlık eşleşti. Kaynaktaki 1.904 argüman adı ve 558 varsayılan
  gösterimi salt okunur sunuluyor. 213 biçimde çözümlenmemiş gösterim var.
- 7.103 kayıt, 71 tam imza, 40 varsayılanlı render ve 4 kısmi satır içi örnek var.
  7.012 kayıt çözümlenmedi. 29 akışın 17'si kılavuz başvurusu. 225 araştırma
  paketi açık. Kapsam `W17/coverage-20261220-r18.json` içinde.
- 270 Windows testi, Ruff, diff, çevrimdışı wheel kurulumu ve plugin export
  doğrulaması geçti. Denetim `reports/command-builder/W20/AUDIT-20261220-r10.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşme kapsamında `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. `OFFLINE_EDITOR_NO-GO` ve
  `ANSYS_RUNTIME_NO-GO` sürüyor. Sıradaki bağımsız işler diğer ürünlerin kaynaklı
  imzaları ve envanter karşılaştırmalarıdır.

## Güncel durum · 2026-12-20 TurboGrid ve örnek akışlar

- W11-C15–C19, TurboGrid için 13 eylem kaydetti. 9 tam imza ve 1 kısmi
  `savemesh` biçimi var. `onefile` alanının tam semantiği doğrulanmadı.
- W13-C16–C18, ICEM ve TurboGrid örneklerinin sırasını kaynaklara bağladı.
  Bunlar ürünlerin tüm iş akışlarını kapsamıyor.
- 7.120 kayıt, 80 tam imza, 45 varsayılanlı render, 4 kısmi satır içi örnek,
  1 belgelenmiş kısmi eylem ve 7.020 çözümlenmemiş kayıt var. 31 akışın 17'si
  kılavuz başvurusu. 226 araştırma paketi açık. Kapsam `W17/coverage-20261220-r19.json`.
- 276 Windows testi, Ruff, diff, çevrimdışı wheel kurulumu ve plugin export
  doğrulaması geçti. Denetim `reports/command-builder/W20/AUDIT-20261220-r11.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşme kapsamında `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. `OFFLINE_EDITOR_NO-GO` ve
  `ANSYS_RUNTIME_NO-GO` sürüyor. Sıradaki bağımsız işler kaynaklı imzalar ve
  ürün envanter karşılaştırmalarıdır.
## Güncel durum · 2026-12-20 System Coupling geçişi

- W12-C04/C05, 25.2 Forte örneğine dayanan katılımcı, arayüz, aktarım ve
  çözüm biçimlerini ekledi. Tam imzalar ve varsayılanlar doğrulanmadı.
- W13-C19, Forte–Fluent örneğinin sırasını eşledi. W12-C06 ve W13-C20
  kaynak kapsamını denetledi. Eski geliştirici bağlantısı ana sayfaya yönlendi.
- 7.123 kayıt, 80 tam imza, 45 varsayılanlı render, 4 satır içi örnek,
  5 belgelenmiş kısmi biçim ve 7.023 çözümlenmemiş kayıt var. 32 akışın
  17'si kılavuz başvurusu. 226 araştırma paketi açık. W06-C29 ve
  W17-C26 çıktıları v26 ve r20 dosyalarında.
- 281 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin doğrulaması geçti.
  Denetim `reports/command-builder/W20/AUDIT-20261220-r12.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşmede `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. `OFFLINE_EDITOR_NO-GO` ve
  `ANSYS_RUNTIME_NO-GO` sürüyor. Sıradaki bağımsız işler kaynaklı
  ürün imzaları ve envanter karşılaştırmalarıdır.
## Güncel durum · 2026-12-20 etkileşimli çözüm

- W12-C07/C08, beş System Coupling etkileşimli çağrısını kaynakla doğruladı.
  Tam anahtar argüman kümeleri doğrulanmadı. W06-C30 ve W17-C27
  kapsamı güncelledi.
- 7.128 kayıt, 80 tam imza, 45 varsayılanlı render, 4 satır içi örnek,
  10 belgelenmiş kısmi biçim ve 7.028 çözümlenmemiş kayıt var. 32 akışın
  17'si kılavuz başvurusu. 226 araştırma paketi açık. Kapsam r21, indeks v27.
- 286 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin doğrulaması geçti.
  Denetim `reports/command-builder/W20/AUDIT-20261220-r13.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşmede `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. Her iki hazır olma kapısı `NO-GO`.

## Güncel durum · 2026-12-20 MAPDL ağ ve yük

- W09-C20/C21, MSHAPE imzasını ve BF, BFE, ESIZE, LESIZE kısmi
  alanlarını kaynakla doğruladı. Bağlamsal varsayılanlar sayısal değere
  dönüştürülmedi.
- 7.128 kayıt, 81 tam imza, 46 varsayılanlı render, 4 satır içi örnek,
  10 belgelenmiş kısmi biçim ve 7.027 çözümlenmemiş kayıt var. 32 akışın
  17'si kılavuz başvurusu. 226 araştırma paketi açık. W06 v28 ve W17 r22.
- 288 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin doğrulaması geçti.
  İlk testte eski katalog beklentisi düzeltildi. Denetim
  `reports/command-builder/W20/AUDIT-20261220-r14.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşmede `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. Her iki hazır olma kapısı `NO-GO`.
## Güncel durum · 2026-12-20 MAPDL sözlük dizini

- W09-C22/C23, 1.370 resmî sözlük bağlantısını açtı. 1.346 sözdizimi
  satırında 5.702 alan girdisi ayrıştırıldı. 24 biçim çözümlenemedi.
  1.320 eksik imzalı kayıt alan adlarını salt okunur sunuyor.
- W16-C02, 7.128 kayıtlı wx kataloğunu ölçtü. Filtre p95 değerleri
  66,81–111,06 ms. Elle erişilebilirlik ve DPI kabulü açık.
- W06 v29 ve W17 r23 kapsamında 81 tam imza, 46 varsayılanlı render,
  4 satır içi örnek, 10 belgelenmiş kısmi biçim ve 7.027 çözümlenmemiş
  kayıt var. 32 akışın 17'si kılavuz başvurusu. 226 paket açık.
- 290 Windows testi, Ruff, diff, çevrimdışı wheel ve plugin doğrulaması geçti.
  Denetim `reports/command-builder/W20/AUDIT-20261220-r15.md`.
- W06–W17 ve W20 `PARTIAL`, W18 uygulanan sözleşmede `PASS`, W19
  `BLOCKED`. Gerçek ANSYS `NOT_RUN`. Her iki hazır olma kapısı `NO-GO`.

## Güncel durum · 2026-12-21 W15-C02 denetimi

- `0ef081c` MAPDL literal kontrolü ikinci geçişte denetlendi. Eksik enum-choice
  alan kanıtı ve `4D` gibi geçersiz literal kapsamı düzeltildi; MAPDL 25.2
  MSHAPE seçenekleri resmî kaynakla doğrulandı. Düzeltme ve W15-C02 raporları
  `2bb77e4d692c899ab8a6e77b7a9bef33ca787e89` commit'inde. W15-C02 `PASS`, W15
  genel kapsamı `PARTIAL`.
- W06 index v29 ve W17 coverage r23 sayaçları değişmedi: 7.128 kayıt,
  1.124 belgelenmiş, 81 tam imza, 46 varsayılanla render edilebilir,
  4 satır içi örnek, 10 belgelenmiş eylem alt kümesi, 7.027 çözümlenmemiş ve
  sıfır runtime doğrulamalı kayıt. 13 kapsamın yalnız ikisinde resmî payda var.
  32 akışın 17'si yalnız referans; W06 dizininde 226 paket girdisi bulunuyor.
- Native Windows `.venv` (Python 3.12.4, wxPython 4.4.0) testi 295 geçti.
  Ruff, `git diff --check`, çevrimdışı wheel build/izole kurulum ve Plugin API 2
  export/hash kontrolleri geçti. Ayrıntı, log yolları ve SHA-256 değerleri
  `reports/command-builder/W20/AUDIT-20261221-r16.md` içinde.
- W06–W17 ve W20 `PARTIAL`; W18 uygulanan sözleşmede `PASS`; W19 `BLOCKED`.
  Gerçek ANSYS `NOT_RUN`; offline editor ve runtime readiness `NO-GO`. Sıradaki
  bağımsız iş W06/W17 kapsamlarında resmî ürün paydaları ve eşleşmeyen yolların
  denetimi.

## Güncel durum · 2026-12-21 Tur 2 W17-C28

- W17-C28, coverage r24 ve `unresolved.jsonl` çıktısını güncel paketlerden
  yeniden üretti. 7.128 kayıt, 13 kapsam, 1.124 belgelenmiş kayıt, 81 tam
  imza, 46 varsayılanlı render, 4 satır içi örnek, 10 belgelenmiş eylem alt
  kümesi, 7.027 çözümlenmemiş kayıt ve sıfır runtime kaydı var. W06 index v29
  byte-identical kaldı: 226 paket girdisi.
- Seçili ICEM heading kapsamı 799/0 eksik/4 kapsam dışı; MAPDL sözlük kapsamı
  1.370/0 eksik/5 kapsam dışı. Bunlar tam ürün paydaları değildir. HY4 Flash
  `opencode-go/hy4-flash` resmi ICEM 25.2 sayfasında dört yol bildirdi; sayfa
  doğrudan açılamayıp giriş ekranına yönlendiği için bağımsız kaynak doğrulaması
  `BLOCKED` kaldı ve hiçbir imza terfi ettirilmedi.
- W17-C28 commit’i `7aae7b6e33ddec3535dc668435e85f2e2f89ee57`. Native Windows
  `.venv` tam test paketi 295 geçti; hedefli testler 9 geçti; Ruff, satır sınırı,
  çevrimdışı wheel/izole kurulum, Plugin API 2 export ve hash denetimleri geçti.
  Ayrıntılı kanıt `reports/command-builder/W20/AUDIT-20261221-r17.md` içinde.
- W17-C28 `PASS`; W06–W17 ve W20 genel durumları `PARTIAL`; W18 uygulanan
  paketleme sözleşmesinde `PASS`; W19 `BLOCKED`; gerçek ANSYS `NOT_RUN`.
  Offline editor ve runtime readiness `NO-GO`. Sıradaki bağımsız dilim
  W06/W07 Fluent 25.2 resmî payda ve eşleşmeyen yol denetimi; doğrudan kaynak
  erişimi olmadan envanter veya imza artırımı yapılmamalı.

## Güncel durum · 2026-12-21 Tur 3 W06/W07/W17

- W06-C31 seçili Fluent 25.2 Meshing kaynaklarını ve karşılaştırmayı doğruladı:
  446 resmî başlık, 446 yerel eşleşme, 0 eksik. W07-C17 seçili Solution
  bölümlerinde 873/873 eşleşmeyi doğruladı ve mevcut
  `solve/initialize/initialize-flow` sıfır parametreli imzasını kaynakla tekrar
  teyit etti. Beş bölümde toplam 1.305 benzersiz yol var; tam ürün paydası değil.
- Dokuz resmî Ansys 25.2 Fluent sayfası doğrudan HTTP 200 verdi; yönlendirme
  veya sign-in formu yok. PyFluent `/version/25.2/` 404, stable sayfası 0.45.0.
  Tur 3 kaynak ve model kanıtı `reports/command-builder/W06` ile
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round3\` altında.
- Fluent katalog kapsamı 4.882 kayıt: 99 Meshing, 65 Solution, 4.718 mode
  unknown; Fluent unresolved ledger 4.861. W06 index v29 226 packet olarak
  kaldı. Coverage r24 (7.128 kayıt, 7.027 unresolved) ve `unresolved.jsonl`
  değişmedi. r25 üretilmedi; seçili bölümler tüm TUI paydası değil.
- W06-C31 `73e04ef71f5319d0196f1811f0f0bcf37fdc9d54`, W07-C17
  `c730bb1af8b861d66e88b406ce9ed41d120fbb1f`, W17-C29
  `1d4de5b944a2727cc0eb509ad0763caedaf8b4ff` yerel commit’leri alındı.
- Native Windows `.venv` tam testi 295 geçti; Ruff ve 450 satır denetimi
  geçti (168 Python dosyası, en uzunu 448 satır). Offline wheel ve izole
  kurulum, 14 pack/7.128 kayıt yükleme, API 2 plugin export ve 127 dosyanın
  kaynak-wheel-kurulum hash eşleşmesi geçti. Rapor ve log SHA’ları
  `reports/command-builder/W20/AUDIT-20261221-r18.md` içindedir.
- W06–W17 ve W20 `PARTIAL`; W18 paketleme sözleşmesinde `PASS`; W19 `BLOCKED`.
  Gerçek ANSYS `NOT_RUN`; kaynak hakları ve tam Fluent TUI paydası açık.

## Güncel durum · 2026-12-21 Tur 4 W08 çoklu sürüm/API

- W08-C32 `6a23abe1fff1641972c55c1268cb883ce8fbb45e`, W08-C33
  `a3bdbcd5fe458fc942af97a06fa0fc2703f0fd1d` commit’leri, Tur 4 başlangıç
  HEAD’i `1c6c4b4afb039d10272de84a0a03140a56966368` üzerinde alındı.
- 24.2, 25.1, 25.2 ve 26.1 için beşer seçili Fluent TUI bölümü, migration ve
  release notes sayfaları; PyFluent API/uyumluluk/TUI wrapper sayfaları doğrudan
  açıldı. `official-source-diff.json` 48 HTTP kanıt kaydı taşır: 41 sayfa 200,
  yedi hatalı veya erişilemeyen aday 404; hiçbirinde yönlendirme/sign-in yok.
  Tam TUI imza paydası iddia edilmez.
- Seçili TUI başlık sayıları 24.2’de 1.340, 25.1’de 1.277, 25.2’de 1.319,
  26.1’de 1.344. Adjacent sürümlerde sırasıyla +17/−80, +49/−7 ve +27/−2
  seçili yol farkı bulundu. Migration sayfalarında 94 seçili New/Deleted/Changed
  kayıt işlendi; sekiz `introduced`/`removed` sınırı katalog ve linter testine
  alındı. Prompt/default/imza eklenmedi.
- PyFluent API enum eşleşmeleri: `v242`=24.2.0, `v251`=25.1.0,
  `v252`=25.2.0, `v261`=26.1.0. Stable PyFluent dokümanı 0.45.0; bu bir paket
  sürümüdür ve Fluent target sürümüne bire bir eşleme olarak kullanılmadı.
  Generated Python TUI wrapper’ları native TUI imzası sayılmadı.
- Native Windows `.venv` tam suite 304, W08/linter hedefli suite 63 test geçti;
  Ruff geçti. 187 Python dosyasından hiçbiri 450 satırı aşmıyor (en uzun 402).
  Offline wheel, izole kurulum, 128 paket dosyası için kaynak/wheel/kurulum hash
  eşleşmesi, Plugin API 2 export, 38 manifest dosyası ve plugin yükleme geçti.
- W17 coverage r25 adayı ile mevcut r24 ve `unresolved.jsonl` byte-identical;
  W17/W06 çıktılarını güncellemek gerekmedi. W06 index v29 226 packet kaldı.
  W20 bağımsız audit ve SHA-256 manifesti `reports/command-builder/W20/AUDIT-20261221-r19.md`
  ve `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round4\SHA256SUMS.txt` içinde.
- W08 `PARTIAL`; W06–W17 ve W20 `PARTIAL`; W18 paketleme sözleşmesinde `PASS`;
  W19 `BLOCKED`; gerçek ANSYS `NOT_RUN`. Push, PR, merge, release/tag,
  cluster, SSH veya lisans işlemi yapılmadı.

## Güncel durum · 2026-12-21 Tur 5 W09–W12 çoklu sürüm/API

- Tur 5 başlangıç HEAD'i `7453a0a9150f8b31c05d49253d4df27d93b1fe90`, dal
  `codex/ansys-command-builder-waves`; başlangıç çalışma ağacı temizdi.
  Dört çocuk ayrı yerel commit aldı: W09-C24
  `f6eca749659ec89da5e1186ba1d84ecaefa74ffa`, W10-C25
  `3bdb82118560842bc2a1d8a838e7c77d40082edc`, W11-C26
  `5dd3cd33b261d394d8da8381ac0caf207ca6726a`, W12-C27
  `da3ba898faa90865130f3ad56f16d366dba40802`.
- W09 MAPDL Command Reference TOC'ları 24.2/25.1/25.2/26.1 için HTTP 200
  verdi. Sözlük paydaları 1.366/1.368/1.370/1.371; komut imzası veya varsayılan
  farkı çıkarılmadı. PyMAPDL stable docs 0.74 ve PyPI paketi 0.74.1; tam MAPDL
  release eşleme tablosu bulunmadı.
- W10 için 16 ürün/sürüm kılavuz adayı login/401 veya 404 verdi; native guide
  erişimi `BLOCKED`. PyMechanical 0.13.5, PyAnsys Geometry 0.18.5 ve PyWorkbench
  0.15.0 resmî paket/dokümanları açıldı. Geometry tablosundaki Discovery ve
  SpaceClaim hücreleri boş; DesignModeler API'si yok diye bir iddia kurulmadı.
- W11 için CFX/CFD-Post/ICEM/TurboGrid 16 ürün/sürüm satırında seçili sürüm
  eşleşen kılavuzlar açıldı. PyCFX `0.6.0` için açık floor CFX 25.2 SP3+;
  PyTurboGrid `0.9.7` için genel eşleme TurboGrid 2023 R2+. Release-note
  farklılıkları GUI/ürün kapsamıyla sınırlı, CCL imza farkı değil.
- W12 için AEDT/AQWA/Motion/System Coupling 16 ürün/sürüm satırı kaydedildi.
  PyAEDT 1.12.0 tablosu AEDT 24.2/25.1 gRPC satırlarını listeliyor; 25.2
  PyEDB gRPC kapsamı, 26.1 genel kurulum/sürüm bağlamı ayrı kaydedildi.
  PySystemCoupling 0.13.1 dokümanı System Coupling 2023 R1+, API referansında
  2026 R1 ve 24R2 SP5/25R1 SP4/25R2 SP3 launch eşiklerini veriyor. AQWA ve
  Motion API paketleri aranan kaynaklarda doğrulanmadı.
- W17 `unresolved.jsonl` SHA-256
  `b5d67202c1ac8db2f62b246c6fc2d31eee4219d109e3a1ad1681c3c4cf40bcb5`, coverage
  r24 SHA-256 `6c23118d0f322e61542cbae2050aa10888915b220041d1413f4be8d254b3ff95`;
  ikisi de başlangıç Git blob'larıyla byte-identical kaldı.
- Son native Windows `.venv` tam suite 313, W09–W12 hedefli suite 9 test
  geçti. Ruff ve `git diff --check` geçti; 191 izlenen first-party Python
  dosyasının hiçbiri 450 satırı aşmıyor. Sistem Python 3.12.4 ile `--no-index`
  wheel build ve izole kurulum geçti. Wheel'deki 128 paket dosyası kaynak ve
  izole kurulumla aynı hash'e sahip. Plugin API 2
  `org.hpcclient.ansyslint` export manifestindeki 38 dosyanın hash'i doğrulandı.
- Log ve tutulan HTTP/PDF/wheel/plugin kanıt hash'leri
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round5\SHA256SUMS.txt`;
  bağımsız ikinci geçiş `reports/command-builder/W20/AUDIT-20261221-r20.md`.
  W09–W12 ürün komut kapsamı `PARTIAL`; W17 ve W20 `PARTIAL`; W18 paketleme
  sözleşmesi `PASS`; W19 `BLOCKED`, gerçek ANSYS `NOT_RUN`. Push, PR, merge,
  release/tag, cluster, SSH veya lisans işlemi yapılmadı.

## Güncel durum · 2026-12-21 Tur 6

- Tur başlangıç HEAD'i `6118c6ff26c8a1743177df497453700e521517ce`, dal
  `codex/ansys-command-builder-waves`; depo ve çalışma ağacı doğru yerde temizdi.
  W04-C28 `9de5fd9a3593f56ab20ed581d14d8f886ad4588b`, W05-C29
  `3b4960d7b3e823268b0fe97dae4a38e8b02c2325` ve W16-C30
  `3931c98b0b2a8602ee31dd7822aab7c0187c195d` ayrı yerel commit aldı.
- W04 `PASS`: paketli katalogdaki 7.128 kaydın 81'i kaynak kanıtlı tam imza;
  46'sı belgelenmiş varsayılanlarıyla render ediliyor. Tam çıktı, provenance ve
  kaynak kimlikleri golden testte; unresolved kayıtlar engelleniyor.
- W05 `PASS`: native Windows wxPython kabulinde 46 gerçek komut hem Insert
  Command hem Insert with Edit yolundan geçti. Canlı önizleme, geçersiz MAPDL
  girdisi, tek Undo, AQWA/ICEM/Fluent örnekleri ve unresolved taslak yorumu testli.
- W16 `PARTIAL`: EN/TR key eşitliği, boş çeviri yokluğu ve literal GUI anahtar
  kapsamı doğrulandı; üç eksik UI anahtarı iki locale'a eklendi. Native wx odak
  geçişi ve klavye olayı testi geçti. DPI ve ekran okuyucu manuel kapısı açık.
- Tam native Windows `.venv` suite 324 geçti. Ruff geçti. 192 izlenen Python
  dosyasından hiçbiri 450 satırı aşmadı (en uzun 448). `git diff --check` geçti.
  Loglar ve paket kanıtları `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round6\`
  altında; `SHA256SUMS.txt` içerik özetlerini listeliyor.
- Sistem Python 3.12.4 ile `--no-index` wheel üretildi ve ayrı venv'e
  `--no-index --no-deps` ile kuruldu. 128 paket dosyası kaynak/wheel/kurulum
  arasında eşleşti. Kurulu wheel 7.128 kayıt ve 32 iş akışı yükledi. Plugin API 2
  `org.hpcclient.ansyslint` export'unda 38/38 dosya hash'i eşleşti.
- Diğer wave durumları tablodaki gibidir: W00 ve W06–W17 `PARTIAL`, W01–W05
  `PASS`, W18 uygulanan paketleme sözleşmesi kapsamında `PASS`, W19 `BLOCKED`,
  W20 `PARTIAL`. Gerçek ANSYS `NOT_RUN`; W10 yerel kılavuz erişimi ve ürün
  envanteri/tam imza/kaynak hakları eksikleri sürüyor. Push, PR, merge,
  release/tag, cluster, SSH veya lisans işlemi yapılmadı. Ayrıntı:
  `reports/command-builder/W20/AUDIT-20261221-r21.md`.

## Güncel durum · 2026-12-21 Tur 7 Fluent 25.2 TUI paydası

- Tur 7 başlangıç HEAD'i `24b7236dbaac502dd227922414ce0cca025dd30`; dal
  `codex/ansys-command-builder-waves`, başlangıç ağacı temizdi. W06-C32
  `b2854313702a7783c22ee8c6a6b4c00576df3b4a`, W07-C18
  `ee6913b7f31478b34f9503c49b0b907564505b70`, W17-C33
  `68fc30016dbbb8ce3a82ae51d02f1de109cbcd31` ve W07 regression follow-up
  `b058ff4606512a6fd4706a9e8472c0d24ac211f0` ayrı yerel commit aldı.
- Fluent 25.2 `flu_tcl.html` ve 64 Meshing/Solution bölüm URL'si doğrudan HTTP
  ile doğrulandı: 64/64 HTTP 200, yönlendirme/login formu yok. 37 TUI sayfası
  4.783 benzersiz resmi yol verdi: 1.033 yalnız Meshing, 3.412 yalnız Solution,
  338 iki modda ortak. Final Fluent kataloğu 4.948 kayıt: 165 indeks dışı yol
  `mode_scope: unknown`; resmi paydada eksik yol yok. İmza uydurulmadı; 66 yeni
  Solution yolu `parameter_status: unknown` kaldı.
- W17 r25: 7.194 kayıt, 14 scope, 5.741 documented, 81 tam imza, 46
  default-renderable, 4 inline örnek, 10 action subset ve 6.466 unresolved ID.
  Fluent mod dağılımı `all` 338, `meshing` 1.033, `solution` 3.412,
  `unknown` 165. Coverage r25 SHA-256
  `b9a3e0b42b3c8233afc0e2b45e30702e2301a99347e49afb8977c0a639ffe5be`;
  unresolved SHA-256
  `0de13ae854e9611418c4b206b0d1fc6a988e0bcffe9097799919f7c31b6541ad`.
- W06/W07/W17/Fluent birleşik hedefli suite 32 geçti; tam native Windows
  `.venv` suite 327 geçti; Ruff ve `git diff --check` geçti. 192 izlenen Python
  dosyasının en uzunu 448 satır. Sistem Python 3.12.4 ile `--no-index` wheel
  üretimi, izole kurulum, 128 paket dosyası kaynak/wheel/kurulum hash eşleşmesi
  ve API 2 `org.hpcclient.ansyslint` export'unda 38/38 dosya doğrulandı.
- Luna'nın bağımsız ikinci geçişi resmi path sayımı ve W17 sonuçlarında maddi
  hata bulmadı. 64 HTTP kaydını veya committed r25 yeniden üretimini test eden
  otomatik guard bulunmaması düşük önem notudur. Tur 7 log, HTTP, wheel ve plugin
  kanıt SHA-256 listesi
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round7\SHA256SUMS.txt`.
- W00 ve W06–W17 `PARTIAL`; W01–W05 `PASS`; W18 yalnız uygulanmış paketleme
  sözleşmesi kapsamında `PASS`; W19 `BLOCKED`; gerçek ANSYS `NOT_RUN`; W20
  `PARTIAL`. Kaynak kullanım hakları ve tam imza kapsamı açık. Push, PR, merge,
  release/tag, cluster, SSH, lisans değişikliği veya gerçek ANSYS çalıştırması
  yok. Ayrıntı: `reports/command-builder/W20/AUDIT-20261221-r22.md`.

## Güncel durum · 2026-12-21 Tur 8 — MAPDL imzaları, workflow ve linter

- Tur 8 başlangıç HEAD'i `6ece6ad1573bb04aa679f36beacf8a803fcda116`; dal
  `codex/ansys-command-builder-waves`, başlangıç çalışma ağacı temizdi. W04-C34,
  W09-C34, W13-C20, W15-C03, W17-C35, W04-C35, W05-C35, W09-C35 ve W17-C36
  ayrı yerel commit'ler olarak alındı.
- W09-C34, MAPDL 25.2 resmi komut sayfalarından 16 tam imza ekledi:
  `/CLEAR`, `/TITLE`, `/UNITS`, `AUTOTS`, `KBC`, `TIME`, `DELTIM`, `NSUBST`,
  `EPLOT`, `NPLOT`, `SAVE`, `RESUME`, `AMESH`, `VMESH`, `LMESH`, `NUMCMP`.
  Her sayfa doğrudan HTTP 200 verdi; cevap gövdesi SHA-256 ve alan kanıtları
  overlay'de kayıtlı. MAPDL tam imza sayısı 27'den 43'e çıktı. Yalnız açıkça
  belirtilen varsayılanlar literal tutuldu; SAVE/RESUME serializer sınırı
  nedeniyle imzalı ama render edilemez.
- W13-C20, 16 komutu kaynaklı build/solve aşamalarına ve SAVE/RESUME'yi veritabanı
  işlemleri workflow'una bağladı. W15-C03, geçerli/geçersiz belgeli literalleri
  ve sembolik atlamayı test etti. W04/W05 testleri güncel 97 tam imza ve 51
  varsayılanla render edilebilir komut kapsamına göre yenilendi.
- W17 r26: 7.194 kayıt / 14 kapsam, 5.752 belgeli kayıt, 97 tam imza, 51
  default-renderable, 4 inline örnek, 10 action subset ve 6.450 unresolved.
  İki üretim coverage ve unresolved SHA-256'larını aynı verdi. Pack kaynakları,
  yorumlu veriler ve manifest LF/hash denetiminden geçti.
- Hedefli W04/W05/W09/W13/W15/W17 suite 76; tam native Windows `.venv` suite
  335 test geçti. Ruff ve 450 satır sınırı geçti (181 first-party dosyada en
  yüksek 448 satır; 12 test fixture hariç). Sistem Python 3.12.4 ile `--no-index`
  wheel ve izole kurulum geçti; 128 paket dosyası eşleşti. Kurulu paket 7.194
  komut ve 33 workflow açtı; API 2 `org.hpcclient.ansyslint` plugin'inde 38/38
  dosya hash'i eşleşti.
- W04/W05 uygulanan kabul kapsamı `PASS`; W09/W13/W15/W17 ve W20 `PARTIAL`.
  W18 uygulanan paketleme sözleşmesinde `PASS`; W19 `BLOCKED`, gerçek ANSYS
  `NOT_RUN`. Kaynak hakları, genel imza kapsamı ve runtime kabulü açık. Log ve
  wheel/plugin/HTTP kanıt hash'leri
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round8\SHA256SUMS.txt`;
  ikinci geçiş `reports/command-builder/W20/AUDIT-20261221-r23.md`.

## Güncel durum · 2026-12-21 Tur 9 — MAPDL dosya alanları ve browser kabulü

- Tur 9 başlangıç HEAD'i `63266304cd2394304845cc028bde404240376bd3`;
  depo kökü `D:\Projeler\ansys-journal-studio-app`, dal
  `codex/ansys-command-builder-waves`, başlangıç çalışma ağacı temizdi.
  W04-C37 `29c2b0659b24eb8ed60f925ac339012b64f785e8`, W05-C38
  `628e239e4fd6ea3f55484a1c08db72fdff896e90`, W14-C39
  `55235ae3758662526a5f17f14f6bc5f9ce847157`, W17-C40
  `fb7a4ac3cc145db15b2a11b648f8ceb1b0a20629`, W04-C41
  `d154a7664427169d34934257bb5f8fa1d3e9c652` और W04-C42
  `850332a0c69afdc100924cc9fdf7d6dea1efd51b` ayrı yerel commit aldı.
- W04 yalnız kanıtlı `SAVE`/`RESUME` `Fname` ve `Ext` alanlarını seri hale
  getiriyor. 248/8 karakter limitleri uygulanıyor; belirsiz delimiter, quote,
  kontrol, wildcard ve non-ASCII girdiler fail-closed. Golden render ve negatif
  matris geçti. W04 `PASS`; W05 native wx ekleme, preview ve tek Undo ile
  `PASS`. Hedefli testler sırasıyla 69 ve 22 geçti.
- W14 native wx kabulinde Fluent'in 4.783 resmi yolu mod filtreleriyle
  doğrulandı (1.033 Meshing-only, 3.412 Solution-only, 338 shared). Workflow
  görünümü MAPDL `SAVE`/`RESUME` database ve build/solve akışlarını İngilizce
  ve Türkçe gösteriyor. Tree ve A–Z 7.194 kayıt ve kalıcı görünüm tercihiyle
  test edildi; W14 hedefli suite 17 geçti. Ürün kapsamı ve erişilebilirlik
  tamamlanmadığı için W14 `PARTIAL`.
- W17 r27: 7.194 kayıt, 5.752 belgeli kayıt, 97 tam imza, 51 varsayılanla
  render edilebilir kayıt, 4 inline örnek, 10 belgelenmiş eylem alt kümesi,
  6.450 unresolved ID ve 14 scope. Coverage r27 r26 ile byte-identical;
  `unresolved.jsonl` 6.450 satır, yalnız LF. Deterministik regresyon 5 geçti;
  W17 `PARTIAL`.
- Tam native Windows `.venv` suite 407 test geçti. Ruff geçti. 194 Python
  dosyasında üst sınır 450 satır kontrolü geçti (maksimum 448; 450 üstü yok).
  Sistem Python 3.12.4 `--no-index` wheel build ve izole kurulum geçti. 128
  paket dosyası kaynak/wheel/kurulum arasında eşleşti; API 2
  `org.hpcclient.ansyslint` plugin export'unda 38 dosya hash'i doğrulandı.
  Wheel SHA-256 `988f07e49dfdc669025a42ac13dd25f37ee8e0bd225380aae35de7f7a906e1a0`.
- W18 uygulanan paketleme sözleşmesinde `PASS`; W19 `BLOCKED`, gerçek ANSYS
  `NOT_RUN`; W20 `PARTIAL`. Tam ürün imza kapsamı ve kaynak dağıtım hakları
  açık. Luna'nın ikinci geçişi aynı ajan tarafından yapıldı; ayrı reviewer
  değildi. Log ve artifact hash manifesti
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261221\round9\SHA256SUMS.txt`;
  ayrıntı `reports/command-builder/W20/AUDIT-20261221-r24.md`.
  Push, PR, merge, release, tag, cluster, SSH, lisans işlemi veya gerçek ANSYS
  çalıştırması yapılmadı.

## Güncel durum · 2026-12-22 Tur 10 — MAPDL tam imzaları, workflows ve linter

- Tur 10, `230b9feb3b0a6653ecf6eb66938cb89d7109842c` temiz HEAD'inden
  `codex/ansys-command-builder-waves` dalında başladı. W09
  `17cb483e223256239bbf7a0ca72b213437864482`, W13
  `f7a98a555d5e78ae6d221ab981b208688ba52abe`, W15
  `9b1113922a3b916e4687e24115b7a526b75d3ec5`, W17
  `987992161d2c6ac411ae6ff46ba37dc893073903`, W09 test güncellemeleri
  `60202baba18b0e3837a66512a13e45fef1231c1f`, W14 beklenti düzeltmesi
  `f784f2d84cd7eff0c6d259af18a412528076d8c4`, W17 r28 yenilemesi
  `b6057a41472141b892a19c45dc34447aef5b2126` ve W09 curated-set düzeltmesi
  `9995fc0fba9c946575859373e1880a71b4d92e3d` ayrı yerel commit aldı.
- W09, MAPDL 25.2 için 35 tam imza ekledi: `ANTYPE`, `OUTRES`, `NSEL`,
  `ESEL`, `KSEL`, `LSEL`, `ASEL`, `VSEL`, `MODOPT`, `MXPAND`, `SET`,
  `PLNSOL`, `PRNSOL`, `PLESOL`, `CNVTOL`, `NROPT`, `LNSRCH`, `PRED`, `TIMINT`,
  `TRNOPT`, `HROPT`, `HARFRQ`, `ACEL`, `OMEGA`, `SF`, `SFA`, `SFE`, `DK`,
  `DL`, `DA`, `FK`, `LSCLEAR`, `LSWRITE`, `LSSOLVE` ve `WPCSYS`. 35 doğrudan
  25.2 sayfasının HTTP 200, release işareti, kesin URL ve gövde SHA-256'sı
  doğrulandı. `SOLCONTROL` 404 döndüğü için eklenmedi. `reviewed.json` LF-only
  ve manifest hash'i eşleşiyor. MAPDL tam imza sayısı 43'ten 78'e çıktı.
- W13 yapısal statik, modal, harmonik, geçici, seçim, POST1 ve working-plane
  için yedi kaynaklı EN/TR workflow ekledi; MAPDL toplamı 11 workflow oldu.
  W15 `NLGEOM` ve `MSHKEY` choice alan kanıtlarını ve `NLGEOM`, `MSHKEY`,
  `LNSRCH`, `PRED`, `TIMINT` literal lint kapsamını ekledi.
- W17 r28: 7.194 kayıt / 14 scope, 5.769 belgeli kayıt, 132 tam imza, 53
  varsayılanla render edilebilir imza, 4 inline örnek, 10 action subset ve
  6.415 unresolved ID. Coverage SHA-256
  `47c48036cbbb61d1a935dcea54400e595736e43f83d52ee98007026cd529eaf4`;
  `unresolved.jsonl` SHA-256
  `23a55465ecc02c5ae0701bbd4e67cf0a2205dbb1c833342fb437ff90b6e63d6f`.
  Determinizm testi 5 geçti.
- Hedefli W04/W05/W09/W13/W14/W15/W17 suite, W09 schema testi dahil 199;
  tam native Windows `.venv` suite 411 test geçti. Ruff geçti. 194 izlenen Python dosyasında en uzun
  dosya 448 satır; 450 üstü yok. Sistem Python 3.12.4 `--no-index` wheel,
  izole kurulum ve 128 kaynak/wheel/kurulu dosya hash kontrolü geçti. API 2
  `org.hpcclient.ansyslint` plugin export'unda 38/38 dosya hash'i eşleşti.
  Wheel SHA-256 `1c2d8fdade811bf09539c92a3d0fb7a0de9d46da67bca5990a2078a667b88ecc`.
- W04/W05 uygulanan renderer ve native insertion kapsamında `PASS`; W09/W13/
  W14/W15/W17 ve W20 `PARTIAL`; W18 uygulanan paketleme sözleşmesinde `PASS`;
  W19 `BLOCKED`; gerçek ANSYS `NOT_RUN`. Luna'nın ikinci geçişi aynı ajan
  tarafından yapıldı; bağımsız reviewer değildi. Log ve artifact SHA listesi
  `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261222\round10\SHA256SUMS.txt`;
  ayrıntı `reports/command-builder/W20/AUDIT-20261222-r25.md`. Push, PR,
  merge, release, tag, cluster, SSH, lisans veya ANSYS çalıştırması yapılmadı.

## Güncel durum · 2026-12-22 Tur 11 — Fluent/ICEM, AEDT, CFD-Post ve r29

- Tur 11 başlangıç HEAD'i `8461537c8c57e6363ccd2ebf1eb51f54e7c32821`; dal
  `codex/ansys-command-builder-waves`. W11 ICEM `7d2517e8bac13c3e55e5d0368e1c38f224a1c68e`,
  W06/W07 Fluent `4c35a0e9332a772a48c88676e9d12c2529e85220`, W11 CFD-Post/Turbo
  Post `ee901202a8def41ad4f2361dabdcb732e29f42d6`, W12/W14 AEDT
  `d163761b9aaae03624b37fd6626fdcd1bf176f83`, W13 System Coupling provenance
  `18b4a1e913424916f253b422cf771d174e0a0b30`, W17 r29
  `1c86439f904c5aae9dd74b962664c0faf4f3c78a` ve W11 test beklentisi
  `24ef552ce68df7698bf9e31da0af87856e555115` ayrı yerel commit'lerdir.
- Doğrudan HTTP 200 ile incelenen 35 kaynak satırından tam ve kanıtlı 25 imza
  eklendi: Fluent 5, ICEM 10, CFD-Post 4 ve AEDT 6. AQWA/TurboGrid/System
  Coupling için tam alan kanıtı bulunmayan komut adayları yükseltilmedi; AQWA
  MATE kardinalitesi belirsiz kaldı.
  AEDT HFSS excitation-port properties EN/TR workflow'u eklendi; mevcut System
  Coupling Forte/Fluent workflow'unun doğrudan kaynak provenansı yenilendi.
- W17 r29: 7.211 kayıt / 16 scope, 5.786 belgeli kayıt, 157 tam imza, 63
  varsayılanla render edilebilir imza, 4 inline örnek, 10 action subset,
  6.407 unresolved ve 0 runtime kaydı. Coverage SHA-256
  `b84adb7e06656d463f491d1affaf1954ed654ab8818f1ee1619724b73e00d417`;
  LF-only `unresolved.jsonl` SHA-256
  `f9144db13ba2d4887d57af0e5daffdb7cd4fa5c4943ff3752c8d3205624f3ca2`.
- W04/W05/W06/W07/W11/W12/W13/W14/W17 hedefli suite 182; System Coupling
  workflow testi 6; CFD workflow-reference testi 4 geçti. Son native Windows
  `.venv` suite 414 test geçti (`pytest-xdist` yoktu; seri çalıştı). Ruff ve `git diff --check` geçti. 194 izlenen
  Python dosyasındaki maksimum 448 satırdır; 450 üstü yok.
- Sistem Python 3.12.4 ile `--no-index` wheel build ve izole kurulum geçti.
  128 paket dosyası kaynak/wheel/kurulum arasında hash doğrulamasından geçti;
  API 2 `org.hpcclient.ansyslint` plugin export'unda 38/38 hash doğrulandı.
  Wheel SHA-256 `df4acd66c6e579e2f8faab8b1d3ae587a592e695d982cfe7cc3deeb4739150b5`;
  plugin manifest SHA-256 `0e66e42407d91b0ddda7e0239515128c5bd73955d9f58185892af0cb8a1cc556`.
- Luna bağımsız ikinci geçişi `BLOCKED`: kanonik bootstrap, denetim becerisinin
  zorunlu tuttuğu `.opencode/protocol/WAVE_PROJECT_PROFILE.json` dosyasını
  bulamadı; profil uydurulmadı ve audit PASS iddia edilmedi. Codegraph kontrolü
  da merkezi lock dosyasında erişim reddi nedeniyle `BLOCKED` kaldı. W04/W05
  uygulanan kabul kapsamında `PASS`; W06/W07/W11/W12/W13/W14/W17/W20 `PARTIAL`;
  W18 paketleme kapsamında `PASS`; W19 `BLOCKED`; gerçek ANSYS `NOT_RUN`.
  Gerçek ANSYS, cluster, SSH, lisans, push, PR, merge, release veya tag yok.
  Ayrıntı `reports/command-builder/W20/AUDIT-20261222-r26.md`; log ve artifact
  hash listesi `D:\Projeler\.tmp\ansys-journal-studio\command-builder\20261222\round11\SHA256SUMS.txt`.
