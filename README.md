# SpectrumAnalyzer Pro

A professional cross-platform WiFi spectrum analysis and network testing suite featuring:

1. **WiFi Spectrum Scanning** - Advanced WiFi access point detection with signal analysis
2. **Tower Location Mapping** - Radio/communication tower locations from OpenStreetMap
3. **3D Spectrum Visualization** - Interactive 3D plots of spectrum data
4. **Network Analysis** - Comprehensive network monitoring and interference detection
5. **GUI Interface** - User-friendly graphical interface for all features

**Cross-platform support:** Windows (primary), Linux, and macOS.

## Setup

1. Install Python 3.9+.
2. In PowerShell:

```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Linux/macOS
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Quick Start

### Easy GUI Launch
```bash
python main.py
# or
python main.py gui
```

### Command Line Usage

**WiFi Spectrum Scanning:**
```bash
python main.py wifi-scan
```

**Tower Location Scanning:**
```bash
# By place name
python main.py tower-scan --place "San Francisco, CA" --output towers.csv

# By coordinates (south,west,north,east)
python main.py tower-scan --bbox "37.60,-122.55,37.90,-122.30" --output towers.csv
```

**3D Spectrum Visualization:**
```bash
python main.py spectrum-3d
```

**Get Help:**
```bash
python main.py help
```

### Advanced Usage

For programmatic access, you can still use the individual modules:

```python
from spectrum_grabber.wifi_scanner import scan_wifi_cross_platform, WiFiScanError

try:
    access_points = scan_wifi_cross_platform()
    for ap in access_points:
        print(f"{ap.ssid} ({ap.bssid}): {ap.signal_percent}% on channel {ap.channel}")
except WiFiScanError as e:
    print(f"WiFi scan failed: {e}")
```

**Platform Support:**
- **Windows** (primary): Uses `netsh wlan` commands
- **Linux** (fallback): Uses `nmcli -t -f SSID,BSSID,SIGNAL,CHAN,SECURITY device wifi list`
- **macOS** (fallback): Uses `/System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport -s`
- Unsupported platforms receive clear error messages

## Building Standalone Executable

To create a standalone .exe file that doesn't require Python installation:

```bash
# Install build dependencies
pip install pyinstaller

# Build executable
python build_exe.py
```

The executable will be created in the `dist/` folder. You can then:
1. Test it: `dist/SpectrumAnalyzer-Pro.exe`
2. Install it system-wide: Run `dist/install.bat` as administrator
3. Distribute the entire `dist/` folder to users

## Installation Options

**Option 1: Run from source (developers)**
```bash
git clone https://github.com/JlovesYouGit/SpectrumAnalyzer-Pro.git
cd SpectrumAnalyzer-Pro
pip install -r requirements.txt
python main.py
```

**Option 2: Install as package**
```bash
pip install -e .
spectrum-analyzer-pro
```

**Option 3: Use standalone executable**
- Download the latest release
- Run `SpectrumAnalyzer-Pro.exe`
- No Python installation required!

## Notes

- Data completeness depends on OSM coverage and tagging quality in your area.
- Overpass and Nominatim have usage policies and rate limits. Use responsibly and cache results for repeated queries.
- For cellular-specific datasets, consider public sources like OpenCelliD (API key required) or country-specific regulators (e.g., FCC datasets in the U.S.).
