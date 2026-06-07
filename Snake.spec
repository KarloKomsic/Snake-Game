# -*- mode: python ; coding: utf-8 -*-


import os
import sys


python_lib = os.path.dirname(os.__file__)

tcl_libs = []
for lib in ["libtcl9.0.so", "libtcl9tk9.0.so"]:
    path = os.path.join(python_lib, os.pardir, lib)
    if os.path.exists(path):
        tcl_libs.append((path, "."))

a = Analysis(
    ['Snake.py'],
    pathex=[],
    binaries=tcl_libs,
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Snake',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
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
    upx=True,
    upx_exclude=[],
    name='Snake',
)
