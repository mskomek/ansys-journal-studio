# PyInstaller one-folder Windows build.
from PyInstaller.utils.hooks import collect_submodules, collect_data_files

hiddenimports = collect_submodules("wx")
datas = collect_data_files("ansys_journal_studio")
a = Analysis(["src/ansys_journal_studio/gui/app.py"], pathex=["src"],
             binaries=[], datas=datas, hiddenimports=hiddenimports,
             hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="ansys-journal-studio",
          console=False, icon=None)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=True, name="ansys-journal-studio")
