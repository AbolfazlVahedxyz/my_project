# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec for LinguaMaster (Windows onedir build)."""

from PyInstaller.utils.hooks import collect_all, collect_data_files

datas = [
    ("linguamaster/data/dictionary_core.tsv", "linguamaster/data"),
    ("linguamaster/data/dictionary_basic.tsv", "linguamaster/data"),
]
binaries = []
hiddenimports = ["PySide6.QtTextToSpeech", "PySide6.QtSvg"]

for _pkg in ("pymupdf", "pronouncing", "lemminflect", "wordfreq"):
    try:
        _d, _b, _h = collect_all(_pkg)
        datas += _d
        binaries += _b
        hiddenimports += _h
    except Exception:
        try:
            datas += collect_data_files(_pkg)
        except Exception:
            pass

# Older PyMuPDF builds expose the `fitz` alias module.
hiddenimports += ["fitz", "pymupdf"]

a = Analysis(
    ["run_linguamaster.py"],
    pathex=["."],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["tkinter"],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="LinguaMaster",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="LinguaMaster",
)
