"""Measure simple, checkable facts from the corpus and write 02-facts/measured-from-corpus.md.

Usage:  python -I scripts/measure.py <repo root> [--candidates]

Only Satoshi's own words are counted: quoted lines (starting with ">") are removed first.
Nothing here is interpretation. Every number can be recomputed from data/messages.jsonl.
"""
import collections
import csv
import datetime as dt
import json
import re
import sys

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
ms = [json.loads(l) for l in open(ROOT + '/data/messages.jsonl', encoding='utf-8')]
sat = [m for m in ms if m['is_satoshi'] and m['status'] == 'verified']
commits = [c for c in csv.DictReader(open(ROOT + '/data/commits.csv', encoding='utf-8')) if 'nakamoto' in c['author'].lower()]


def own_text(m):
    """Message text without quoted lines, code fences and 'Quote from' headers."""
    out = []
    fence = False
    for ln in m['text'].split('\n'):
        if ln.strip().startswith('```'):
            fence = not fence
            continue
        if fence or ln.lstrip().startswith('>'):
            continue
        out.append(ln)
    return '\n'.join(out)


def ts(m):
    return dt.datetime.strptime(m['date_utc'], '%Y-%m-%dT%H:%M:%SZ') if m['date_utc'] else None


L = []
w = L.append
w('# Measured from the corpus')
w('')
w('Numbers computed by `scripts/measure.py` from `data/messages.jsonl` (%d verified messages by Satoshi) and '
  '`data/commits.csv` (%d commits by `s_nakamoto`). These are measurements, not conclusions. '
  'Quoted text from other people is excluded from every language count.' % (len(sat), len(commits)))
w('')

# ---------------------------------------------------------------- volume
w('## 1. Volume by month')
w('')
by_month = collections.Counter()
by_month_c = collections.Counter()
for m in sat:
    d = ts(m) or dt.datetime.strptime(m['date_local'], '%Y-%m-%dT%H:%M:%S')
    by_month[d.strftime('%Y-%m')] += 1
for c in commits:
    by_month_c[c['date_utc'][:7]] += 1
months = []
d = dt.date(2008, 8, 1)
while d <= dt.date(2011, 4, 1):
    months.append(d.strftime('%Y-%m'))
    d = (d.replace(day=28) + dt.timedelta(days=5)).replace(day=1)
w('| Month | Messages | Code commits |')
w('|---|---|---|')
for mo in months:
    w('| %s | %d | %d |' % (mo, by_month.get(mo, 0), by_month_c.get(mo, 0)))
w('')
silent = [mo for mo in months if by_month.get(mo, 0) == 0 and by_month_c.get(mo, 0) == 0]
w('Months with no message and no commit at all: %s.' % (', '.join(silent) or 'none'))
w('')

# ---------------------------------------------------------------- gaps
allt = sorted((ts(m) or dt.datetime.strptime(m['date_local'], '%Y-%m-%dT%H:%M:%S'), 'message #%04d' % m['n']) for m in sat)
allt += [(dt.datetime.strptime(c['date_utc'], '%Y-%m-%d %H:%M:%S'), 'commit r%s' % c['rev']) for c in commits]
allt.sort()
gaps = sorted(((b[0] - a[0]).total_seconds() / 86400, a, b) for a, b in zip(allt, allt[1:]))[-10:]
w('## 2. Longest silences (no message and no commit)')
w('')
w('| Days | From | To |')
w('|---|---|---|')
for g, a, b in reversed(gaps):
    w('| %.0f | %s (%s) | %s (%s) |' % (g, a[0].strftime('%Y-%m-%d'), a[1], b[0].strftime('%Y-%m-%d'), b[1]))
w('')

# ---------------------------------------------------------------- hours
w('## 3. Hour of day (UTC)')
w('')
w('Only timestamps that are exact are used: forum posts (server time), emails with a full Date header, '
  'SourceForge list emails, and commits. The %d emails whose published copy shows only the recipient\'s clock are left out.'
  % sum(1 for m in sat if not m['date_utc'] or m['date_precision'] != 'exact'))
w('')
hours = collections.Counter()
hours_c = collections.Counter()
for m in sat:
    if m['date_utc'] and m['date_precision'] == 'exact':
        hours[ts(m).hour] += 1
for c in commits:
    hours_c[int(c['date_utc'][11:13])] += 1
