# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

# Data files to include
datas = [
    ('spectrum_grabber', 'spectrum_grabber'),
    ('spectrum_analysis', 'spectrum_analysis'),
    ('requirements.txt', '.'),
    ('README.md', '.'),
]

# Hidden imports that PyInstaller might miss
hiddenimports = [
    'matplotlib.backends.backend_tkagg',
    'matplotlib.backends.backend_agg',
    'numpy',
    'scipy',
    'tkinter',
    'tkinter.ttk',
    'tkinter.scrolledtext',
    'tkinter.filedialog',
    'tkinter.messagebox',
    'requests',
    'folium',
    'jinja2',
    'urllib3',
    'psutil',
    'xml.etree.ElementTree',
    'json',
    'csv',
    'threading',
    'subprocess',
    'platform',
    'ctypes',
    'mpl_toolkits.mplot3d',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='SpectrumAnalyzer-Pro',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
