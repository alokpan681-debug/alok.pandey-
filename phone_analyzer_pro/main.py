#!/usr/bin/env python3
"""
main.py - Phone Analyzer Pro
Professional Phone Number Analysis Tool
"""

import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from phone_analyzer import PhoneAnalyzer
from report_generator import ReportGenerator
from logger import Logger
from utils import (
    banner,
    show_loading,
    display_result,
    print_success,
    print_error,
    print_info
)
from config import EXPORT_FORMATS


def main():
    """Main function"""
    
    parser = argparse.ArgumentParser(
        description="Professional Phone Number Analyzer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py +919876543210
  python main.py +919876543210 --json --html
  python main.py +914532123456 --all
        """
    )

    parser.add_argument(
        "number",
        help="Phone Number with Country Code (e.g., +919876543210)"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Export JSON Report"
    )

    parser.add_argument(
        "--html",
        action="store_true",
        help="Export HTML Report"
    )

    parser.add_argument(
        "--csv",
        action="store_true",
        help="Export CSV Report"
    )

    parser.add_argument(
        "--txt",
        action="store_true",
        help="Export Text Report"
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Export All Formats"
    )

    parser.add_argument(
        "--api-key",
        help="Numverify API Key (Optional)"
    )

    parser.add_argument(
        "--no-display",
        action="store_true",
        help="Don't display results in console"
    )

    args = parser.parse_args()

    # Initialize logger
    logger = Logger.create()
    logger.info(f"Started analysis for: {args.number}")

    # Display banner
    if not args.no_display:
        banner()

    # Show loading
    show_loading(f"Analyzing {args.number}...")

    # Analyze phone number
    try:
        analyzer = PhoneAnalyzer(args.number)
        result = analyzer.analyze()
        
        # Get additional info if API key provided
        if args.api_key:
            print_info("Fetching additional information...")
            additional = analyzer.get_additional_info(args.api_key)
            result.update(additional)
        
        logger.info(f"Analysis completed. Valid: {result['valid']}")

    except Exception as e:
        print_error(f"Analysis failed: {str(e)}")
        logger.error(f"Analysis error: {str(e)}")
        return 1

    # Display results
    if not args.no_display:
        print("\n")
        display_result(result)

    # Export reports
    try:
        report = ReportGenerator(result)

        if args.all:
            print("\n[*] Exporting All Formats...\n")
            report.export_json()
            report.export_html()
            report.export_csv()
            report.export_txt()
            print_success("All reports exported!")

        else:
            if args.json:
                report.export_json()
            if args.html:
                report.export_html()
            if args.csv:
                report.export_csv()
            if args.txt:
                report.export_txt()

            if any([args.json, args.html, args.csv, args.txt]):
                print_success("Reports exported successfully!")

        logger.info("Reports generated successfully")

    except Exception as e:
        print_error(f"Report generation failed: {str(e)}")
        logger.error(f"Report generation error: {str(e)}")
        return 1

    print("\n")
    print_success("Analysis Complete!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
