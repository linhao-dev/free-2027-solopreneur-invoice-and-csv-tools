# Free 2027 Solopreneur Invoice & CSV Tools

> **Zero-dependency, 100% offline utilities for freelancers, solo founders, and small businesses.**  
> No sign-ups, no cloud tracking, no bloated SaaS subscriptions — just open and run.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![Offline Ready](https://img.shields.io/badge/Offline-100%25%20Local-0F4C5C.svg)](index.html)

---

## Included Free Tools

### 1. Offline PDF Invoice Generator (`index.html`)
A single-file, privacy-first invoice builder that runs directly in any browser (or via GitHub Pages) and saves drafts automatically in `localStorage`.

- **Instant PDF Export:** Click **Print / Save as PDF** — toolbars automatically hide in print layout.
- **Auto-Calculations:** Real-time line-item totals, subtotal, tax rate (`%`), and grand total.
- **Zero Lock-In:** Edit business details, client info, payment instructions (PayPal / ACH / Bank Transfer), and line items inline.

**How to use:**
1. Clone or download this repository.
2. Double-click `index.html` (or serve via GitHub Pages).
3. Edit your invoice and click **Print / Save as PDF**.

---

### 2. Zero-Dependency CSV Cleaner (`csv_cleaner.py`)
Clean messy CRM exports, lead lists, or bookkeeping CSVs in milliseconds using Python's standard library only (`csv`, `argparse`, `pathlib`).

- Trims leading/trailing whitespace across headers and cells
- Drops completely blank rows
- Case-insensitive deduplication on any key column (e.g. `email`)
- Handles UTF-8 with BOM (`utf-8-sig`) cleanly for Excel compatibility

**Quickstart:**
```bash
python csv_cleaner.py --in examples/sample_contacts_dirty.csv --out cleaned_contacts.csv --dedup email
```

**Sample output:**
```text
Cleaned 3 rows -> cleaned_contacts.csv
```

---

### 3. Invoice CSV Summarizer (`invoice_csv_summarizer.py`)
Get an instant breakdown of your receivables (`Paid`, `Pending`, `Overdue`) from any invoice export CSV — handles `$` signs and comma-formatted numbers automatically.

**Quickstart:**
```bash
python invoice_csv_summarizer.py --in examples/sample_invoices.csv
```

**Sample output:**
```text
Paid        :    2 invoices | $1,745.00
Pending     :    2 invoices | $1,160.00
Overdue     :    1 invoices | $1,600.00
```

---

## Repository Structure

```text
free-2027-solopreneur-invoice-and-csv-tools/
├── index.html                        # Offline PDF Invoice Generator (GitHub Pages ready)
├── csv_cleaner.py                    # Zero-dependency CSV cleaner & deduplicator
├── invoice_csv_summarizer.py         # Invoice CSV status & revenue aggregator
├── examples/
│   ├── sample_contacts_dirty.csv     # Sample messy CSV for testing csv_cleaner.py
│   └── sample_invoices.csv           # Sample invoice ledger for testing invoice_csv_summarizer.py
├── LICENSE                           # MIT License
└── README.md
```

---

## Upgrade to the Complete 2027 Pro Systems (Instant Download)

Love these free utilities and want the full spreadsheets, executive decks, automation scripts, or audited B2B lead datasets ready to deploy today? Explore the complete **Catalog Desk Studio** collection on Payhip:

| Pro Kit | What's Inside | Price | Instant Checkout |
| :--- | :--- | :---: | :--- |
| **2027 Small Business Bookkeeping, P&L & Tax Prep System** | Full automated Excel/Sheets P&L ledger, quarterly tax prep calculator, cashflow dashboard + offline invoice generator | **$24.99** | [**Get Instant Access →**](https://payhip.com/b/72RDY) |
| **2027 Solopreneur AI Prompts & Python Automation Toolkit** | 50 battle-tested business AI prompt playbooks + production Python scripts (CSV cleaner, invoice summarizer, batch file renamer, site speed auditor) | **$12.99** | [**Get Instant Access →**](https://payhip.com/b/IqE79) |
| **2027 Personal Finance & OKR Dashboard** | Complete personal net-worth tracker, monthly budget, savings goals & quarterly OKR execution cockpit | **$14.99** | [**Get Instant Access →**](https://payhip.com/b/Vz3fB) |
| **2026 Executive Annual Review Deck & 2027 Roadmap Kit** | Board-ready annual review slide deck & 2027 strategic planning templates for founders and operators | **$19.99** | [**Get Instant Access →**](https://payhip.com/b/dmhCo) |
| **49 Audited US & CA Local Business Website Leads** | 49 manually audited US & Canadian local business leads with verified contact emails & actionable site audit notes | **$79.00** | [**Get Instant Access →**](https://payhip.com/b/7zoZD) |

- Browse all tools & templates: [**Catalog Desk Studio Store**](https://payhip.com/CatalogDeskStudio)
- Want to earn **50% commission** sharing these kits? [**Join the Free Affiliate Program →**](https://payhip.com/auth/register/af6b1ccb37556f2)

---

## License

MIT License — free for personal and commercial use. See [LICENSE](LICENSE).