tot = sum(hours.values())
totc = sum(hours_c.values())
w('| Hour (UTC) | Messages | Share | Commits | Bar |')
w('|---|---|---|---|---|')
for h in range(24):
    n = hours.get(h, 0)
    w('| %02d:00 | %d | %.1f%% | %d | %s |' % (h, n, 100.0 * n / tot, hours_c.get(h, 0), '#' * int(round(60.0 * n / max(hours.values())))))
w('')
quiet = sorted(range(24), key=lambda h: hours.get(h, 0))[:6]
w('Total: %d messages and %d commits with exact times. The six quietest hours for messages are %s UTC '
  '(%d messages, %.1f%% of the total).' % (tot, totc, ', '.join('%02d' % h for h in sorted(quiet)),
                                           sum(hours.get(h, 0) for h in quiet), 100.0 * sum(hours.get(h, 0) for h in quiet) / tot))
best = None
for start in range(24):
    win = [(start + i) % 24 for i in range(6)]
    n = sum(hours.get(h, 0) + hours_c.get(h, 0) for h in win)
    if best is None or n < best[0]:
        best = (n, start)
w('')
w('Quietest continuous six-hour window, messages and commits together: %02d:00 to %02d:00 UTC with %d of %d events (%.1f%%).'
  % (best[1], (best[1] + 6) % 24, best[0], tot + totc, 100.0 * best[0] / (tot + totc)))
w('')
w('That window in local time: %s.' % '; '.join(
    '%s %02d:00 to %02d:00' % (name, (best[1] + off) % 24, (best[1] + 6 + off) % 24)
    for name, off in (('US Pacific (UTC-8)', -8), ('US Eastern (UTC-5)', -5), ('UK (UTC+0)', 0), ('Central Europe (UTC+1)', 1),
                      ('Japan (UTC+9)', 9), ('Sydney (UTC+10)', 10))))
w('')
w('Daylight saving shifts local clocks by an hour for part of the year, so treat the local conversions as plus or minus one hour.')
w('')

# ---------------------------------------------------------------- season split
w('### Winter against summer')
w('')
w('If he lived somewhere with daylight saving time, his day should start one hour earlier in UTC during summer. '
  'Winter here means dates when both the US and Europe were on standard time, summer when both were on daylight time; '
  'the weeks in between are left out.')
w('')


def season(t):
    y, md = t.year, (t.month, t.day)
    if (11, 8) <= md or md <= (3, 7):
        return 'winter'
    if (4, 1) <= md <= (10, 24):
        return 'summer'
    return None


sh = {'winter': collections.Counter(), 'summer': collections.Counter()}
for m in sat:
    if m['date_utc'] and m['date_precision'] == 'exact':
        s = season(ts(m))
        if s:
            sh[s][ts(m).hour] += 1
for c in commits:
    t = dt.datetime.strptime(c['date_utc'], '%Y-%m-%d %H:%M:%S')
    s = season(t)
    if s:
        sh[s][t.hour] += 1
tw, tsu = sum(sh['winter'].values()), sum(sh['summer'].values())
w('| Hour (UTC) | Winter events | Winter share | Summer events | Summer share |')
w('|---|---|---|---|---|')
for h in range(24):
    w('| %02d:00 | %d | %.1f%% | %d | %.1f%% |' % (h, sh['winter'][h], 100.0 * sh['winter'][h] / tw, sh['summer'][h], 100.0 * sh['summer'][h] / tsu))
w('')


def quiet_window(c):
    best = None
    for start in range(24):
        n = sum(c[(start + i) % 24] for i in range(6))
        if best is None or n < best[0]:
            best = (n, start)
    return best


def first_busy(c, total):
    # first hour after the quiet window that holds at least 4 percent of the events
    n, start = quiet_window(c)
    for i in range(24):
        h = (start + 6 + i) % 24
        if 100.0 * c[h] / total >= 4.0:
            return h
    return None


for name, c, total in (('Winter', sh['winter'], tw), ('Summer', sh['summer'], tsu)):
    n, start = quiet_window(c)
    w('- **%s** (%d events): quietest six hours %02d:00 to %02d:00 UTC (%d events). First hour after it with at least 4%% of the activity: %02d:00 UTC.'
      % (name, total, start, (start + 6) % 24, n, first_busy(c, total)))
w('')
w('Events here are messages and commits with exact times.')
w('')

# ---------------------------------------------------------------- weekdays
wd = collections.Counter()
for m in sat:
    if m['date_utc'] and m['date_precision'] == 'exact':
        wd[ts(m).strftime('%A')] += 1
w('## 4. Day of week (UTC date)')
w('')
w('| Day | Messages | Share |')
w('|---|---|---|')
for day in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'):
    w('| %s | %d | %.1f%% |' % (day, wd[day], 100.0 * wd[day] / tot))
