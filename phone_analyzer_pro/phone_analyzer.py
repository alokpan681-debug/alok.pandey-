"""
phone_analyzer.py - Professional Phone Number Analyzer
Author: Alok Pandey
Version: 2.0
"""

from __future__ import annotations

from typing import Dict, Any
import requests
from datetime import datetime

try:
    import phonenumbers
    from phonenumbers import (
        carrier,
        geocoder,
        timezone,
        PhoneNumberType,
        NumberParseException,
    )
    HAS_PHONENUMBERS = True
except ImportError:
    HAS_PHONENUMBERS = False


class PhoneAnalyzer:
    """Professional phone number analyzer"""

    def __init__(self, phone_number: str):
        self.phone_number = phone_number.strip()
        self.analyzed_data = {}

    def analyze(self) -> Dict[str, Any]:
        """Complete phone number analysis"""
        
        result = {
            "timestamp": datetime.now().isoformat(),
            "input": self.phone_number,
            "valid": False,
            "possible": False,
            "country": "",
            "country_code": "",
            "region_code": "",
            "carrier": "",
            "timezone": [],
            "number_type": "",
            "international": "",
            "national": "",
            "e164": "",
            "error": ""
        }

        if not HAS_PHONENUMBERS:
            result["error"] = "phonenumbers library not installed"
            return result

        try:
            parsed = phonenumbers.parse(self.phone_number, None)
        except NumberParseException as e:
            result["error"] = str(e)
            return result

        # Basic validation
        result["possible"] = phonenumbers.is_possible_number(parsed)
        result["valid"] = phonenumbers.is_valid_number(parsed)

        if not result["valid"]:
            return result

        # Extract information
        result["country"] = geocoder.description_for_number(parsed, "en") or "Unknown"
        result["country_code"] = f"+{parsed.country_code}"
        result["region_code"] = phonenumbers.region_code_for_number(parsed) or "Unknown"
        result["carrier"] = carrier.name_for_number(parsed, "en") or "Unknown"
        result["timezone"] = list(timezone.time_zones_for_number(parsed) or [])
        result["number_type"] = self._get_type(phonenumbers.number_type(parsed))

        # Format variations
        result["international"] = phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.INTERNATIONAL
        )
        result["national"] = phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.NATIONAL
        )
        result["e164"] = phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.E164
        )

        self.analyzed_data = result
        return result

    def _get_type(self, phone_type) -> str:
        """Get human readable phone type"""
        
        mapping = {
            PhoneNumberType.FIXED_LINE: "Fixed Line",
            PhoneNumberType.MOBILE: "Mobile",
            PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed Line or Mobile",
            PhoneNumberType.TOLL_FREE: "Toll Free",
            PhoneNumberType.PREMIUM_RATE: "Premium Rate",
            PhoneNumberType.SHARED_COST: "Shared Cost",
            PhoneNumberType.VOIP: "VoIP",
            PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
            PhoneNumberType.PAGER: "Pager",
            PhoneNumberType.UAN: "UAN",
            PhoneNumberType.VOICEMAIL: "Voicemail",
            PhoneNumberType.UNKNOWN: "Unknown",
        }

        return mapping.get(phone_type, "Unknown")

    def get_additional_info(self, api_key: str = None) -> Dict[str, Any]:
        """Get additional info from APIs"""
        
        additional = {}

        # Numverify API
        if api_key:
            try:
                url = "http://apilayer.net/api/validate"
                params = {
                    'access_key': api_key,
                    'number': self.phone_number,
                    'format': 1
                }
                response = requests.get(url, params=params, timeout=5)
                if response.status_code == 200:
                    additional['numverify'] = response.json()
            except Exception as e:
                additional['numverify_error'] = str(e)

        return additional
