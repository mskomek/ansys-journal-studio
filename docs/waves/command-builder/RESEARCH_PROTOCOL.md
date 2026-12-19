# OpenCode HY4 Flash — yalnız internet araştırması

## Görev ayrımı
Luna araştırma sorusunu ve public kaynak listesini hazırlar, HY4 Flash internetten araştırır, Luna doğrudan kaynakları kontrol eder, normalleştirir, registry/data/code/test ve git işlemlerini gerçekleştirir. HY4 yalnız araştırma çıktısı üretir; repo dosyalarını düzenlemez, çalıştırmaz, git kullanmaz, audit yapmaz. Özel repo, yerel dosya, lisans anahtarı, kişisel veri veya credential dış modele aktarılmaz. Public komut yolları ve açık resmî kaynaklar yeterli.

## Yerel kurulum doğrulaması
- `opencode --version`, `opencode --help`, `opencode run --help` (ve destekleniyorsa `opencode models` / model listesi) ile kurulu sürümü/argümanları doğrula. Model listesinden HY4 Flash'ın tam `provider/model` ID'sini seç; Models.dev OpenCode için `hy4-flash-free` listeler ancak yerelde doğrulamadan sabit ID kullanma. Çıktıda seçili model/provider kanıtı kaydet. Ücretli sağlayıcıya sessiz geçiş yok; erişilemiyorsa BLOCKED.
- Websearch/webfetch yetkileri ve sağlayıcı gerçekten aktif mi, kamuya açık bir resmî ANSYS sayfasıyla probe et. Yalnız model hafızası web araştırması değildir. OpenCode v1/v2 izin syntax'ı farklı; `opencode.ai/docs/permissions/` ve yerel help/şemayı kontrol et. Ayrı, repo dışı temiz research sandbox ve mümkünse private server/standalone kullan; repo path'i, shell, edit, write, patch, external dirs, subagents ve gereksiz MCP erişimlerini deny et. Yalnız web search/fetch ve gerekiyorsa public araştırma prompt'u okuma. Doğrudan filesystem erişimini test etmeden çalıştırma. Kullanıcı global OpenCode ayarlarını değiştirme.
- Örnek (yalnız yerelde help teyit ederse): `opencode run --model <VERIFIED_PROVIDER/MODEL> --agent <READ_ONLY_RESEARCH_AGENT> "<packet prompt>"`. CLI sürümüne göre bayraklar farklı olabilir. Luna stdout/stderr'ı kendi redakte loglarına yazar; HY4'a repo write izni vermez. Gerekirse TUI üzerinden aynı model ve read-only agent. Kaynaklar: https://opencode.ai/docs/cli/ ; https://opencode.ai/docs/permissions/ ; https://opencode.ai/docs/websearch/ ; https://models.opencode.ai/models/tencent/hy4-flash/ (19.12.2026 kontrolü; yerel model kanıtı değil).

## Paket planlama
- W00 envanteri ve source manifest'ten her ürün/sürüm/mode/dialect için komut ID listesi çıkar. Araştırma paketleri 15–40 yakın komut veya bir küçük workflow grubu; büyük/koşullu komut tek paket olabilir. Önce en sık kullanılan/ön koşul oluşturan komutlar; kalanları deterministic batch ID ile böl. Aynı ID farklı release/mode ise ayrı kayıt. Başlangıç, bitiş, beklenen ID sayısı, araştırma durumu ve kanıt hash'i takip edilir.
- Paralel bağımsız paketler kullanılabilir (başlangıçta en fazla 2–3, yerel rate limit ve kaynak erişimine göre); her paket ayrı çıktı ve session. Bir çıktı diğerinin yerine geçmez. Erişim limiti, timeout ve partial sonuçlar loglanır; sınırsız retry yok (en fazla iki gerekçeli tekrar, sonra BLOCKED). Çelişkili birincil kaynakları Luna yeniden inceletir; çoğunluk oyu doğrulama değildir.

## HY4 araştırma prompt'u (her paket için doldur)
```
You are a research-only agent. Use actual internet search and fetch public sources.
Scope: <product, release, mode, language, workflow stage, exact command IDs/paths>.
For each requested entry identify command vs menu/group, exact signature and interactive
prompt sequence/branching, types, order, units, allowed values, required inputs, defaults
(distinguish documented factory, current session, dynamic, recommended, unknown),
preconditions, alternatives, workflow placement, batch/headless behavior, examples.
Find official version-matched Ansys command reference, user/scripting guide, migration
notes and compatible PyAnsys API as secondary evidence. Do not infer TUI signatures from
Python API without explicit mapping. Provide URLs, titles, release, section/anchor,
access date, short factual paraphrase, access status and confidence per field. No bulk
copy of proprietary docs, no bypass of authentication/paywalls. Report conflicts and
unknowns explicitly. Do not execute any commands, modify files, read private data or
perform git/audit. Produce structured JSON or clearly delimited rows using the supplied
schema, one record per input, plus discovered missing commands separately. No invention.
```

## Source hierarchy and Luna ingestion
1. Version-matched official ANSYS Command/TUI/API reference, guides, migration notes. Existing `docs/SOURCES.md`, `docs/SOURCE_MANIFEST.json`, `docs/ANSYS_LINTER_SOURCES.md` and public source links are starting points; private Drive sources only locally if access/rights allowed, not forwarded to HY4. ANSYS documentation may require login; no circumventing.
2. Official PyAnsys/PyFluent version-pinned docs/source; not a substitute for native TUI prompt sequences. Official examples and journal recorder evidence. Community examples are leads, not default evidence.
3. Luna opens each URL, verifies release, context, field values, source locator, relevant public metadata licensing. Distinguish verified documentation, runtime verified, inferred/unknown. Mark source unavailable if not readable. Source metadata includes URL, title, release, locator, accessed UTC, field-level claims, evidence status; short paraphrase not copied manual. Any optional runtime evidence from clean local authorized ANSYS records initial session context.
4. Luna validates machine-readable outputs against schema, dedups, joins to exact registry ID, handles conflict without guesses, writes tested reviewed data. No raw model output into production JSON. Keep coverage accounting by command and parameter; missing rows explicitly recorded. Hy4 cannot mark a row verified by itself.
