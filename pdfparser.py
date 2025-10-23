"""
Credit Card Statement PDF Parser

Supports: Chase, American Express, Citi, Bank of America, Capital One
Extracts five key data points:
 - Card issuer
 - Card last 4 digits
 - Billing cycle (start and end date)
 - Payment due date
 - Total balance

Approach:
 - Use pdfplumber to extract text from the PDF.
 - Identify issuer based on keywords.
 - Apply issuer-specific regex patterns to extract data.
 - Fallback to generic regex patterns for unrecognized layouts.

Dependencies:
 pip install pdfplumber python-dateutil

Usage:
 python cc_statement_parser.py <pdf_path>
"""

import re
import pdfplumber
from dateutil import parser as dateparser
from pathlib import Path
import json

def parse_date(text):
    try:
        return dateparser.parse(text, fuzzy=True).strftime('%Y-%m-%d')
    except Exception:
        return None

def money_to_float(value):
    if not value:
        return None
    match = re.search(r"([\d,]+\.\d{2})", value)
    return float(match.group(1).replace(',', '')) if match else None

def extract_text(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        return "\n".join([page.extract_text() for page in pdf.pages if page.extract_text()])

def parse_chase(text):
    data = {'issuer': 'Chase'}
    data['card_last4'] = re.search(r"ending in (\d{4})", text).group(1) if re.search(r"ending in (\d{4})", text) else None
    data['payment_due_date'] = parse_date(re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text).group(1)) if re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text) else None
    data['total_balance'] = money_to_float(re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text).group(1)) if re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text) else None
    cycle = re.findall(r"([A-Za-z]+ \d{1,2}, \d{4})", text)
    if len(cycle) >= 2:
        data['billing_cycle'] = {'start_date': parse_date(cycle[0]), 'end_date': parse_date(cycle[1])}
    return data

def parse_amex(text):
    data = {'issuer': 'American Express'}
    data['card_last4'] = re.search(r"ending in (\d{4})", text).group(1) if re.search(r"ending in (\d{4})", text) else None
    data['payment_due_date'] = parse_date(re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text).group(1)) if re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text) else None
    data['total_balance'] = money_to_float(re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text).group(1)) if re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text) else None
    cycle = re.findall(r"([A-Za-z]+ \d{1,2}, \d{4})", text)
    if len(cycle) >= 2:
        data['billing_cycle'] = {'start_date': parse_date(cycle[0]), 'end_date': parse_date(cycle[1])}
    return data

def parse_citi(text):
    data = {'issuer': 'Citi'}
    data['card_last4'] = re.search(r"Account Number\*+([0-9]{4})", text).group(1) if re.search(r"Account Number\*+([0-9]{4})", text) else None
    data['payment_due_date'] = parse_date(re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text).group(1)) if re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text) else None
    data['total_balance'] = money_to_float(re.search(r"Total Amount Due[:\s]*\$?([\d,]+\.\d{2})", text).group(1)) if re.search(r"Total Amount Due[:\s]*\$?([\d,]+\.\d{2})", text) else None
    cycle = re.findall(r"([A-Za-z]+ \d{1,2}, \d{4})", text)
    if len(cycle) >= 2:
        data['billing_cycle'] = {'start_date': parse_date(cycle[0]), 'end_date': parse_date(cycle[1])}
    return data

def parse_bofa(text):
    data = {'issuer': 'Bank of America'}
    data['card_last4'] = re.search(r"ending in (\d{4})", text).group(1) if re.search(r"ending in (\d{4})", text) else None
    data['payment_due_date'] = parse_date(re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text).group(1)) if re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text) else None
    data['total_balance'] = money_to_float(re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text).group(1)) if re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text) else None
    cycle = re.findall(r"([A-Za-z]+ \d{1,2}, \d{4})", text)
    if len(cycle) >= 2:
        data['billing_cycle'] = {'start_date': parse_date(cycle[0]), 'end_date': parse_date(cycle[1])}
    return data

def parse_capital_one(text):
    data = {'issuer': 'Capital One'}
    data['card_last4'] = re.search(r"ending in (\d{4})", text).group(1) if re.search(r"ending in (\d{4})", text) else None
    data['payment_due_date'] = parse_date(re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text).group(1)) if re.search(r"Payment Due Date[:\s]*([A-Za-z0-9, ]+)", text) else None
    data['total_balance'] = money_to_float(re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text).group(1)) if re.search(r"New Balance[:\s]*\$?([\d,]+\.\d{2})", text) else None
    cycle = re.findall(r"([A-Za-z]+ \d{1,2}, \d{4})", text)
    if len(cycle) >= 2:
        data['billing_cycle'] = {'start_date': parse_date(cycle[0]), 'end_date': parse_date(cycle[1])}
    return data

def detect_issuer(text):
    lowered = text.lower()
    if 'chase' in lowered:
        return parse_chase
    if 'american express' in lowered or 'amex' in lowered:
        return parse_amex
    if 'citi' in lowered:
        return parse_citi
    if 'bank of america' in lowered:
        return parse_bofa
    if 'capital one' in lowered:
        return parse_capital_one
    return None

def parse_pdf(pdf_path):
    text = extract_text(pdf_path)
    parser = detect_issuer(text)
    if parser:
        return parser(text)
    return {'error': 'Issuer not detected'}

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Credit Card PDF Parser')
    parser.add_argument('pdf_path', help='Path to the credit card statement PDF')
    args = parser.parse_args()
    result = parse_pdf(Path(args.pdf_path))
    print(json.dumps(result, indent=2))