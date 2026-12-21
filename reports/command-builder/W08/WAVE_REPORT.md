# W08 — Fluent sürüm farkları ve PyFluent API eşlemesi

**Durum: PARTIAL.** W08’in doğrulanmış sürüm/API dilimleri tamamlandı; Fluent
TUI’nin tüm menüleri ve komut imzaları kapsanmadığı için wave’in genel durumu
PARTIAL kalır.

## Kaynak ve kapsam

`official-source-diff.json`, 24.2, 25.1, 25.2 ve 26.1 için resmi Text Command
List dizinini, Meshing `file/` ve `mesh/`, Solution `file/`, `mesh/` ve
`solve/` bölümlerini, Fluent Migration Manual TUI değişiklik sayfalarını ve
Fluent release notes sayfalarını karşılaştırır. Seçilen bütün Ansys sayfaları
HTTP 200, doğrudan URL ve giriş formu olmadan açıldı. Raporda istek URL’si,
yönlendirme durumu, son URL, başlık, yanıt gövdesi SHA-256 değeri, normalize
edilmiş başlık hash’i ve sürümler arası yol/açıklama farkları vardır.

| Fluent | Seçili başlık sayısı | Meshing file/mesh | Solution file/mesh/solve | Migration: New / Deleted / Changed | Önceki sürüme göre yol farkı |
| --- | ---: | ---: | ---: | ---: | --- |
| 24.2 | 1.340 | 74 / 443 | 204 / 119 / 500 | 10 / 2 / 7 | İlk karşılaştırma sürümü |
| 25.1 | 1.277 | 74 / 365 | 204 / 119 / 515 | 12 / 1 / 4 | +17 / −80; 15 açıklama değişikliği |
| 25.2 | 1.319 | 74 / 372 | 214 / 137 / 522 | 19 / 10 / 5 | +49 / −7; 31 açıklama değişikliği |
| 26.1 | 1.344 | 74 / 376 | 215 / 137 / 542 | 22 / 1 / 1 | +27 / −2; 7 açıklama değişikliği |

Bu paydalar yalnızca beş seçilmiş bölümün HTML başlıklarını sayar; tam Fluent
TUI veya komut-imza paydası değildir. Migration sayımında Meshing/Solution
başlıkları altındaki `file/`, `mesh/` ve `solve/` kökleri raporlanır.

Migration kayıtlarının kaynakta doğrulanmış örnekleri şunlardır:

- 24.2: `mesh-coarsening-exponent` silindi ve `volume-transition-exponent`
  eklendi; migration metni yenisini açıkça eskisinin yerine gösterir.
- 25.1: `feature-angle-refinement` silindi; açı inceltme yolu
  `add-surface-sizing` komutuna taşındı. `smooth-mesh-coarsening?` eklendi.
- 25.2: `file/read-case-settings` silindi ve `file/read-case-lightweight`
  eklendi.
- 26.1: `solve/animate/playback/stored-view?` silindi ve `view-mode` eklendi.

Bu sekiz kayıt için linter sürüm-uygunluğu ve kaynağa göre replacement
mesajları üretir. Herhangi bir prompt sırası, parametre varsayılanı veya tam
TUI imzası eklenmedi. PyFluent’un stable API reference sayfaları Python
wrapper’larını gösterir; bunlar native TUI prompt imzası yerine kullanılmadı.

## PyFluent API sürüm eşlemesi

| Fluent | Resmi PyFluent enum üyesi | Enum değeri |
| --- | --- | --- |
| 24.2 | `FluentVersion.v242` | `24.2.0` |
| 25.1 | `FluentVersion.v251` | `25.1.0` |
| 25.2 | `FluentVersion.v252` | `25.2.0` |
| 26.1 | `FluentVersion.v261` | `26.1.0` |

Stable PyFluent doküman başlığı 0.45.0 diyor; mevcut API referansı ayrıca
Fluent 2027 R1’e karşılık geldiğini söylüyor. PyFluent paket sürümü ile
`FluentVersion` target sürümü farklı numaralandırmalardır. Resmi sayfalarda bu
paket numarasını bu dört Fluent sürümünden biriyle bire bir eşleyen bir tablo
bulunmadı. Resmi uyumluluk sayfası genel destek kuralını ve 2024 R2 öncesi
sürümler için 0.37 sınırını açıklar.

Doğrudan kontrol edilen PyFluent `/version/25.2/`, hatalı `api/utils` enum yolu
ve `api/session.html` adayları 404’tür. Her sürüm için `flu_rn/flu_rn.html`
adayları da 404’tür; Fluent release notes içeriği doğrulanmış
`flu_mig/fluent_releasenotes.html` adresindedir. Bu erişilemeyen URL’ler
`official-source-diff.json` içinde açıkça listelidir.

## Uygulama ve doğrulama

- `fluent_versions.json` dört Fluent target’ını PyFluent `FluentVersion`
  enumlarıyla resmi API kaynağına bağlar.
- `fluent_tui.json` yalnız kaynakta kesinleşmiş New/Deleted sürüm sınırlarını
  tutar. Linter uyarı/hatası, ilgili sürümün migration sayfasına bağlanır.
- `fluent_availability.py` sürüm uygunluğu işini parser akışından ayırır.
- W08 hedefli testler ve linter regresyonları: **63 passed**.
- W17 coverage r24 ve `unresolved.jsonl` değiştirilmedi: Fluent command pack
  kayıtları değişmedi. W06 index v29 da değişmedi: yeni reviewed command-ID
  batch’i yok. W08 source/API raporu bu iki paketin paydasını değiştirmez.
- Tam native Windows test, Ruff, satır sınırı, offline wheel/izole kurulum ve
  Plugin API 2 doğrulamaları W20 r19 final auditinde raporlanmıştır. Tam suite
  304 test, hedefli Fluent/linter testleri 63 test geçti; Ruff geçti. 187
  izlenen Python dosyasının en uzunu 402 satır; 450 satırı aşan dosya yok.
- Offline wheel `ansys_journal_studio-0.2.0-py3-none-any.whl` üretildi; kaynak,
  wheel ve izole kurulumda 128 paket dosyasının hash’leri eşleşti. API 2 plugin
  payload’ı 38 dosya ile üretildi, tüm manifest hash’leri doğrulandı ve payload
  yüklendi.

## Child commit’leri

- W08-C32 — `6a23abe1fff1641972c55c1268cb883ce8fbb45e`: official Fluent source
  checks and PyFluent version mapping.
- W08-C33 — `a3bdbcd5fe458fc942af97a06fa0fc2703f0fd1d`: version-specific command
  availability, source links, and regression tests.

Push, PR veya merge yapılmadı. Gerçek ANSYS çalıştırması **NOT_RUN**; W19
**BLOCKED** kalır. Ayrıntılı ikinci geçiş ve log hash manifesti W20 r19
auditindedir.