w('')

# ---------------------------------------------------------------- addresses and clocks
w('## 5. Addresses and the clock offset in his emails')
w('')
addr = collections.defaultdict(list)
for m in sat:
    a = re.search(r'[\w.+-]+@[\w.-]+', m['from_addr'] or '')
    if a:
        addr[a.group(0).lower()].append(m)
w('| Address | Messages | First | Last | Clock offsets seen in the Date header |')
w('|---|---|---|---|---|')
for a, lst in sorted(addr.items(), key=lambda x: min((ts(m) or dt.datetime(2099, 1, 1)) for m in x[1])):
    dts = sorted((ts(m) or dt.datetime.strptime(m['date_local'], '%Y-%m-%dT%H:%M:%S')) for m in lst)
    offs = collections.Counter(m['sender_tz_offset'] for m in lst if m['sender_tz_offset'] and m['group'] not in ('adam-back',))
    w('| `%s` | %d | %s | %s | %s |' % (a, len(lst), dts[0].strftime('%Y-%m-%d'), dts[-1].strftime('%Y-%m-%d'),
                                        ', '.join('`%s` x%d' % kv for kv in sorted(offs.items())) or 'not recorded'))
w('')
w('Addresses truncated by the SourceForge archive (`satoshi@vi...`) are the vistomail address. '
  'The Adam Back exhibit shows the offset of Adam Back\'s own mail program, so it is not counted here.')
w('')
w('**vistomail / anonymousspeech:** every header is `+0800`. The Received lines in the Trammell and Finney copies show the '
  'message being created on the provider\'s own server (`server123`, mailer "Chilkat Software Inc"), so `+0800` is the '
  'provider\'s server clock, not his computer.')
w('')
gmx = sorted((ts(m), m) for m in sat if 'gmx' in (m['from_addr'] or '') and m['sender_tz_offset'] and m['date_utc'])
w('**GMX:** %d emails carry a Date header written by his own mail program. The offset is `+0000` or `+0100` and nothing else. '
  'Switch points:' % len(gmx))
w('')
w('| Offset | First email with it | Last email with it | Emails |')
w('|---|---|---|---|')
runs = []
for t, m in gmx:
    if runs and runs[-1][0] == m['sender_tz_offset']:
        runs[-1][2] = (t, m)
        runs[-1][3] += 1
    else:
        runs.append([m['sender_tz_offset'], (t, m), (t, m), 1])
for off, a, b, n in runs:
    w('| `%s` | %s (#%04d) | %s (#%04d) | %d |' % (off, a[0].strftime('%Y-%m-%d'), a[1]['n'], b[0].strftime('%Y-%m-%d'), b[1]['n'], n))
w('')
w('For comparison, clocks in the UK, Ireland and Portugal were on `+0100` from 29 March to 25 October 2009 and from '
  '28 March to 31 October 2010. US daylight time ran 8 March to 1 November 2009 and 14 March to 7 November 2010.')


def in_range(t, a, b):
    return a <= t < b


eu = [(dt.datetime(2009, 3, 29, 1), dt.datetime(2009, 10, 25, 1)), (dt.datetime(2010, 3, 28, 1), dt.datetime(2010, 10, 31, 1))]
ok = bad = 0
for t, m in gmx:
    summer = any(in_range(t, a, b) for a, b in eu)
    if (m['sender_tz_offset'] == '+0100') == summer:
        ok += 1
    else:
        bad += 1
w('')
w('Checked against the UK calendar: %d of %d emails have the offset the UK calendar predicts, %d do not.' % (ok, ok + bad, bad))
window = [(t, m) for t, m in gmx if in_range(t, dt.datetime(2009, 10, 25, 1), dt.datetime(2009, 11, 1, 6))
          or in_range(t, dt.datetime(2010, 10, 31, 1), dt.datetime(2010, 11, 7, 6))
          or in_range(t, dt.datetime(2009, 3, 8, 7), dt.datetime(2009, 3, 29, 1))
          or in_range(t, dt.datetime(2010, 3, 14, 7), dt.datetime(2010, 3, 28, 1))]
w('')
if window:
    w('Emails sent in the weeks when UK and US clocks disagree (these tell the two calendars apart):')
    w('')
    for t, m in window:
        w('- #%04d, %s UTC, offset `%s`' % (m['n'], t.strftime('%Y-%m-%d %H:%M'), m['sender_tz_offset']))
