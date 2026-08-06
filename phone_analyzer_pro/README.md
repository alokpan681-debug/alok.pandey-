# 📱 Phone Analyzer Pro v2.0

Professional Phone Number Analysis Tool with Multiple Export Formats

## ✨ Features

✅ **Phone Number Validation**
- Validate phone numbers from any country
- Check if number is possible/valid
- Detect phone number type (Mobile, Fixed Line, VoIP, etc.)

✅ **Detailed Information**
- Country & Region detection
- Carrier/Operator identification
- Timezone detection
- Multiple format support (International, National, E.164)

✅ **Multiple Export Formats**
- JSON (Machine readable)
- HTML (Visual, web-friendly)
- CSV (Spreadsheet compatible)
- TXT (Plain text)

✅ **Professional Features**
- Command-line interface with argparse
- Rich console output with tables
- Comprehensive logging
- Progress indicators
- API integration (optional)

## 📋 Requirements

```bash
python >= 3.8
pip install -r requirements.txt
```

## 🚀 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/alokpan681-debug/alok.pandey-.git
cd alok.pandey-/phone_analyzer_pro
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Tool
```bash
python main.py +919876543210
```

## 📖 Usage

### Basic Usage
```bash
python main.py +919876543210
```

### Export Specific Format
```bash
python main.py +919876543210 --json
python main.py +919876543210 --html
python main.py +919876543210 --csv
python main.py +919876543210 --txt
```

### Export Multiple Formats
```bash
python main.py +919876543210 --json --html --csv
```

### Export All Formats
```bash
python main.py +919876543210 --all
```

### With API Key (Optional)
```bash
python main.py +919876543210 --api-key YOUR_NUMVERIFY_KEY --all
```

### Don't Display Console Output
```bash
python main.py +919876543210 --no-display --all
```

## 📊 Output Example

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃          PHONE ANALYZER PRO                    ┃
┃   Professional Phone Number Analysis Tool      ┃
┃                Version 2.0                      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Analyzing +919876543210...

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃              Analysis Result                    ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ Field              │ Value                       │
├────────────────────┼─────────────────────────────┤
│ Input              │ +919876543210               │
│ Valid              │ ✓ True                      │
│ Possible           │ ✓ True                      │
│ Country            │ India                       │
│ Country Code       │ +91                         │
│ Carrier            │ Airtel                      │
│ Timezone           │ Asia/Kolkata                │
│ Number Type        │ Mobile                      │
│ International      │ +91 98765 43210             │
│ National           │ 098765 43210                │
│ E.164              │ +919876543210               │
└────────────────────┴─────────────────────────────┘

✓ JSON Report Saved: reports/report_919876543210_20240101_120000.json
✓ HTML Report Saved: reports/report_919876543210_20240101_120000.html
✓ CSV Report Saved: reports/report_919876543210_20240101_120000.csv
✓ Text Report Saved: reports/report_919876543210_20240101_120000.txt

✓ Analysis Complete!
```

## 📁 Project Structure

```
phone_analyzer_pro/
├── main.py              # Main entry point
├── phone_analyzer.py    # Core analyzer logic
├── report_generator.py  # Report generation
├── logger.py            # Logging configuration
├── utils.py             # Utility functions
├── config.py            # Configuration
├── requirements.txt     # Python dependencies
└── README.md           # Documentation
```

## 📝 Report Formats

### JSON Report
- Machine-readable format
- Complete analysis data
- Easy to parse programmatically
- Location: `reports/report_*.json`

### HTML Report
- Beautiful visual format
- Responsive design
- Professional styling
- Easy to share
- Location: `reports/report_*.html`

### CSV Report
- Spreadsheet compatible
- Easy import to Excel/Google Sheets
- All analysis data in tabular format
- Location: `reports/report_*.csv`

### TXT Report
- Plain text format
- Easy to read
- No special software needed
- Location: `reports/report_*.txt`

## 🔧 Configuration

Edit `config.py` to customize:

```python
# API Configuration
NUMVERIFY_API_KEY = "your_key_here"

# Folders
REPORT_FOLDER = "reports"
LOG_FOLDER = "logs"

# Export formats
EXPORT_FORMATS = {
    "json": True,
    "csv": True,
    "html": True,
    "txt": True
}
```

## 🌐 API Integration

### Numverify API (Optional)

1. Get free API key: https://numverify.com/
2. Use with tool:
```bash
python main.py +919876543210 --api-key YOUR_KEY --all
```

## 📊 Logs

All operations are logged to `logs/application.log`

```bash
cat logs/application.log
```

## 🐛 Troubleshooting

### Issue: phonenumbers library not found
```bash
pip install phonenumbers
```

### Issue: Rich library not found
```bash
pip install rich
```

### Issue: Invalid phone number
- Make sure to include country code (e.g., +91 for India)
- Format: +[country_code][number]
- Example: +919876543210

## 📄 License

This project is licensed under the Unlicense - see LICENSE file for details.

## 👤 Author

Alok Pandey (@alokpan681-debug)

## 🙏 Acknowledgments

- phonenumbers library by Google
- Rich library for beautiful CLI
- Numverify API for enhanced data

## 📞 Support

For issues and questions:
- GitHub Issues: https://github.com/alokpan681-debug/alok.pandey-/issues
- Email: alokpan681@gmail.com

## 🔒 Privacy & Legal

This tool analyzes phone numbers using publicly available information and open APIs. It respects privacy laws and regulations including GDPR, CCPA, and Indian IT Act. Always ensure you have proper authorization before analyzing phone numbers.

---

**Phone Analyzer Pro v2.0** - Professional Phone Number Intelligence
