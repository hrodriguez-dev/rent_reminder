# Rent Reminder Bot

A small automation that reads a tenant list from a Google Sheet and sends
WhatsApp rent reminders (via Twilio) to every tenant marked `Unpaid`. Built to
run as a scheduled job (e.g. cron) rather than a long-running process.

## How it works

1. `google_sheet_manager.py` — authenticates with a Google service account and
   reads all rows from a given spreadsheet/worksheet.
2. `whatsapp_notification_manager.py` — sends a pre-approved WhatsApp Content
   Template via Twilio, with tenant-specific variables filled in.
3. `main.py` — pulls the tenant rows, filters for `Unpaid`, and sends a
   reminder to each one. Each send is wrapped individually so one bad row
   (bad number, API error, etc.) doesn't stop the rest of the run.

## Setup

1. Clone the repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your own values.
3. Place your Google service account JSON credentials file in the project
   root (or point `GOOGLE_CREDENTIALS_PATH` at wherever you keep it) — **never
   commit this file**.
4. Your Google Sheet needs these columns, in this order:
   `Name | WhatsApp Number | Unit | Amount | Due Day | Payment Status`
5. Run manually:
   ```bash
   python main.py
   ```
   Or schedule it with cron for a recurring run, e.g. 9am on the 1st of every
   month:
   ```
   0 9 1 * *  /path/to/venv/bin/python /path/to/main.py
   ```

## Why templates, not free-form messages

WhatsApp requires any business-initiated message (i.e. one that isn't a reply
within a 24-hour window of the customer messaging first) to use a
**pre-approved Content Template**. Free-form text bodies aren't permitted in
this scenario. That's why the code uses `content_sid` + `content_variables`
rather than a plain message string — this is the correct permanent design,
not a workaround for Twilio's free trial.

## Known limitations

- **Trial Twilio accounts** can only send to numbers manually verified in the
  Twilio Console (Phone Numbers → Verified Caller IDs), and send from a
  shared sandbox number rather than a dedicated business number.
- **Template approval:** the WhatsApp template behind `CONTENT_SID` must be
  approved by Twilio/Meta before variables will populate correctly — pending
  or draft templates may render fallback text instead.
- **Content SID changes:** editing an existing template's wording in the
  Twilio Console creates a **new** Content SID (approved templates are
  immutable), so `CONTENT_SID` in `.env` needs to be updated any time the
  template copy changes.
- **Column positions:** tenant data is currently read by column index, so the
  sheet's column order must match what's documented above.

To send to real tenant numbers in production, upgrade to a paid Twilio
account and apply for an approved WhatsApp Business sender.

## Tech stack

Python · gspread · Google Sheets API · Twilio WhatsApp API · python-dotenv

## License

MIT — see [LICENSE](LICENSE).