else:
    w('No GMX email falls in the weeks when UK and US clocks disagree.')
w('')
mid = [m for m in sat if m['message_id'] and 'gmx' in m['message_id']]
if mid:
    w('**Message-IDs on GMX emails** (public list copies only): %s. The first block is the send time as a hexadecimal Unix '
      'timestamp, the pattern Mozilla mail programs (Thunderbird, SeaMonkey) generate. This is a format match, not proof of the program.'
      % ', '.join('`%s` (#%04d)' % (m['message_id'].strip('<>'), m['n']) for m in mid[:5]))
    w('')

# ---------------------------------------------------------------- spelling
w('## 6. Spelling: British against American forms')
w('')
text = '\n'.join(own_text(m) for m in sat)
low = text.lower()
PAIRS = [
    ('colour', 'color'), ('favour', 'favor'), ('behaviour', 'behavior'), ('neighbour', 'neighbor'), ('honour', 'honor'),
    ('labour', 'labor'), ('flavour', 'flavor'), ('rumour', 'rumor'),
    ('optimis', 'optimiz'), ('realis', 'realiz'), ('organis', 'organiz'), ('recognis', 'recogniz'), ('formalis', 'formaliz'),
    ('minimis', 'minimiz'), ('maximis', 'maximiz'), ('initialis', 'initializ'), ('serialis', 'serializ'), ('synchronis', 'synchroniz'),
    ('centralis', 'centraliz'), ('analys', 'analyz'), ('apologis', 'apologiz'), ('characteris', 'characteriz'),
    ('modelling', 'modeling'), ('cancell', 'cancel(?!l)'), ('travell', 'travel(?!l)'), ('labell', 'label(?!l)'),
    ('centre', 'center'), ('defence', 'defense'), ('licence', 'license'), ('cheque', r'check(?!sum|point|box|ed out)'),
    ('grey', 'gray'), ('programme\\b', 'program\\b'), ('maths\\b', 'math\\b'), ('whilst', 'while'), ('amongst', 'among\\b'),
    ('learnt', 'learned'), ('spelt', 'spelled'), ('got\\b', 'gotten'), ('catalogue', 'catalog\\b'), ('dialogue', 'dialog\\b'),
    ('judgement', 'judgment'), ('ageing', 'aging'), ('sceptic', 'skeptic'), ('plough', 'plow'), ('aluminium', 'aluminum'),
]
w('| British form | Count | American form | Count |')
w('|---|---|---|---|')
tb = ta = 0
for b, a in PAIRS:
    nb = len(re.findall(r'\b' + b, low))
    na = len(re.findall(r'\b' + a, low))
    if nb or na:
        w('| %s | %d | %s | %d |' % (b.replace('\\b', ''), nb, re.sub(r'\(\?!.*?\)|\\b', '', a), na))
    if b not in ('got\\b', 'whilst', 'amongst', 'cheque'):
        tb += nb
        ta += na
w('')
w('Stems are matched at the start of a word ("optimis" counts optimise, optimised, optimisation). "got / gotten", '
  '"while / whilst" and "check / cheque" are shown for reference only since the first form is normal in both dialects.')
w('')
PHR = ['bloody', 'cheers', 'rubbish', 'fortnight', 'lorry', 'petrol', 'mobile phone', 'cell phone',
       'pence', 'quid', 'dollars?', 'pounds?\\b', 'euros?\\b', 'yen\\b', 'cents?\\b', 'gotta', 'gonna', 'wanna', "y'all",
       'neat\\b', 'awesome', 'cool\\b', 'brilliant', 'clever', 'sweet\\b', 'hmm+', 'heh', 'lol', 'd\'oh', 'yikes', 'wow']
w('**Words and phrases with a regional or personal flavour:**')
w('')
w('| Word | Count | Example (message) |')
w('|---|---|---|')
for p in PHR:
    hits = []
    for m in sat:
        for mm in re.finditer(r'\b' + p, own_text(m), re.I):
            hits.append((m, mm))
    if hits:
        m, mm = hits[0]
        t = own_text(m)
        s = max(0, mm.start() - 50)
        ex = re.sub(r'\s+', ' ', t[s:mm.end() + 50]).replace('|', '/')
        w('| %s | %d | "...%s..." (#%04d) |' % (re.sub(r'\\b|\?|\+', '', p), len(hits), ex, m['n']))
w('')

