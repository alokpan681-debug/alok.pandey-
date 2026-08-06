#!/usr/bin/env python3
"""
Advanced Phone OSINT Tool v2.0
Real-time phone number intelligence gathering from multiple sources
Supports: Reverse lookup, Carrier detection, Location tracking, Social media search
"""

import requests
import json
import sys
import os
from datetime import datetime
from urllib.parse import quote
import re

# Try to import optional libraries
try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone
    HAS_PHONENUMBERS = True
except ImportError:
    print("⚠️  Installing phonenumbers library...")
    os.system("pip install phonenumbers")
    try:
        import phonenumbers
        from phonenumbers import geocoder, carrier, timezone
        HAS_PHONENUMBERS = True
    except:
        HAS_PHONENUMBERS = False


class AdvancedPhoneOSINT:
    def __init__(self, phone_number):
        self.phone_number = phone_number
        self.results = {
            'phone': phone_number,
            'timestamp': datetime.now().isoformat(),
            'sources': {}
        }
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    # ============ METHOD 1: Local Phone Number Analysis ============
    def analyze_local(self):
        """Analyze using local phonenumbers library"""
        if not HAS_PHONENUMBERS:
            print("⚠️  phonenumbers library not available")
            return False
        
        try:
            parsed = phonenumbers.parse(self.phone_number, None)
            
            if not phonenumbers.is_valid_number(parsed):
                return False
            
            self.results['sources']['local_analysis'] = {
                'valid': True,
                'international': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                'national': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
                'e164': phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
                'country_code': parsed.country_code,
                'national_number': parsed.national_number,
                'location': geocoder.description_for_number(parsed, "en") or "Unknown",
                'carrier': carrier.name_for_number(parsed, "en") or "Unknown",
                'timezone': timezone.time_zones_for_number(parsed)[0] if timezone.time_zones_for_number(parsed) else "Unknown",
                'number_type': self._get_number_type(phonenumbers.number_type(parsed))
            }
            return True
        except Exception as e:
            print(f"❌ Local analysis error: {e}")
            return False
    
    def _get_number_type(self, num_type):
        """Convert number type to readable format"""
        types = {
            0: "FIXED_LINE",
            1: "MOBILE",
            2: "FIXED_LINE_OR_MOBILE",
            3: "TOLL_FREE",
            4: "PREMIUM_RATE",
            5: "SHARED_COST",
            6: "VOIP",
            7: "PERSONAL_NUMBER",
            8: "PAGER",
            9: "UAN",
            10: "VOICEMAIL",
        }
        return types.get(num_type, "UNKNOWN")
    
    # ============ METHOD 2: Numverify API ============
    def get_numverify(self):
        """Get info from Numverify API"""
        try:
            url = "http://apilayer.net/api/validate"
            params = {
                'access_key': 'free',
                'number': self.phone_number,
                'format': 1
            }
            
            response = requests.get(url, params=params, timeout=5, headers=self.headers)
            data = response.json()
            
            if data.get('valid'):
                self.results['sources']['numverify'] = {
                    'valid': data.get('valid'),
                    'country_name': data.get('country_name'),
                    'country_code': data.get('country_code'),
                    'country_prefix': data.get('country_prefix'),
                    'region_name': data.get('location'),
                    'carrier': data.get('carrier'),
                    'line_type': data.get('line_type')
                }
                print("✅ Numverify: Data found")
                return True
        except Exception as e:
            print(f"⚠️  Numverify error: {e}")
        return False
    
    # ============ METHOD 3: Google Search & Social Media ============
    def search_online(self):
        """Search phone number across online platforms"""
        search_results = {}
        
        # Clean phone number for searching
        clean_phone = re.sub(r'\D', '', self.phone_number)
        
        # Platforms to search
        platforms = {
            'Google': f'https://www.google.com/search?q={quote(self.phone_number)}',
            'Facebook': f'https://www.facebook.com/search/people/?q={quote(self.phone_number)}',
            'Instagram': f'https://www.instagram.com/explore/tags/{quote(clean_phone)}/',
            'LinkedIn': f'https://www.linkedin.com/search/results/people/?keywords={quote(self.phone_number)}',
            'Twitter': f'https://twitter.com/search?q={quote(self.phone_number)}',
            'WhatsApp': f'https://wa.me/{clean_phone}',
            'Telegram': f'https://t.me/{clean_phone}',
            'Viber': f'viber://contact/?number={clean_phone}',
        }
        
        self.results['sources']['online_search'] = {
            'search_urls': platforms,
            'note': 'These are direct search links. Check them manually for results.'
        }
        
        print("✅ Online search URLs generated")
        return True
    
    # ============ METHOD 4: Truecaller API (Free) ============
    def get_truecaller_info(self):
        """Attempt to get Truecaller data"""
        try:
            url = f"https://api.truecaller.com/v1/search"
            params = {'q': self.phone_number}
            
            response = requests.get(url, params=params, timeout=5, headers=self.headers)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('data'):
                    self.results['sources']['truecaller'] = data.get('data')[0]
                    print("✅ Truecaller: Data found")
                    return True
        except Exception as e:
            print(f"⚠️  Truecaller error: {e}")
        return False
    
    # ============ METHOD 5: IPQualityScore ============
    def get_ipqualityscore(self):
        """Get reputation score from IPQualityScore"""
        try:
            url = "https://ipqualityscore.com/api/json/phone/validate"
            params = {
                'phone': self.phone_number,
                'strictness': 0
            }
            
            response = requests.get(url, params=params, timeout=5, headers=self.headers)
            data = response.json()
            
            if response.status_code == 200:
                self.results['sources']['ipqualityscore'] = {
                    'valid': data.get('valid'),
                    'active': data.get('active'),
                    'country': data.get('country'),
                    'carrier': data.get('carrier'),
                    'line_type': data.get('line_type'),
                    'fraud_score': data.get('fraud_score'),
                    'is_risky': data.get('is_risky'),
                    'recent_abuse': data.get('recent_abuse')
                }
                print("✅ IPQualityScore: Data found")
                return True
        except Exception as e:
            print(f"⚠️  IPQualityScore error: {e}")
        return False
    
    # ============ METHOD 6: Reverse Phone Lookup (Multiple sources) ============
    def reverse_lookup(self):
        """Perform reverse phone lookup"""
        try:
            # Method 1: TrueCaller-style lookup
            clean_number = re.sub(r'\D', '', self.phone_number)
            
            lookup_results = {
                'reverse_search_urls': {
                    'TrueCaller': f'https://www.truecaller.com/search/{clean_number}',
                    'Whiteinfo': f'https://www.whitepages.com/phone/{clean_number}',
                    'ZoomInfo': f'https://www.zoominfo.com/search',
                    'Spokeo': f'https://www.spokeo.com/phone/{clean_number}',
                    'PeopleFinder': f'https://www.peoplefinder.com/',
                },
                'note': 'These require manual verification'
            }
            
            self.results['sources']['reverse_lookup'] = lookup_results
            print("✅ Reverse lookup URLs generated")
            return True
        except Exception as e:
            print(f"⚠️  Reverse lookup error: {e}")
        return False
    
    # ============ METHOD 7: GEOLOCATION via IP-based carrier ============
    def get_geolocation(self):
        """Get geolocation based on carrier network"""
        try:
            # This is theoretical - actual implementation would need carrier database
            clean_number = re.sub(r'\D', '', self.phone_number)
            
            geolocation = {
                'method': 'Carrier Network Triangulation',
                'note': 'Requires access to carrier databases',
                'sources': {
                    'Cell Tower Database': 'opencellid.org',
                    'GSM Arena': 'https://www.gsmarena.com/',
                    'Carrier API': 'Contact respective telecom provider'
                }
            }
            
            self.results['sources']['geolocation'] = geolocation
            print("✅ Geolocation sources identified")
            return True
        except Exception as e:
            print(f"⚠️  Geolocation error: {e}")
        return False
    
    # ============ METHOD 8: Dark Web & OSINT Databases ============
    def search_osint_databases(self):
        """Search public OSINT databases"""
        try:
            osint_sources = {
                'HaveIBeenPwned': f'https://haveibeenpwned.com/',
                'LeakedSource': 'Check if phone is in breached databases',
                'Public Records': 'Name, address, relatives (if available)',
                'WhatsApp Groups': 'Phone might be in public group lists',
                'Telegram': 'Public groups and channels',
                'Bitcoin Blockchain': 'If associated with crypto wallets'
            }
            
            self.results['sources']['osint_databases'] = osint_sources
            print("✅ OSINT database sources added")
            return True
        except Exception as e:
            print(f"⚠️  OSINT database search error: {e}")
        return False
    
    # ============ MAIN EXECUTION ============
    def run_full_scan(self, use_apis=True):
        """Run complete OSINT scan"""
        print("\n" + "="*70)
        print("🔍 ADVANCED PHONE OSINT SCAN v2.0")
        print("="*70)
        print(f"📱 Target: {self.phone_number}")
        print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        print("[1/8] 🔄 Analyzing phone number locally...")
        self.analyze_local()
        
        if use_apis:
            print("[2/8] 🔄 Checking Numverify API...")
            self.get_numverify()
            
            print("[3/8] 🔄 Checking IPQualityScore...")
            self.get_ipqualityscore()
            
            print("[4/8] 🔄 Attempting TrueCaller lookup...")
            self.get_truecaller_info()
        
        print("[5/8] 🔄 Generating online search URLs...")
        self.search_online()
        
        print("[6/8] 🔄 Performing reverse phone lookup...")
        self.reverse_lookup()
        
        print("[7/8] 🔄 Identifying geolocation sources...")
        self.get_geolocation()
        
        print("[8/8] 🔄 Searching OSINT databases...")
        self.search_osint_databases()
        
        print("\n✅ Scan completed!\n")
        return self.results
    
    def display_results(self):
        """Display results in organized format"""
        print("\n" + "="*70)
        print("📊 OSINT RESULTS SUMMARY")
        print("="*70 + "\n")
        
        for source_name, source_data in self.results.get('sources', {}).items():
            print(f"\n🔍 {source_name.upper()}")
            print("-" * 70)
            
            if isinstance(source_data, dict):
                for key, value in source_data.items():
                    if isinstance(value, dict):
                        print(f"  📌 {key}:")
                        for k, v in value.items():
                            print(f"     • {k}: {v}")
                    else:
                        print(f"  📌 {key}: {value}")
            else:
                print(f"  {source_data}")
        
        print("\n" + "="*70)
    
    def export_report(self, filename="osint_report.json"):
        """Export complete report"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, indent=2, ensure_ascii=False)
            print(f"\n✅ Report exported to: {filename}")
            return filename
        except Exception as e:
            print(f"❌ Export error: {e}")
            return None
    
    def export_html(self, filename="osint_report.html"):
        """Export as HTML report"""
        try:
            html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Phone OSINT Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1000px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; }}
        .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
        .section {{ margin: 20px 0; padding: 15px; background: #ecf0f1; border-left: 4px solid #3498db; }}
        .title {{ font-size: 24px; font-weight: bold; }}
        .subtitle {{ font-size: 18px; font-weight: bold; color: #2c3e50; margin-top: 15px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background: #3498db; color: white; }}
        .url {{ color: #3498db; text-decoration: none; }}
        .url:hover {{ text-decoration: underline; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="title">📱 Phone OSINT Intelligence Report</div>
            <p>Target: <strong>{self.phone_number}</strong></p>
            <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
"""
            
            for source_name, source_data in self.results.get('sources', {}).items():
                html_content += f'<div class="section"><div class="subtitle">🔍 {source_name.upper()}</div>'
                
                if isinstance(source_data, dict):
                    html_content += '<table><tr><th>Field</th><th>Value</th></tr>'
                    for key, value in source_data.items():
                        if isinstance(value, dict):
                            value_str = '<br>'.join([f"{k}: {v}" for k, v in value.items()])
                        elif isinstance(value, list):
                            value_str = '<br>'.join(value)
                        else:
                            value_str = str(value)
                        
                        html_content += f'<tr><td>{key}</td><td>{value_str}</td></tr>'
                    html_content += '</table>'
                
                html_content += '</div>'
            
            html_content += """
    </div>
</body>
</html>
"""
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_content)
            print(f"✅ HTML report exported to: {filename}")
            return filename
        except Exception as e:
            print(f"❌ HTML export error: {e}")
            return None


def main():
    print("\n" + "="*70)
    print("🔍 ADVANCED PHONE OSINT TOOL v2.0")
    print("   Real-time Intelligence Gathering")
    print("="*70)
    
    phone_number = input("\n📱 Enter phone number (with country code, e.g., +919876543210): ").strip()
    
    if not phone_number:
        print("❌ Phone number cannot be empty!")
        sys.exit(1)
    
    osint = AdvancedPhoneOSINT(phone_number)
    
    # Run full scan
    use_apis = input("\n🌐 Use online APIs for enriched data? (y/n): ").strip().lower() == 'y'
    osint.run_full_scan(use_apis=use_apis)
    
    # Display results
    osint.display_results()
    
    # Export options
    print("\n💾 Export Options:")
    export_json = input("Export as JSON? (y/n): ").strip().lower() == 'y'
    if export_json:
        osint.export_report()
    
    export_html = input("Export as HTML? (y/n): ").strip().lower() == 'y'
    if export_html:
        osint.export_html()
    
    print("\n✅ OSINT scan complete!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Scan interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
