"""NETAI customer emails. python build_emails.py
Writes templates/*.html (Jinja-ready: {{ variable }}) and previews/*.html (sample data filled in).
Source tokens look like [[name]]; they become {{ name }} in templates."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_URL = 'https://netainetwork.net/img/apple-touch-icon.png'
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
NAVY, INK, MUTED, LINE = '#0A0D18', '#0A0D18', '#5B6489', '#E6E9F4'
C = {'info': '#4F6AFF', 'ok': '#12A37A', 'wait': '#E8920C', 'bad': '#E5484D'}
TINT = {'info': '#EEF1FF', 'ok': '#E8F7F1', 'wait': '#FFF4E0', 'bad': '#FDECEC'}

# ---------------------------------------------------------------- parts
def p(t, style=''): return f'<p class="t-p" style="margin:0 0 16px;font-size:16px;line-height:26px;color:#3B4468;{style}">{t}</p>'
def h3(t): return f'<h3 class="t-h" style="margin:26px 0 10px;font-size:17px;line-height:24px;color:{INK};font-weight:700">{t}</h3>'

def button(label, url, kind='info'):
    col = C[kind]
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:26px 0 8px"><tr><td>'
            f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="{url}" style="height:50px;v-text-anchor:middle;width:240px" arcsize="22%" stroke="f" fillcolor="{col}"><w:anchorlock/><center style="color:#ffffff;font-family:Arial,sans-serif;font-size:16px;font-weight:bold">{label}</center></v:roundrect><![endif]-->'
            f'<!--[if !mso]><!--><a href="{url}" style="display:inline-block;background:{col};color:#ffffff;font-family:{FONT};font-size:16px;font-weight:700;line-height:20px;text-decoration:none;padding:15px 32px;border-radius:12px">{label}</a><!--<![endif]-->'
            f'</td></tr></table>')

def link(label, url): return f'<p style="margin:10px 0 0;font-size:14px;line-height:22px"><a href="{url}" style="color:{C["info"]};font-weight:600;text-decoration:none">{label} &rarr;</a></p>'

def amount(label, value, sub='', kind='info'):
    s = f'<div style="font-size:14px;line-height:20px;color:{MUTED};margin-top:6px">{sub}</div>' if sub else ''
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 22px"><tr><td class="panel" align="center" bgcolor="{TINT[kind]}" style="background:{TINT[kind]};border-radius:16px;padding:24px 16px">'
            f'<div style="font-size:12px;line-height:16px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:{MUTED}">{label}</div>'
            f'<div class="t-h" style="font-size:38px;line-height:46px;font-weight:800;letter-spacing:-.02em;color:{INK};margin-top:4px">{value}</div>{s}</td></tr></table>')

def details(rows, title=''):
    out = f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 22px;border:1px solid {LINE};border-radius:14px;border-collapse:separate;overflow:hidden" class="row-line">'
    if title: out += f'<tr><td colspan="2" class="panel" bgcolor="#F6F8FD" style="background:#F6F8FD;padding:12px 18px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:{MUTED}">{title}</td></tr>'
    for i, (k, v) in enumerate(rows):
        bt = f'border-top:1px solid {LINE};' if (i or title) else ''
        out += f'<tr><td class="row-line" style="{bt}padding:13px 18px;font-size:14px;line-height:20px;color:{MUTED}">{k}</td><td class="row-line t-h" align="right" style="{bt}padding:13px 18px;font-size:14px;line-height:20px;color:{INK};font-weight:600">{v}</td></tr>'
    return out + '</table>'

def callout(text, kind='info', title=''):
    t = f'<div class="t-h" style="font-weight:700;color:{INK};margin-bottom:4px">{title}</div>' if title else ''
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 20px"><tr><td class="panel t-p" bgcolor="{TINT[kind]}" style="background:{TINT[kind]};border-left:4px solid {C[kind]};border-radius:6px 12px 12px 6px;padding:16px 18px;font-size:14px;line-height:22px;color:#3B4468">{t}{text}</td></tr></table>')

def steps(items, kind='info'):
    out = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 10px">'
    for i, (t, d) in enumerate(items, 1):
        out += (f'<tr><td width="48" valign="top" style="padding:0 0 18px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" bgcolor="{C[kind]}" style="width:34px;height:34px;border-radius:17px;background:{C[kind]};color:#ffffff;font-size:15px;font-weight:700;line-height:34px">{i}</td></tr></table></td>'
                f'<td valign="top" style="padding:0 0 18px"><div class="t-h" style="font-size:16px;line-height:22px;font-weight:700;color:{INK}">{t}</div><div class="t-p" style="font-size:14px;line-height:22px;color:#3B4468;margin-top:2px">{d}</div></td></tr>')
    return out + '</table>'

def features(items):
    out = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 10px">'
    for ic, t, d in items:
        out += (f'<tr><td width="56" valign="top" style="padding:0 0 16px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" class="panel" bgcolor="#EEF1FF" style="width:44px;height:44px;border-radius:12px;background:#EEF1FF;font-size:20px;line-height:44px">{ic}</td></tr></table></td>'
                f'<td valign="top" style="padding:0 0 16px"><div class="t-h" style="font-size:16px;line-height:22px;font-weight:700;color:{INK}">{t}</div><div class="t-p" style="font-size:14px;line-height:22px;color:#3B4468;margin-top:2px">{d}</div></td></tr>')
    return out + '</table>'

RISK = callout('Crypto prices can rise and fall quickly, and you can lose money. Only use money you can afford to lose. Fees and limits apply.', 'wait')

# ---------------------------------------------------------------- shell
def shell(title, pill, kind, preheader, icon, kicker, headline, sub, body, prefs=False):
    col = C[kind]
    pref = ' Manage these emails in your wallet profile under notification preferences.' if prefs else ''
    return f'''<!doctype html>
<html lang="en-CA" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="color-scheme" content="light dark"><meta name="supported-color-schemes" content="light dark">
<title>{title}</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
body{{margin:0;padding:0;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}}
table{{border-collapse:collapse}} img{{border:0;outline:none;text-decoration:none}}
a{{color:{C["info"]}}}
@media only screen and (max-width:620px){{
 .wrap{{width:100%!important}} .pad{{padding-left:22px!important;padding-right:22px!important}}
 .hero-h{{font-size:27px!important;line-height:33px!important}} .no-m{{display:none!important}}
}}
@media (prefers-color-scheme:dark){{
 .bg-page{{background:#05070F!important}} .card{{background:#10152B!important}} .t-h{{color:#F4F6FF!important}} .t-p{{color:#C9CEE8!important}}
 .panel{{background:#171D3B!important}} .row-line{{border-color:#232A4D!important}}
}}
</style>
</head>
<body class="bg-page" style="margin:0;padding:0;background:#EEF1F8;font-family:{FONT}">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:transparent;font-size:1px;line-height:1px">{preheader}&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" class="bg-page" bgcolor="#EEF1F8" style="background:#EEF1F8"><tr><td align="center" style="padding:28px 12px">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px">
 <tr><td bgcolor="{NAVY}" class="pad" style="background:{NAVY};background-image:linear-gradient(160deg,#18214A 0%,{NAVY} 62%);border-radius:20px 20px 0 0;padding:26px 40px 0">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
   <td valign="middle"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td valign="middle"><img src="@@LOGO@@" width="36" height="36" alt="NETAI" style="display:block;border-radius:10px"></td><td valign="middle" style="padding-left:10px;font-size:19px;font-weight:800;letter-spacing:-.02em;color:#ffffff;font-family:{FONT}">NETAI</td></tr></table></td>
   <td align="right" valign="middle"><span style="display:inline-block;font-size:11px;line-height:14px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#ffffff;background:{col};padding:6px 12px;border-radius:99px">{pill}</span></td>
  </tr></table>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="padding:36px 0 40px">
   <table role="presentation" cellpadding="0" cellspacing="0"><tr><td align="center" bgcolor="{col}" style="width:60px;height:60px;border-radius:30px;background:{col};font-size:28px;line-height:60px;color:#ffffff;font-weight:700;text-align:center">{icon}</td></tr></table>
   <div style="margin-top:22px;font-size:12px;line-height:16px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#9FB0FF">{kicker}</div>
   <h1 class="hero-h" style="margin:8px 0 0;font-size:32px;line-height:38px;font-weight:800;letter-spacing:-.025em;color:#ffffff;font-family:{FONT}">{headline}</h1>
   <p style="margin:12px 0 0;font-size:16px;line-height:25px;color:#C9CEE8">{sub}</p>
  </td></tr></table>
 </td></tr>
 <tr><td class="card pad" bgcolor="#FFFFFF" style="background:#FFFFFF;padding:34px 40px 22px">
{body}
 </td></tr>
 <tr><td bgcolor="#0E1222" class="pad" style="background:#0E1222;border-radius:0 0 20px 20px;padding:26px 40px 30px">
  <table role="presentation" cellpadding="0" cellspacing="0"><tr>
   <td style="padding-right:18px;font-size:13px"><a href="[[site_url]]/help.html" style="color:#8DA0FF;text-decoration:none;font-weight:600">Help centre</a></td>
   <td style="padding-right:18px;font-size:13px"><a href="[[site_url]]/security.html" style="color:#8DA0FF;text-decoration:none;font-weight:600">Security</a></td>
   <td style="font-size:13px"><a href="mailto:[[support_email]]" style="color:#8DA0FF;text-decoration:none;font-weight:600">Contact us</a></td>
  </tr></table>
  <p style="margin:16px 0 0;font-size:12px;line-height:19px;color:#8F98BF">You are receiving this email because of activity on the NETAI account for [[email]].{pref} NETAI will never ask for your password by email.</p>
  <p style="margin:10px 0 0;font-size:12px;line-height:19px;color:#6F789D">Cryptocurrency values can rise and fall quickly, and you can lose some or all of your money. Nothing in this email is financial, investment or tax advice.</p>
  <p style="margin:10px 0 0;font-size:12px;line-height:19px;color:#6F789D">&copy; [[year]] NETAI. Made in Canada.</p>
 </td></tr>
</table>
</td></tr></table>
</body></html>'''

# ---------------------------------------------------------------- shared sample data
BASE = dict(email='jordan.lee@example.com', site_url='https://netainetwork.net', wallet_url='https://wallet.netainetwork.net', support_email='info@netcoinspromo.com', year='2026')
FEES = [('Trading fee', 'CA$0'), ('Minimum buy', 'CA$10'), ('Bank withdrawal', 'CA$0'), ('Crypto withdrawal', 'CA$0'), ('Interac withdrawal', 'CA$1.50')]
EMAILS = []
def add(slug, subject, group, sample, **kw):
    EMAILS.append(dict(slug=slug, subject=subject, group=group, sample=sample, html=shell(subject, **kw), prefs=kw.get('prefs', False)))

# ================= ACCOUNT =================
add('01-welcome', 'Welcome to NETAI', 'Account', {},
    pill='Welcome', kind='info', preheader='Your Canadian-dollar crypto wallet is ready.', icon='&#9733;', kicker='Welcome aboard', headline='Your NETAI wallet is ready', sub='Crypto, priced in Canadian dollars. Here is what you can do.',
    body=p('Hello,') + p('Your account for <strong>[[email]]</strong> is set up. NETAI is a Canadian-dollar crypto wallet. Here is what is inside:') +
    features([('&#127809;', 'Priced in CAD', 'Buy Bitcoin, Ethereum, Tether and BNB in Canadian dollars. No trading fees, from CA$10.'),
              ('&#128274;', 'Lock a balance', 'Choose 30, 60 or 90 days. Locked funds are released when your term ends.'),
              ('&#128176;', 'Withdraw your way', 'Bank transfer, Interac or crypto. Every withdrawal is reviewed before it is processed.'),
              ('&#128221;', 'Everything recorded', 'Your history shows every purchase, sale, transfer and withdrawal.')]) +
    button('Open your wallet', '[[wallet_url]]') + link('See the 5-step getting started guide', '[[site_url]]/help.html') + '<div style="height:20px"></div>' + RISK)

add('02-getting-started', 'Getting started with NETAI: 5 simple steps', 'Account', {},
    pill='Guide', kind='info', preheader='From sign-up to your first withdrawal, step by step.', icon='&#10148;', kicker='Getting started', headline='From sign-up to your first buy', sub='Five steps, in plain words.',
    body=p('You have already done step one. Here is the whole journey, so there are no surprises later.') +
    steps([('Create your account', 'Done. You signed up with <strong>[[email]]</strong>.'),
           ('Add Canadian dollars to your balance', 'Your balance is shown in CAD. The Help centre lists the ways to add funds.'),
           ('Buy your first coin', 'Pick Bitcoin, Ethereum, Tether or BNB and buy from CA$10. Prices are shown in Canadian dollars.'),
           ('Optional: lock a balance', 'Lock for 30, 60 or 90 days. We explain how locking works in a separate email.'),
           ('Withdraw when you want to', 'Unlocked funds can be withdrawn by bank transfer, Interac or crypto. Each request is reviewed first.')]) +
    details(FEES, 'What it costs') + p('Sending money to another person costs a little more. Fees and limits are always shown before you confirm.', 'font-size:14px;line-height:22px') +
    button('Open your wallet', '[[wallet_url]]') + RISK)

add('03-how-locking-works', 'How locking and profit credits work', 'Account', {},
    pill='Explainer', kind='info', preheader='What happens to your money when you lock it, in plain words.', icon='&#128274;', kicker='How it works', headline='How locking and profit credits work', sub='What happens, step by step, and what is not promised.',
    body=p('Locking is optional. Before you do it, here is exactly how it works.') +
    steps([('You choose a term', 'Pick 30, 60 or 90 days and the amount to lock. Locked funds cannot be withdrawn until the term ends.'),
           ('Profit credits are added', 'While a balance is locked, NETAI adds profit credits to your account. Each credit is calculated from your locked amount using a rate and period that NETAI sets for your account. Credits arrive as several small amounts through the day, and each one appears in your history.'),
           ('Your term ends', 'The funds unlock automatically and become available. You can withdraw them, buy crypto with them, or lock again.')]) +
    callout('Profit credits are set by NETAI for each account. They are not a forecast of crypto prices and they are not guaranteed. Rates and periods can differ between accounts and can change. Crypto you hold can still lose value.', 'wait', 'What to keep in mind') +
    button('Open your wallet', '[[wallet_url]]') + link('Read the full terms', '[[site_url]]/terms.html'))

add('04-password-changed', 'Your NETAI password was changed', 'Account', {'changed_at': 'Dec 10, 2026, 11:42 AM ET'},
    pill='Security', kind='info', preheader='Your password was just changed. If this was not you, act now.', icon='&#128273;', kicker='Security notice', headline='Your password was changed', sub='We are letting you know about this change to your account.',
    body=details([('Account', '[[email]]'), ('Changed', '[[changed_at]]')]) + p('If you made this change, you do not need to do anything.') +
    callout('If you did not change your password, contact us right away at <a href="mailto:[[support_email]]" style="color:#4F6AFF;font-weight:600">[[support_email]]</a> so we can help secure your account.', 'bad', 'Not you?') + button('Open your wallet', '[[wallet_url]]'))

add('05-password-reset', 'Reset your NETAI password', 'Account', {'reset_url': 'https://wallet.netainetwork.net/reset/abc123', 'expires_minutes': '30'},
    pill='Security', kind='info', preheader='Use this link to choose a new password.', icon='&#128273;', kicker='Password reset', headline='Choose a new password', sub='You asked to reset the password for your NETAI account.',
    body=p('Press the button to choose a new password. This link works for <strong>[[expires_minutes]] minutes</strong> and can be used once.') + button('Reset my password', '[[reset_url]]') +
    callout('If you did not ask for this, ignore this email. Your password stays the same. NETAI will never ask for your password by email.', 'wait') +
    p('Button not working? Copy this link into your browser:<br><span style="font-size:13px;word-break:break-all;color:#4F6AFF">[[reset_url]]</span>', 'font-size:14px;line-height:22px'))

# ================= TRADING =================
add('06-buy-receipt', 'You bought [[coin_name]]', 'Trading', {'coin_name': 'Bitcoin', 'coin': 'BTC', 'qty': '0.00071488', 'price': 'CA$139,872.41', 'total': 'CA$100.00', 'order_id': 'TX-20261210-4821', 'date': 'Dec 10, 2026, 11:20 AM ET'},
    pill='Receipt', kind='ok', preheader='Your purchase is complete.', icon='&#10003;', kicker='Purchase complete', headline='You bought [[coin_name]]', sub='Your purchase was completed at the price shown below.',
    body=amount('You received', '[[qty]] [[coin]]', 'for [[total]]', 'ok') +
    details([('Coin', '[[coin_name]] ([[coin]])'), ('Price per coin', '[[price]]'), ('Amount paid', '[[total]]'), ('Trading fee', 'CA$0.00'), ('Order number', '[[order_id]]'), ('Date', '[[date]]')], 'Receipt') +
    button('View in your wallet', '[[wallet_url]]', 'ok') + RISK)

add('07-sell-receipt', 'You sold [[coin_name]]', 'Trading', {'coin_name': 'Ethereum', 'coin': 'ETH', 'qty': '0.5000', 'price': 'CA$4,215.70', 'total': 'CA$2,107.85', 'order_id': 'TX-20261210-4822', 'date': 'Dec 10, 2026, 11:31 AM ET'},
    pill='Receipt', kind='ok', preheader='Your sale is complete and the proceeds are in your balance.', icon='&#10003;', kicker='Sale complete', headline='You sold [[coin_name]]', sub='The proceeds were added to your Canadian-dollar balance.',
    body=amount('Added to your balance', '[[total]]', 'from selling [[qty]] [[coin]]', 'ok') +
    details([('Coin', '[[coin_name]] ([[coin]])'), ('Price per coin', '[[price]]'), ('Proceeds', '[[total]]'), ('Trading fee', 'CA$0.00'), ('Order number', '[[order_id]]'), ('Date', '[[date]]')], 'Receipt') +
    button('View in your wallet', '[[wallet_url]]', 'ok') + RISK)

# ================= LOCKS =================
add('08-lock-started', 'Your CA$[[amount]] is locked for [[days]] days', 'Balance locks', {'amount': '1,000.00', 'days': '60', 'start': 'Dec 10, 2026', 'unlock': 'Feb 8, 2027'},
    pill='Lock', kind='info', preheader='Your balance is locked until [[unlock]].', icon='&#128274;', kicker='Balance locked', headline='Your balance is locked', sub='It stays locked until the date below.',
    body=amount('Locked amount', 'CA$[[amount]]', '[[days]]-day term', 'info') +
    details([('Term', '[[days]] days'), ('Locked on', '[[start]]'), ('Unlocks on', '[[unlock]]')], 'Lock details') +
    callout('Locked funds cannot be withdrawn before the unlock date. While they are locked, profit credits may be added to your account. They are set by NETAI for your account and are not guaranteed.', 'wait', 'Good to know') +
    button('See my locks', '[[wallet_url]]') + link('How locking works', '[[site_url]]/faq.html'))

add('09-unlock-reminder', 'Your lock ends in [[days_left]] days', 'Balance locks', {'days_left': '3', 'amount': '1,000.00', 'unlock': 'Feb 8, 2027'},
    pill='Reminder', kind='wait', preheader='Your locked balance is released on [[unlock]].', icon='&#9201;', kicker='Coming up', headline='Your lock ends in [[days_left]] days', sub='Here is what happens next.',
    body=amount('Unlocking on [[unlock]]', 'CA$[[amount]]', '', 'wait') +
    p('When the term ends, the funds unlock automatically. You will not need to do anything. After that you can:') +
    steps([('Withdraw', 'By bank transfer, Interac or crypto. Each request is reviewed first.'), ('Buy crypto', 'Use the funds to buy Bitcoin, Ethereum, Tether or BNB in CAD.'), ('Lock again', 'Choose a new 30, 60 or 90-day term.')], 'wait') +
    button('Open your wallet', '[[wallet_url]]', 'wait'), prefs=True)

add('10-funds-unlocked', 'Your funds are unlocked', 'Balance locks', {'amount': '1,000.00', 'term': '60-day', 'date': 'Feb 8, 2027'},
    pill='Unlocked', kind='ok', preheader='CA$[[amount]] is now available in your wallet.', icon='&#128275;', kicker='Term complete', headline='Your funds are unlocked', sub='Your [[term]] lock has ended.',
    body=amount('Now available', 'CA$[[amount]]', 'Unlocked on [[date]]', 'ok') +
    p('This amount is back in your available balance. You can withdraw it, buy crypto, or lock it again.') + button('Open your wallet', '[[wallet_url]]', 'ok') + RISK, prefs=True)

add('11-profit-credits', 'Profit credits added to your account today', 'Balance locks', {'count': '5', 'total': 'CA$4.82', 'locked': 'CA$1,000.00', 'date': 'Dec 10, 2026'},
    pill='Update', kind='ok', preheader='[[count]] profit credits totalling [[total]] were added today.', icon='&#43;', kicker='Daily summary', headline='Profit credits added today', sub='A summary of what was added to your account on [[date]].',
    body=amount('Added today', '[[total]]', '[[count]] credits', 'ok') +
    details([('Credits today', '[[count]]'), ('Total added', '[[total]]'), ('Locked balance', '[[locked]]'), ('Date', '[[date]]')], 'Summary') +
    callout('Profit credits are set by NETAI for your account. They are not guaranteed and can change. Each credit is listed in your history.', 'wait') + button('See my history', '[[wallet_url]]', 'ok'))

# ================= WITHDRAWALS =================
add('12-withdrawal-received', 'We received your withdrawal request', 'Withdrawals', {'amount': 'CA$250.00', 'fee': 'CA$1.50', 'deducted': 'CA$251.50', 'method': 'Interac', 'request_id': 'WD-20261210-0192', 'date': 'Dec 10, 2026, 12:05 PM ET'},
    pill='Pending', kind='wait', preheader='Your request is being reviewed.', icon='&#9201;', kicker='Under review', headline='Withdrawal request received', sub='Every withdrawal is reviewed before it is processed.',
    body=amount('Withdrawal amount', '[[amount]]', 'via [[method]]', 'wait') +
    details([('Method', '[[method]]'), ('Amount', '[[amount]]'), ('Fee', '[[fee]]'), ('Total taken from your balance', '[[deducted]]'), ('Request number', '[[request_id]]'), ('Status', 'Pending review'), ('Requested', '[[date]]')], 'Request') +
    callout('If a request is declined, the amount and the fee are returned to your balance in full. We will email you either way.', 'info', 'What happens next') + button('View request status', '[[wallet_url]]', 'wait'))

add('13-withdrawal-approved', 'Your withdrawal was approved', 'Withdrawals', {'amount': 'CA$250.00', 'method': 'Interac', 'request_id': 'WD-20261210-0192', 'date': 'Dec 10, 2026, 3:14 PM ET'},
    pill='Approved', kind='ok', preheader='Your withdrawal has been approved and is on its way.', icon='&#10003;', kicker='Approved', headline='Your withdrawal was approved', sub='We have approved your request and it is being sent.',
    body=amount('Approved', '[[amount]]', 'via [[method]]', 'ok') + details([('Method', '[[method]]'), ('Amount', '[[amount]]'), ('Request number', '[[request_id]]'), ('Approved', '[[date]]')], 'Withdrawal') +
    p('How long it takes to arrive depends on the method you chose. You can follow the request in your history.') + button('See my history', '[[wallet_url]]', 'ok'))

add('14-withdrawal-declined', 'Your withdrawal request was declined', 'Withdrawals', {'amount': 'CA$250.00', 'fee': 'CA$1.50', 'refund': 'CA$251.50', 'method': 'Interac', 'request_id': 'WD-20261210-0192', 'reason': 'We could not verify the payout details. Please check them and try again.', 'date': 'Dec 10, 2026, 3:14 PM ET'},
    pill='Declined', kind='bad', preheader='Your money was returned to your balance in full.', icon='&#10005;', kicker='Declined', headline='Your withdrawal was declined', sub='Your money has been returned to your balance in full.',
    body=amount('Returned to your balance', '[[refund]]', '[[amount]] plus [[fee]] fee', 'bad') + details([('Method', '[[method]]'), ('Request number', '[[request_id]]'), ('Reviewed', '[[date]]')], 'Request') +
    callout('[[reason]]', 'bad', 'Reason') + p('You are welcome to send a new request. If you have questions, reply to this email or contact <a href="mailto:[[support_email]]" style="color:#4F6AFF;font-weight:600">[[support_email]]</a>.') + button('Open your wallet', '[[wallet_url]]', 'info'))

# ================= TRANSFERS =================
add('15-transfer-requested', 'We received your transfer request', 'Transfers', {'amount': 'CA$100.00', 'fee': 'CA$1.50', 'deducted': 'CA$101.50', 'method': 'Interac', 'recipient': 'sam.taylor@example.com', 'request_id': 'TR-20261210-0077', 'date': 'Dec 10, 2026, 1:02 PM ET'},
    pill='Pending', kind='wait', preheader='Your transfer is being reviewed.', icon='&#8644;', kicker='Under review', headline='Transfer request received', sub='Transfers are reviewed before they are sent.',
    body=amount('Sending', '[[amount]]', 'to [[recipient]]', 'wait') +
    details([('To', '[[recipient]]'), ('Method', '[[method]]'), ('Amount', '[[amount]]'), ('Fee', '[[fee]]'), ('Total taken from your balance', '[[deducted]]'), ('Request number', '[[request_id]]'), ('Status', 'Pending review'), ('Requested', '[[date]]')], 'Transfer') +
    callout('If the transfer is declined, the amount and the fee are returned to your balance in full.', 'info') + button('View request status', '[[wallet_url]]', 'wait'), prefs=True)

add('16-transfer-approved', 'Your transfer was approved', 'Transfers', {'amount': 'CA$100.00', 'method': 'Interac', 'recipient': 'sam.taylor@example.com', 'request_id': 'TR-20261210-0077', 'date': 'Dec 10, 2026, 4:20 PM ET'},
    pill='Approved', kind='ok', preheader='Your transfer was approved and is on its way.', icon='&#10003;', kicker='Approved', headline='Your transfer was approved', sub='We approved it and it is being sent.',
    body=amount('Sent', '[[amount]]', 'to [[recipient]]', 'ok') + details([('To', '[[recipient]]'), ('Method', '[[method]]'), ('Amount', '[[amount]]'), ('Request number', '[[request_id]]'), ('Approved', '[[date]]')], 'Transfer') +
    button('See my history', '[[wallet_url]]', 'ok'), prefs=True)

add('17-transfer-declined', 'Your transfer request was declined', 'Transfers', {'amount': 'CA$100.00', 'fee': 'CA$1.50', 'refund': 'CA$101.50', 'recipient': 'sam.taylor@example.com', 'request_id': 'TR-20261210-0077', 'reason': 'We could not confirm the recipient details. Please check them and try again.', 'date': 'Dec 10, 2026, 4:20 PM ET'},
    pill='Declined', kind='bad', preheader='Your money was returned to your balance in full.', icon='&#10005;', kicker='Declined', headline='Your transfer was declined', sub='Your money has been returned to your balance in full.',
    body=amount('Returned to your balance', '[[refund]]', '[[amount]] plus [[fee]] fee', 'bad') + details([('To', '[[recipient]]'), ('Request number', '[[request_id]]'), ('Reviewed', '[[date]]')], 'Transfer') +
    callout('[[reason]]', 'bad', 'Reason') + button('Open your wallet', '[[wallet_url]]', 'info'), prefs=True)

add('18-money-received', 'You received [[amount]] on NETAI', 'Transfers', {'amount': 'CA$75.00', 'sender': 'sam.taylor@example.com', 'date': 'Dec 10, 2026, 4:45 PM ET'},
    pill='Received', kind='ok', preheader='[[amount]] was added to your balance.', icon='&#8601;', kicker='Money received', headline='You received [[amount]]', sub='It was added to your NETAI balance.',
    body=amount('Added to your balance', '[[amount]]', 'from [[sender]]', 'ok') + details([('From', '[[sender]]'), ('Amount', '[[amount]]'), ('Received', '[[date]]')], 'Transfer') +
    button('Open your wallet', '[[wallet_url]]', 'ok'), prefs=True)

# ---------------------------------------------------------------- write
def tokens(s): return re.sub(r'\[\[(\w+)\]\]', r'{{ \1 }}', s)
def fill(s, data):
    out = re.sub(r'\[\[(\w+)\]\]', lambda m: str(data[m.group(1)]), s)
    return out
os.makedirs(os.path.join(HERE, 'templates'), exist_ok=True); os.makedirs(os.path.join(HERE, 'previews'), exist_ok=True)
manifest = []
for e in EMAILS:
    data = dict(BASE); data.update(e['sample'])
    t = e['html'].replace('@@LOGO@@', LOGO_URL)
    open(os.path.join(HERE, 'templates', e['slug'] + '.html'), 'w').write(tokens(t))
    pv = fill(e['html'], data).replace('@@LOGO@@', 'file://' + os.path.join(HERE, 'assets', 'logo.png'))
    left = re.findall(r'\[\[\w+\]\]', pv); assert not left, (e['slug'], left)
    open(os.path.join(HERE, 'previews', e['slug'] + '.html'), 'w').write(pv)
    vars_ = sorted(set(re.findall(r'\[\[(\w+)\]\]', e['html'])))
    manifest.append(dict(slug=e['slug'], subject=tokens(e['subject']), group=e['group'], vars=vars_, prefs=e['prefs']))
json.dump(manifest, open(os.path.join(HERE, 'manifest.json'), 'w'), indent=1)
print('built', len(EMAILS), 'emails')
