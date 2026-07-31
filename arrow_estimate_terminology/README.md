# Arrow Estimate Terminology for Odoo 19

A small Odoo 19 Community module that changes customer-facing and
internal draft sales terminology from **Quotation** to **Estimate**
without changing Odoo's underlying `sale.order` model or confirmation
workflow.

## What it changes

- Quotations menu and list action → Estimates
- Workflow ribbon:
  - Quotation → Estimate
  - Quotation Sent → Estimate Sent
  - Sales Order remains Sales Order
- Mark Quotation as Sent → Mark Estimate as Sent
- PDF title: Quotation # → Estimate #
- Quotation Date → Estimate Date
- Draft/sent PDF filename → Estimate - Sxxxxx.pdf
- Customer email actions:
  - Accept & Sign Estimate
  - Accept & Pay Estimate
  - Sign & Pay Estimate
  - View Estimate

## What it does not change

- The `sale.order` model
- Technical state values such as `draft`, `sent`, and `sale`
- Odoo's normal confirmation, invoicing, payment, or accounting logic
- Confirmed Sales Order terminology

## Compatibility

- Odoo 19 Community
- Depends on the standard `sale` module

## Installation

Clone the repository into an Odoo custom-addons directory:

```bash
git clone https://github.com/OWNER/arrow_estimate_terminology.git
```

Ensure the directory is included in Odoo's `addons_path`, update the
Apps list, and install **Arrow Estimate Terminology**.

For an already-installed copy, update the repository and upgrade the
module:

```bash
git pull
odoo -d DATABASE_NAME -u arrow_estimate_terminology --stop-after-init
```

Use the correct Odoo executable and configuration options for your
installation.

## License

LGPL-3.0-or-later
