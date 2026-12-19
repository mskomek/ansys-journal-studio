# Wave durum defteri

Başlangıç: paket oluşturuldu; kod/araştırma/test uygulanmadı. Luna her wave sonrası durum, commit SHA ve rapor yolu ekleyecek. Bu tablo plan durumudur, repo test sonucu değildir.

| Wave | Görev | Başlangıç bağımlılığı | Durum |
|---|---|---|---|
| W00 | Baseline, kapsam ve araç hazırlığı | Yok | PARTIAL |
| W01 | New Document ve güvenli belge yaşam döngüsü | W00 yerel baseline | PASS |
| W02 | Command Browser context menu ve tree state | W00 | PASS |
| W03 | Registry v2 şeması ve migration | W00 | PASS |
| W04 | Parametre, prompt ve journal render motoru | W03 | PARTIAL |
| W05 | Insert Command ve Insert with Edit GUI | W01,W02,W03,W04 | PARTIAL |
| W06 | Fluent Meshing 25.2 tam envanter ve parametre araştırması | W03,W04; GUI W05 ile entegrasyon | BLOCKED |
| W07 | Fluent Solution 25.2 tam envanter ve parametre araştırması | W03,W04 | BLOCKED |
| W08 | Fluent sürüm farkları 24.2, 25.1, 25.2, 26.1 | W06,W07 | PARTIAL |
| W09 | MAPDL / APDL komut kütüphanesi | W03,W04 | PARTIAL |
| W10 | Mechanical, Workbench, SpaceClaim/Discovery, DesignModeler | W03,W04 | BLOCKED |
| W11 | CFX, CFD-Post, ICEM CFD, TurboGrid | W03,W04 | BLOCKED |
| W12 | AEDT, AQWA, Motion, System Coupling ve kapsam kapanışı | W03,W04 | BLOCKED |
| W13 | İş akışı ontolojisi ve sıralama veri motoru | W03,W06–W12 araştırma çıktıları; partial data ile geliştirilebilir | PARTIAL |
| W14 | Workflow / Command Tree / A–Z ve filtre arayüzü | W02,W05,W13 | PARTIAL |
| W15 | Journal bağımlılık ve parametre linter entegrasyonu | W04,W13 | PARTIAL |
| W16 | Büyük katalog performansı, erişilebilirlik, i18n ve offline | W05,W14 | PARTIAL |
| W17 | Registry kalite kapısı, kaynak lisansı ve kapsam denetimi | W06–W16 | PARTIAL |
| W18 | Paketleme, CLI ve HPC Client GUI plugin sözleşmesi | W03–W17 implemented subset | PASS |
| W19 | Gerçek ANSYS lokal doğrulama ve uçtan uca senaryolar | W05,W06–W18 relevant scope | BLOCKED |
| W20 | Luna bağımsız final audit, düzeltmeler ve teslim | W00–W19; blockers allowed for reporting not GO | PARTIAL |

## Son durum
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
