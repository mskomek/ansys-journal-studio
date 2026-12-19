# ANSYS Journal Studio

ANSYS journal ve betikleri için bağımsız, çevrimdışı bir masaüstü düzenleyici ve
lint aracıdır. Python çekirdeği ve CLI wxPython olmadan çalışır. Masaüstü arayüzü
wxPython 4.3.1 veya üstünü kullanır.

## Kurulum

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[dev,gui]"
```

## Kullanım

```powershell
ansys-journal-studio-gui
ansys-journal-studio path\to\journal.jou --format json
python -m ansys_journal_studio path\to\journal.jou
```

Belge açık değilken karşılama sayfasından dosya, proje, şablon veya son kullanılan
öğeleri açın. Bir journal açıp algılanan diyalekti inceleyin ve **Lint Current**
ya da **Lint Project** komutunu çalıştırın. Bir tanıyı seçtiğinizde açıklama,
düzeltme ve belge bağlantısı görünür. Komut tarayıcısı proje ağacının yanına
yerleştirilebilir; ürün, sürüm ve kategoriye göre aranabilir. Komuta çift tıklayın
veya **Komutu ekle** düğmesini kullanın. Şablon galerisi Fluent TUI ve Scheme
taslaklarını yeni sekmede açmadan önce önizler.

Görünüm menüsü panelleri ve varsayılan yerleşimi yönetir. Tercihler dil, sistem/açık/
koyu tema, yazı boyutu, yazarken lint ve gecikme ayarlarını saklar. Düzenleyicide
Ctrl+= / Ctrl+- yazı boyutunu değiştirir; ayraç eşleştirme, satır tanı işaretleri ve
üzerine gelince tanı iletileri bulunur. Raporlar JSON veya Markdown olarak dışa aktarılır.

## Eklenti paketi

```powershell
python -m ansys_journal_studio.plugin_export --out .\payload
```

Paket, `org.hpcclient.ansyslint` kimliğini ve Plugin API v2 giriş noktasını korur.
HPC Client GUI motoru gerektiğinde yükleyebilir. Tam düzenleyici bağımsız wx
uygulamasında bulunur.

## Lisans ve bağımsızlık

Proje MIT lisanslıdır ve Ansys Inc. ile bağlantısı veya onayı yoktur. ANSYS,
Ansys Inc. şirketinin ürün adıdır.

## Ekran görüntüleri

![ANSYS Journal Studio çalışma alanı](docs/screenshots/main-window.png)

![Karşılama sayfası](docs/screenshots/welcome.png)

![Yerleştirilebilir komut tarayıcısı](docs/screenshots/command-browser.png)

![Türkçe arayüz](docs/screenshots/turkish-ui.png)