# ---------------------------------------------------------------- spacing
w('## 7. Spaces after a sentence')
w('')
w('| Channel | Sentence ends followed by two spaces | by one space | Share with two |')
w('|---|---|---|---|')
groups = collections.OrderedDict()
for m in sat:
    g = {'bitcointalk': 'BitcoinTalk posts', 'p2pfoundation': 'P2P Foundation posts'}.get(m['group'])
    if not g:
        g = 'Emails from vistomail' if 'vistomail' in (m['from_addr'] or '') or 'anonymousspeech' in (m['from_addr'] or '') or 'satoshi@vi' in (m['from_addr'] or '') \
            else ('Emails from GMX' if 'gmx' in (m['from_addr'] or '') else 'Other emails')
    groups.setdefault(g, []).append(m)
t2 = t1 = 0
for g, lst in groups.items():
    two = one = 0
    for m in lst:
        t = own_text(m)
        two += len(re.findall(r'[a-z\)][.!?]  [A-Z]', t))
        one += len(re.findall(r'[a-z\)][.!?] [A-Z]', t))
    t2 += two
    t1 += one
    if two + one:
        w('| %s | %d | %d | %.1f%% |' % (g, two, one, 100.0 * two / (two + one)))
w('| **All** | %d | %d | %.1f%% |' % (t2, t1, 100.0 * t2 / (t2 + t1)))
w('')
w('Only sentence ends inside a line are counted (lowercase letter, punctuation, spaces, capital letter). '
  'Two rows say nothing about his typing: the P2P Foundation site collapses repeated spaces, and "Other emails" are '
  'copies retyped or pasted by the recipients (Adam Back exhibit, Wei Dai, Jon Matonis, Laszlo Hanyecz, Gavin Andresen).')
w('')

# ---------------------------------------------------------------- sign-offs
w('## 8. How he signed')
w('')
sig = collections.Counter()
for m in sat:
    t = own_text(m).rstrip()
    last = [l.strip() for l in t.split('\n') if l.strip()][-3:]
    for l in last:
        if re.fullmatch(r'(Satoshi( Nakamoto)?|SN|satoshi|S\.?)', l):
            sig[(m['group'] in ('bitcointalk', 'p2pfoundation') and 'forum' or 'email', l)] += 1
            break
    else:
        sig[(m['group'] in ('bitcointalk', 'p2pfoundation') and 'forum' or 'email', '(no name at the end)')] += 1
w('| Where | Sign-off | Messages |')
w('|---|---|---|')
for (where, s), n in sorted(sig.items(), key=lambda x: (x[0][0], -x[1])):
    w('| %s | %s | %d |' % (where, s, n))
w('')

open(ROOT + '/02-facts/measured-from-corpus.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('written 02-facts/measured-from-corpus.md', len(L), 'lines')

# ---------------------------------------------------------------- candidate self-statements for manual review
if '--candidates' in sys.argv:
    PAT = re.compile(
        r"\b(years? ago|for years|since 200\d|in 200\d|19\d\d|when I (was|first|originally|started)|I (was|used to|grew|live|lived|work|worked|studied|learned|remember|researched|started|began|wrote|designed|coded|spent)\b|"
        r"my (job|work|day|time|background|experience|country|computer|machine|laptop|pc|connection|isp|bank|wife|family|own|english|writing|native|first|other|real)\b|"
        r"I'?m (not|a|an|busy|better|no|afraid|sorry|just|only|still|away|back|used)\b|I don't (have|know|use|own|live)|I (haven't|have never|never|can't|couldn't) |"
        r"busy|other (things|work|commitments)|day job|full time|part time|spare time|weekend|holiday|vacation|christmas|sleep|bed|tired|"
        r"lawyer|legal|japan|japanese|english|american|british|europe|usa?\b|u\.s\.|uk\b|london|california|time ?zone|\bgmt\b|\butc\b|\best\b|\bpst\b|"
        r"windows|linux|ubuntu|mac\b|visual c|msvc|mingw|vc6|vc8|compiler|my (code|coding|style)|"
        r"anonymous|pseudonym|identity|myself|personal|privacy|tor\b|proxy|paypal|credit card|donat)", re.I)
    out = []
    for m in sat:
        t = own_text(m)
        for s in re.split(r'(?<=[.!?])\s+|\n{2,}', t):
            s1 = re.sub(r'\s+', ' ', s).strip()
            if 20 < len(s1) < 500 and re.search(r"\bI\b|\bI'|\bmy\b|\bme\b", s1) and PAT.search(s1):
                out.append('#%04d %s | %s' % (m['n'], (m['date_utc'] or m['date_local'])[:10], s1))
    open(ROOT + '/data/self_statement_candidates.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('candidates', len(out))
