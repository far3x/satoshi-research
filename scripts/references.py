"""List the real-world services, places, currencies and tools Satoshi names in his own words.

Usage:  python -X utf8 -I scripts/references.py <repo root> [--print N [N ...]]

Writes 02-facts/references-he-used.md. Quoted lines from other people are excluded.
"""
import json
import re
import sys

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
ms = [json.loads(l) for l in open(ROOT + '/data/messages.jsonl', encoding='utf-8')]


def own(m):
    out, fence = [], False
    for ln in m['text'].split('\n'):
        if ln.strip().startswith('```'):
            fence = not fence
            continue
        if not fence and not ln.lstrip().startswith('>'):
            out.append(ln)
    return re.sub(r'\s+', ' ', '\n'.join(out))


sat = [(m, own(m)) for m in ms if m['is_satoshi'] and m['status'] == 'verified']

# (label, regex, case sensitive)
GROUPS = [
    ('Websites and online services', [
        ('eBay', r'\bebay', False), ('PayPal', r'paypal', False), ('Amazon', r'\bamazon', False),
        ('Craigslist', r'craigslist', False), ('Google', r'\bgoogle', False), ('Facebook', r'facebook', False),
        ('Wikipedia', r'wikipedia', False), ('Slashdot', r'slashdot', False), ('Usenet', r'usenet', False),
        ('Rapidshare', r'rapidshare', False), ('upload.ae', r'upload\.ae', False), ('YouTube', r'youtube', False),
        ('Skype', r'skype', False), ('WikiLeaks', r'wikileaks', False), ('Freenet', r'freenet', False),
        ('BitTorrent', r'bittorrent', False), ('Napster', r'napster', False), ('Gnutella', r'gnutella', False),
        ('SourceForge', r'sourceforge', False), ('Twitter', r'twitter', False),
    ]),
    ('Payment systems and money services', [
        ('credit card', r'credit card', False), ('gift card', r'gift card', False), ('debit card', r'debit card', False),
        ('Visa', r'\bVisa\b', True), ('MasterCard', r'mastercard', False), ('Western Union', r'western union', False),
        ('e-gold', r'e-gold', False), ('Liberty Reserve', r'liberty reserve', False), ('Pecunix', r'pecunix', False),
        ('WebMoney', r'webmoney', False), ('DigiCash', r'digicash', False), ('bank transfer', r'bank transfer', False),
        ('wire transfer', r'wire transfer', False), ('cheque', r'cheque', False), ('money order', r'money order', False),
        ('cash in the mail', r'cash in the mail', False), ('escrow', r'escrow', False),
    ]),
    ('Currencies and amounts', [
        ('$ sign with a number', r'\$ ?\d', True), ('USD', r'\bUSD\b', True), ('dollar', r'dollar', False),
        ('Euro / EUR', r'\beuros?\b|\bEUR\b', False), ('pound / GBP', r'\bpounds?\b|\bGBP\b', False), ('yen / JPY', r'\byen\b|\bJPY\b', False),
        ('cent', r'\bcents?\b', False), ('penny / pennies', r'\bpenn(y|ies)\b', False), ('nickel', r'\bnickels?\b', False),
        ('dime', r'\bdimes?\b', False),
    ]),
    ('Privacy and networking tools', [
        ('Tor', r'\bTOR\b|\bTor\b', True), ('VPN', r'\bVPNs?\b', True), ('proxy', r'prox(y|ies)', False), ('I2P', r'\bI2P\b', True),
        ('NAT', r'\bNAT\b', True), ('firewall', r'firewall', False),
    ]),
    ('Countries, regions and institutions', [
        ('US / USA / America', r'\bUSA?\b|\bU\.S\.|\bAmerica', True), ('Europe', r'\bEurope', True), ('UK / Britain', r'\bUK\b|\bBritain|\bBritish', True),
        ('Japan', r'\bJapan', True), ('China', r'\bChina|\bChinese', True), ('Germany', r'\bGerman', True),
        ('Finland', r'\bFinland|\bFinnish', True), ('Australia', r'\bAustralia', True), ('Canada', r'\bCanad', True),
        ('Russia', r'\bRussia', True), ('Iceland', r'\bIceland', True), ('Zimbabwe', r'\bZimbabwe', True),
        ('the Fed / Federal Reserve', r'\bthe Fed\b|Federal Reserve', True), ('central bank', r'central bank', False),
        ('government', r'government', False), ('IRS', r'\bIRS\b', True), ('SEC', r'\bSEC\b', True),
    ]),
    ('Software on his side', [
        ('Firefox', r'firefox', False), ('Internet Explorer', r'internet explorer|\bIE\b', True), ('Opera', r'\bOpera\b', True),
        ('Chrome', r'\bChrome\b', True), ('OpenOffice', r'openoffice', False), ('Thunderbird', r'thunderbird', False),
        ('Outlook', r'\bOutlook\b', True), ('Wine', r'\bWine\b', True), ('Ubuntu', r'ubuntu', False), ('Windows', r'\bWindows\b', True),
        ('Mac', r'\bMac\b|OSX|OS X', True),
    ]),
    ('Everyday things', [
        ('snack machine', r'snack machine', False), ('vending machine', r'vending machine', False), ('gas station', r'gas station', False),
        ('petrol', r'petrol', False), ('pizza', r'pizza', False), ('coffee', r'coffee', False), ('cell phone', r'cell ?phone', False),
        ('mobile phone', r'mobile phone', False), ('lottery', r'lottery', False), ('casino', r'casino', False),
        ('miles', r'\bmiles?\b', False), ('kilometres', r'\bkm\b|kilomet', False),
    ]),
]

L = ['# Things from the real world that he names', '',
     'Every service, payment system, currency, tool, place and everyday object Satoshi mentions in his own words, with how '
     'many of his %d verified messages use it and the first use. Generated by `scripts/references.py`. '
     'Text quoted from other people with ">" marks is excluded. A few of his emails forward someone else\'s message '
     'without quote marks (the Facebook and Slashdot rows are examples), so open the message before relying on a row. '
     'Terms with no mention are listed at the end of each group, because an absence can be as informative as a mention.'
     % len(sat), '']
for title, terms in GROUPS:
    L += ['## %s' % title, '', '| Term | Messages | First use | In his words |', '|---|---|---|---|']
    none = []
    for label, rx, cs in terms:
        r = re.compile(rx, 0 if cs else re.I)
        hits = [(m, x, r.search(x)) for m, x in sat]
        hits = [h for h in hits if h[2]]
        if not hits:
            none.append(label)
            continue
        m, x, h = hits[0]
        ex = x[max(0, h.start() - 70):h.end() + 90].replace('|', '/')
        ex = re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '[email address]', ex)
        L.append('| %s | %d | [#%04d](../%s), %s | "...%s..." |' % (label, len(hits), m['n'], m['file'],
                                                               (m['date_utc'] or m['date_local'])[:10], ex))
    L += ['', 'Never mentioned: %s.' % (', '.join(none) if none else 'none'), '']
open(ROOT + '/02-facts/references-he-used.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('written 02-facts/references-he-used.md')

if '--print' in sys.argv:
    want = [int(a) for a in sys.argv[sys.argv.index('--print') + 1:]]
    for m, x in sat:
        if m['n'] in want:
            print('\n#%04d %s %s\n%s' % (m['n'], (m['date_utc'] or m['date_local'])[:16], m['subject'], x[:1300]))
