# NETAI customer emails

18 email templates, built for Gmail, Apple Mail, Outlook (including Outlook desktop buttons) and mobile. Table-based layout, inline styles, 600px wide, dark-mode aware.

## Files
- `templates/*.html`: the real templates. Variables are written as `{{ name }}` (Jinja, what Flask uses).
- `previews/*.html` and `.png`: the same emails with sample data filled in (open `index.html` to browse them).
- `build_emails.py`: regenerates everything. Change copy there, run `python3 build_emails.py`.
- `assets/logo.png`: the logo used in previews. Templates load it from https://netainetwork.net/img/apple-touch-icon.png, so that file must stay public.

## Variables used by every email
`email` (customer email), `site_url` (https://netainetwork.net), `wallet_url` (where the main button goes; use https://wallet.netainetwork.net, or a deeper link), `support_email`, `year`.

## The emails
| File | Subject | Group | Extra variables | Respect notification setting |
|---|---|---|---|---|
| 01-welcome | Welcome to NETAI | Account | - |  |
| 02-getting-started | Getting started with NETAI: 5 simple steps | Account | - |  |
| 03-how-locking-works | How locking and profit credits work | Account | - |  |
| 04-password-changed | Your NETAI password was changed | Account | `changed_at` |  |
| 05-password-reset | Reset your NETAI password | Account | `expires_minutes`, `reset_url` |  |
| 06-buy-receipt | You bought {{ coin_name }} | Trading | `coin`, `coin_name`, `date`, `order_id`, `price`, `qty`, `total` |  |
| 07-sell-receipt | You sold {{ coin_name }} | Trading | `coin`, `coin_name`, `date`, `order_id`, `price`, `qty`, `total` |  |
| 08-lock-started | Your CA${{ amount }} is locked for {{ days }} days | Balance locks | `amount`, `days`, `start`, `unlock` |  |
| 09-unlock-reminder | Your lock ends in {{ days_left }} days | Balance locks | `amount`, `days_left`, `unlock` | yes |
| 10-funds-unlocked | Your funds are unlocked | Balance locks | `amount`, `date`, `term` | yes |
| 11-profit-credits | Profit credits added to your account today | Balance locks | `count`, `date`, `locked`, `total` |  |
| 12-withdrawal-received | We received your withdrawal request | Withdrawals | `amount`, `date`, `deducted`, `fee`, `method`, `request_id` |  |
| 13-withdrawal-approved | Your withdrawal was approved | Withdrawals | `amount`, `date`, `method`, `request_id` |  |
| 14-withdrawal-declined | Your withdrawal request was declined | Withdrawals | `amount`, `date`, `fee`, `method`, `reason`, `refund`, `request_id` |  |
| 15-transfer-requested | We received your transfer request | Transfers | `amount`, `date`, `deducted`, `fee`, `method`, `recipient`, `request_id` | yes |
| 16-transfer-approved | Your transfer was approved | Transfers | `amount`, `date`, `method`, `recipient`, `request_id` | yes |
| 17-transfer-declined | Your transfer request was declined | Transfers | `amount`, `date`, `fee`, `reason`, `recipient`, `refund`, `request_id` | yes |
| 18-money-received | You received {{ amount }} on NETAI | Transfers | `amount`, `date`, `sender` | yes |

"Respect notification setting" means the email mentions notification preferences. Your user model has `unlock_notifications`, `transfer_notifications` and `email_notifications` (default False). Only send those emails when the matching setting is on. Welcome, security and withdrawal emails should always be sent.

## Sending from Flask (minimal)
```python
from flask import render_template
import smtplib
from email.message import EmailMessage

def send_html(to, subject, template, **ctx):
    base = dict(email=to, site_url='https://netainetwork.net', wallet_url='https://wallet.netainetwork.net',
                support_email='info@netcoinspromo.com', year=2026)
    html = render_template('emails/' + template, **base, **ctx)
    msg = EmailMessage(); msg['To'] = to; msg['From'] = 'NETAI <no-reply@netainetwork.net>'; msg['Subject'] = subject
    msg.set_content('Open this email in an HTML-capable mail app.'); msg.add_alternative(html, subtype='html')
    with smtplib.SMTP_SSL(SMTP_HOST, 465) as s: s.login(SMTP_USER, SMTP_PASS); s.send_message(msg)
```
Copy `templates/*.html` into your Flask `templates/emails/` folder. Before sending real email, set up SPF, DKIM and DMARC on netainetwork.net, otherwise Gmail and Outlook will send these to spam.

## Things to confirm
- Email 05 (password reset) needs a reset route in the wallet. If the app has none yet, skip that email.
- Email 03 describes profit credits the way the wallet code works (set per account by NETAI, based on the locked amount, several small credits a day, not guaranteed). Check that wording matches your terms.
- Email 11 is a daily summary so customers do not get five emails a day.
- Email 02 says the Help centre lists the ways to add funds. Change that line if you want to name the methods.
