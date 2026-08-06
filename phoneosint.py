#!/usr/bin/env python3
"""
Phone OSINT Script - Extract basic information from phone numbers
Supports multiple methods and APIs
"""

import requests
import json
import sys

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone
except ImportError:
    print("Installing phonenumbers library...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "phonenumbers"])
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone


class PhoneOSINT:
    def __init__(self, phone_number):
        self.phone_number = phone_number
        self.results = {}
    
    def parse_phone_number(self):
        """Parse and validate phone number using phonenumbers library"""
        try:
            parsed = phonenumbers.parse(self.phone_number, None)
            
            if not phonenumbers.is_valid_number(parsed):
                print(f"❌ Invalid phone number format")
                return False
            
            self.results['valid'] = True
            self.results['international_format'] = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL
            )
            self.results['national_format'] = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.NATIONAL
            )
            self.results['e164_format'] = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.E164
            )
            
            self.results['country_code'] = parsed.country_code
            self.results['national_number'] = parsed.national_number
            
            location = geocoder.description_for_number(parsed, "en")
            self.results['location'] = location if location else "Unknown"
            
            carrier_name = carrier.name_for_number(parsed, "en")
            self.results['carrier'] = carrier_name if carrier_name else "Unknown"
            
            timezones = timezone.time_zones_for_number(parsed)
            self.results['timezone'] = timezones[0] if timezones else "Unknown"
            
            number_type = phonenumbers.number_type(parsed)
            type_map = {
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
                11: "UNKNOWN"
            }
            self.results['number_type'] = type_map.get(number_type, "UNKNOWN")
            
            return True
            
        except phonenumbers.NumberParseException as e:
            print(f"❌ Parse error: {e}")
            return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def get_numverify_info(self, api_key=None):
        """Get info from Numverify API (free tier available)"""
        if not api_key:
            print("⚠️  Skipping Numverify (no API key provided)")
            return
        
        try:
            url = f"http://apilayer.net/api/validate"
            params = {
                'access_key': api_key,
                'number': self.phone_number,
                'country_code': '',
                'format': 1
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if data.get('valid'):
                self.results['numverify'] = {
                    'valid': data.get('valid'),
                    'number': data.get('number'),
                    'country_name': data.get('country_name'),
                    'location': data.get('location'),
                    'carrier': data.get('carrier'),
                    'line_type': data.get('line_type')
                }
                print("✅ Numverify data retrieved")
                
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Numverify API error: {e}")
    
    def get_ipqualityscore_info(self, api_key=None):
        """Get info from IPQualityScore API"""
        if not api_key:
            print("⚠️  Skipping IPQualityScore (no API key provided)")
            return
        
        try:
            url = f"https://ipqualityscore.com/api/json/phone/validate"
            params = {
                'apikey': api_key,
                'phone': self.phone_number,
                'country': ''
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            if data.get('valid'):
                self.results['ipqualityscore'] = {
                    'valid': data.get('valid'),
                    'active': data.get('active'),
                    'country': data.get('country'),
                    'carrier': data.get('carrier'),
                    'line_type': data.get('line_type'),
                    'is_phone': data.get('is_phone'),
                    'is_risky': data.get('is_risky'),
                    'fraud_score': data.get('fraud_score')
                }
                print("✅ IPQualityScore data retrieved")
                
        except requests.exceptions.RequestException as e:
            print(f"⚠️  IPQualityScore API error: {e}")
    
    def display_results(self):
        """Display all gathered results"""
        print("\n" + "="*60)
        print("📱 PHONE OSINT RESULTS")
        print("="*60)
        
        if self.results.get('valid'):
            print(f"\n✅ Phone Number Validation: VALID")
            print(f"   International Format: {self.results.get('international_format')}")
            print(f"   National Format: {self.results.get('national_format')}")
            print(f"   E.164 Format: {self.results.get('e164_format')}")
            print(f"\n📍 Location Info:")
            print(f"   Location: {self.results.get('location')}")
            print(f"   Timezone: {self.results.get('timezone')}")
            print(f"   Country Code: +{self.results.get('country_code')}")
            print(f"\n📞 Carrier Info:")
            print(f"   Carrier: {self.results.get('carrier')}")
            print(f"   Number Type: {self.results.get('number_type')}")
            
            if 'numverify' in self.results:
                print(f"\n🔍 Numverify Additional Info:")
                nv = self.results['numverify']
                print(f"   Country: {nv.get('country_name')}")
                print(f"   Line Type: {nv.get('line_type')}")
            
            if 'ipqualityscore' in self.results:
                print(f"\n🔍 IPQualityScore Additional Info:")
                iqs = self.results['ipqualityscore']
                print(f"   Active: {iqs.get('active')}")
                print(f"   Is Phone: {iqs.get('is_phone')}")
                print(f"   Is Risky: {iqs.get('is_risky')}")
                print(f"   Fraud Score: {iqs.get('fraud_score')}/100")
        else:
            print(f"\n❌ Could not validate phone number")
        
        print("\n" + "="*60)
    
    def export_json(self, filename="osint_results.json"):
        """Export results to JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.results, f, indent=2)
            print(f"✅ Results exported to {filename}")
        except Exception as e:
            print(f"❌ Error exporting to JSON: {e}")


def main():
    print("\n" + "="*60)
    print("🔍 PHONE OSINT TOOL v1.0")
    print("="*60)
    
    phone_number = input("\n📱 Enter phone number (with country code, e.g., +919876543210): ").strip()
    
    if not phone_number:
        print("❌ Phone number cannot be empty!")
        sys.exit(1)
    
    osint = PhoneOSINT(phone_number)
    
    print("\n🔄 Analyzing phone number...")
    if osint.parse_phone_number():
        
        print("\n⚙️  Enter API keys (press Enter to skip):")
        
        numverify_key = input("Numverify API Key (optional): ").strip()
        if numverify_key:
            osint.get_numverify_info(numverify_key)
        
        ipqs_key = input("IPQualityScore API Key (optional): ").strip()
        if ipqs_key:
            osint.get_ipqualityscore_info(ipqs_key)
        
        osint.display_results()
        
        export = input("\n💾 Export results to JSON? (y/n): ").strip().lower()
        if export == 'y':
            osint.export_json()
    else:
        print("❌ Failed to analyze phone number")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Script interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
