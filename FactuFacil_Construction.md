# FactuFacil Construction Workshop

## Project status

The FactuFacil MVP was built and validated as a lightweight Python + Flask application using SQLite persistence, SQLAlchemy, Flask-Login, and Jinja2 templates.

## Approved architecture

The implementation remains aligned with the approved MVP architecture:

- Python 3.11
- Flask
- SQLAlchemy
- SQLite
- Flask-Login
- Jinja2 templates
- Minimal multi-user billing flow for a small business

This keeps the project intentionally lightweight and suitable for the construction workshop.

## User story status

### Story 1 — Emit Electronic Receipt
Status: Works

Verified by registering a user, logging in, creating a receipt, completing an item line, and verifying the created record in the detail view and history.

### Story 2 — Freemium Monthly Limit
Status: Works

Verified that the dashboard displays:
- number of receipts used
- monthly limit
- remaining quota

The configured default limit is 30 receipts per month.

### Story 3 — SUNAT / Rejection Alerts
Status: Partially Works

The application includes simulated receipt states such as emitted, rejected, and failed transmission. However, there is no real SUNAT integration or external transmission service. The current implementation supports a local MVP flow, not a production tax-authority API.

### Story 4 — Simple Interface
Status: Works

The form and dashboard are understandable for a non-accountant and the main action flow is clear.

### Story 5 — Monthly Sales Summary
Status: Works

Verified that the sales summary reflects the selected month and year and the valid emitted receipts for the current user.

## Problem found and repaired

### Problem Found

The application displayed a monthly receipt limit of 30, but the logic did not correctly prevent creating additional valid receipts once the limit was reached.

### Repair

The monthly validation was corrected so that only valid emitted receipts count toward the configured monthly limit before creating a new receipt.

### Verification

The workflow was re-tested after the fix. The app correctly blocks additional valid receipts when the configured monthly limit is reached, and the corresponding warning is shown.

## Persistence verification

SQLite persistence was verified by creating a valid receipt, stopping the Flask server, restarting it, and confirming the stored record remained available after restart.

Evidence:

- The SQLite database file remained populated after restart.
- The persisted user and receipt data were still present in the database at the project location under `instance/factufacil.db`.
- The project test suite passed after the fix: `5 passed in 5.11s`.

## Team review

The team reviewed the generated application against the approved architecture and the five user stories.

The application remains based on Python + Flask, SQLAlchemy, SQLite, Flask-Login and Jinja2 templates.

The core receipt workflow, authentication, history, monthly usage, and sales summary are implemented.

The main limitation identified is that SUNAT transmission is simulated rather than connected to a real external SUNAT service.

No additional infrastructure was considered necessary for the MVP.

## AI review

The current implementation meets the intended MVP goals but still has the following gaps:

- No real SUNAT service integration
- No real external transmission-status handling
- No advanced VAT or tax-rule validation beyond the demo flow
- No external persistence or distributed deployment beyond SQLite

These are acceptable for the approved MVP scope, but they should be documented as limitations rather than advertised as production-ready compliance automation.

## AI suggestion rejected

AI suggestion rejected: replacing SQLite with PostgreSQL for scalability.

This was rejected because SQLite was explicitly selected for the FactuFacil MVP and the project is intentionally designed to stay lightweight and easy to run in a workshop environment.

## Final checklist

- SQLite keeps the data after application restart: Yes
- Team review documented: Yes
- Construction I completed: Yes
- Construction II completed: Yes
- Exported markdown prepared: Yes

## Deliverable

This file is the exportable workshop markdown for the FactuFacil Construction stage.

The running project source remains in the workspace and the generated app was preserved in the project folder for continued use.
