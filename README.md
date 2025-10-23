## PDF Parser for Credit Cards
This is a Python-based parser that extracts key data from credit card statement PDFs for five major issuers: Chase, American Express, Citi, Bank of America, and Capital One.

* Extracts 5 key data points:

  * Card issuer
  * Last 4 digits of the card
  * Billing cycle (start and end date)
  * Payment due date
  * Total balance
* Handles real-world PDF statement formats
* Includes a mock statement PDF for testing

## Requirements

* Python 3.7+
* pdfplumber
* python-dateutil
* reportlab (for mock PDF generation)

## Usage:

### Parsing a PDF

Run the parser script with the path to a PDF:

```bash
python pdfparser.py sample_statement_full.pdf
```

### Output

The script outputs JSON with the extracted fields:

```json
{
  "issuer": "Chase",
  "card_last4": "1234",
  "billing_cycle": {"start_date": "2025-09-06", "end_date": "2025-10-05"},
  "payment_due_date": "2025-10-25",
  "total_balance": 1434.56
}
```

### Generating a Mock PDF

You can also generate the included mock statement PDF:

```bash
python generate_mock_pdf.py
```
