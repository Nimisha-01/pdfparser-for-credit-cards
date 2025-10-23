# Credit Card PDF Parser

This is a Python-based parser that extracts key data from credit card statement PDFs for five major issuers: Chase, American Express, Citi, Bank of America, and Capital One.

## Features

* Extracts 5 key data points:

  * Card issuer
  * Last 4 digits of the card
  * Billing cycle (start and end date)
  * Payment due date
  * Total balance
* Handles real-world PDF statement formats
  
## Requirements

* Python 3.7+
* pdfplumber
* python-dateutil

## Usage

Run the parser script with the path to a PDF statement:

```bash
python pdfparser.py <pdf_path>
```

### Output

The script prints JSON with the extracted fields:

```json
{
  "issuer": "Chase",
  "card_last4": "1234",
  "billing_cycle": {"start_date": "2025-09-06", "end_date": "2025-10-05"},
  "payment_due_date": "2025-10-25",
  "total_balance": 1434.56
}
```
