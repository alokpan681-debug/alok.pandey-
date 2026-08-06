"""
report_generator.py - Professional Report Generator
Version: 2.0
"""

import json
import csv
from pathlib import Path
from datetime import datetime
from typing import Dict, Any


class ReportGenerator:
    """Generate reports in multiple formats"""

    def __init__(self, result: Dict[str, Any]):
        self.result = result
        Path("reports").mkdir(exist_ok=True)
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.phone = result.get('input', 'unknown').replace('+', '').replace(' ', '')

    def export_json(self) -> str:
        """Export as JSON"""
        filename = f"reports/report_{self.phone}_{self.timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.result, f, indent=4, ensure_ascii=False)
        
        print(f"✅ JSON Report Saved: {filename}")
        return filename

    def export_csv(self) -> str:
        """Export as CSV"""
        filename = f"reports/report_{self.phone}_{self.timestamp}.csv"
        
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Field", "Value"])
            
            for key, value in self.result.items():
                if isinstance(value, list):
                    value = ", ".join(str(v) for v in value)
                writer.writerow([key, value])
        
        print(f"✅ CSV Report Saved: {filename}")
        return filename

    def export_html(self) -> str:
        """Export as HTML"""
        filename = f"reports/report_{self.phone}_{self.timestamp}.html"
        html = self._generate_html()
        
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)
        
        print(f"✅ HTML Report Saved: {filename}")
        return filename

    def export_txt(self) -> str:
        """Export as Text"""
        filename = f"reports/report_{self.phone}_{self.timestamp}.txt"
        txt = self._generate_txt()
        
        with open(filename, "w", encoding="utf-8") as f:
            f.write(txt)
        
        print(f"✅ Text Report Saved: {filename}")
        return filename

    def _generate_html(self) -> str:
        """Generate HTML content"""
        
        rows = ""
        for key, value in self.result.items():
            if isinstance(value, list):
                value = "<br>".join(str(v) for v in value)
            
            rows += f"""
            <tr>
                <td><strong>{key}</strong></td>
                <td>{value}</td>
            </tr>
            """

        return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Phone Analysis Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        
        .container {{
            width: 900px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 20px;
        }}
        
        .header h1 {{
            color: #667eea;
            font-size: 32px;
            margin-bottom: 10px;
        }}
        
        .header p {{
            color: #666;
            font-size: 14px;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }}
        
        tr:hover {{
            background: #f9f9f9;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            color: #999;
            font-size: 12px;
        }}
        
        .status {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: 600;
            margin: 5px;
        }}
        
        .valid {{
            background: #d4edda;
            color: #155724;
        }}
        
        .invalid {{
            background: #f8d7da;
            color: #721c24;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 Phone Analysis Report</h1>
            <p>Professional Phone Number Intelligence</p>
            <p style="margin-top: 10px;">
                <span class="status {'valid' if self.result.get('valid') else 'invalid'}">
                    {'✓ Valid' if self.result.get('valid') else '✗ Invalid'}
                </span>
            </p>
        </div>
        
        <table>
            <thead>
                <tr>
                    <th>Field</th>
                    <th>Value</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>
        
        <div class="footer">
            <p>Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}</p>
            <p>Phone Analyzer Pro v2.0</p>
        </div>
    </div>
</body>
</html>
        """

    def _generate_txt(self) -> str:
        """Generate text content"""
        
        txt = """
╔══════════════════════════════════════════════════════════════════╗
║               PHONE ANALYSIS REPORT                             ║
║              Professional Phone Number Intelligence             ║
╚══════════════════════════════════════════════════════════════════╝

"""
        
        txt += f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
        txt += "\n" + "="*70 + "\n\n"
        
        for key, value in self.result.items():
            if isinstance(value, list):
                value = ", ".join(str(v) for v in value)
            txt += f"{key.upper():<20}: {value}\n"
        
        txt += "\n" + "="*70 + "\n"
        txt += "\nPhone Analyzer Pro v2.0\n"
        
        return txt
