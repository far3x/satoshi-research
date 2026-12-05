"""Build the unified Satoshi message corpus from the raw sources.

Usage (isolated mode, raw files are untrusted input):
    python -I scripts/build_corpus.py <repo root>

Reads   raw/nakamoto-institute/*.json and raw/lugaxker-nakamoto-archive/**
Writes  01-messages/**  and  data/messages.jsonl, data/messages.csv, data/commits.csv

Every Satoshi-authored message gets a number (#0001 = earliest). Messages written by
other people are kept as context inside the private threads and are not numbered.
"""
import collections
import csv
import datetime as dt
import email
import email.policy
import email.utils
import gzip
import html
import json
import os
import re
import shutil
import sys
import tarfile
import zipfile
from html.parser import HTMLParser

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
RAW_L = ROOT + '/raw/lugaxker-nakamoto-archive'
RAW_N = ROOT + '/raw/nakamoto-institute'
RAW_X = ROOT + '/raw/extra'
OUT = ROOT + '/01-messages'
UTC = dt.timezone.utc
VERBOSE = '--verbose' in sys.argv

msgs = []


def add(**k):
    k.setdefault('status', 'verified')
    k.setdefault('is_satoshi', False)
    for f in ('to', 'subject', 'date_raw', 'tz', 'from_addr', 'message_id', 'mailer', 'url',
              'source', 'note', 'headers', 'thread'):
        k.setdefault(f, '')
    k.setdefault('dt_utc', None)
    k.setdefault('dt_local', None)
    k.setdefault('precision', 'exact')
    k.setdefault('fmt', 'plain')
    k.setdefault('order', len(msgs))
    msgs.append(k)
    return k


def read(path, enc='utf-8'):
    with open(path, encoding=enc, errors='replace') as f:
        return f.read()


def parse_rfc_date(s):
    """Return (aware datetime in UTC, offset string) or (None, '')."""
    try:
        d = email.utils.parsedate_to_datetime(s)
    except Exception:
        return None, ''
    if d is None:
        return None, ''
    if d.tzinfo is None:   # "-0000": time is UTC, sender zone not stated
        return d.replace(tzinfo=UTC), ''
    off = d.utcoffset()
    mins = int(off.total_seconds() // 60)
    sign = '+' if mins >= 0 else '-'
    offs = '%s%02d%02d' % (sign, abs(mins) // 60, abs(mins) % 60)
    return d.astimezone(UTC), offs


def clean_blank(lines):
    out = []
    blank = 0
    for ln in lines:
        if ln.strip('> ').strip() == '':
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        out.append(ln)
    while out and out[0].strip('> ').strip() == '':
        out.pop(0)
    while out and out[-1].strip('> ').strip() == '':
        out.pop()
    return out


# --------------------------------------------------------------------------- HTML to text
class Html2Text(HTMLParser):
    """Small HTML to text converter that keeps quote depth and exact spacing."""

    def __init__(self, forum=False):
        super().__init__(convert_charrefs=True)
        self.forum = forum
        self.lines = []
        self.cur = ''
        self.depth = 0
        self.divs = []
        self.in_qh = False
        self.in_a = False
        self.a_text = ''
        self.a_href = ''
        self.code = 0
        self.skip = 0
        self.classes = collections.Counter()

    def nl(self, force=False):
        s = self.cur
        self.cur = ''
        if not self.code:
            s = s.strip(' \n\t')
        s = s.replace('\xa0', ' ').rstrip()
        if s == '' and not force:
            return
        self.lines.append('> ' * self.depth + s if s else ('>' * self.depth))

    def put(self, s):
        if self.skip:
            return
        if self.in_a:
            self.a_text += s
        else:
            self.cur += s

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'br':
            self.nl(force=True)
        elif tag == 'div':
            c = (a.get('class') or '').strip()
            self.classes[c] += 1
            self.nl()
            if c == 'quote':
                self.depth += 1
            elif c == 'quoteheader':
                self.depth += 1
                self.in_qh = True
            elif c == 'code':
                self.lines.append('> ' * self.depth + '```')
                self.code += 1
            elif c == 'codeheader':
                self.skip += 1
            self.divs.append(c)
        elif tag == 'blockquote':
            self.nl()
            self.depth += 1
        elif tag in ('p', 'tr', 'table', 'ul', 'ol', 'pre', 'hr'):
            self.nl()
            if tag == 'hr':
                self.lines.append('> ' * self.depth + '----')
        elif tag == 'li':
            self.nl()
            self.put('- ')
        elif tag == 'a':
            self.in_a = True
            self.a_text = ''
            self.a_href = a.get('href') or ''
        elif tag in ('b', 'strong') and self.forum and not self.in_qh:
            self.put('**')
        elif tag in ('i', 'em') and self.forum and not self.in_qh:
            self.put('*')
        elif tag == 'del' and self.forum:
            self.put('~~')
        elif tag == 'tt' and self.forum:
            self.put('`')
        elif tag == 'img':
            alt = a.get('alt') or ''
            if alt:
                self.put('[%s]' % alt)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == 'div':
            self.nl()
            c = self.divs.pop() if self.divs else ''
            if c == 'quote':
                self.depth = max(0, self.depth - 1)
            elif c == 'quoteheader':
                if self.lines:
                    # make the header line bold
                    last = self.lines[-1]
                    pre = '> ' * self.depth
                    if last.startswith(pre) and last[len(pre):].strip():
                        self.lines[-1] = pre + '**' + last[len(pre):].strip() + '**'
                self.depth = max(0, self.depth - 1)
                self.in_qh = False
            elif c == 'code':
                self.code = max(0, self.code - 1)
                self.lines.append('> ' * self.depth + '```')
            elif c == 'codeheader':
                self.skip = max(0, self.skip - 1)
        elif tag == 'blockquote':
            self.nl()
            self.depth = max(0, self.depth - 1)
        elif tag in ('p', 'tr', 'table', 'ul', 'ol', 'pre'):
            self.nl()
        elif tag == 'a':
            self.in_a = False
            t, h = self.a_text, self.a_href
            if self.in_qh or not h or h.startswith('mailto:') or t.strip() == h.strip() \
                    or t.strip().rstrip('/') == h.strip().rstrip('/'):
                self.put(t)
            elif self.forum:
                self.put('[%s](%s)' % (t, h))
            else:
                self.put(t)
        elif tag in ('b', 'strong') and self.forum and not self.in_qh:
            self.put('**')
        elif tag in ('i', 'em') and self.forum and not self.in_qh:
            self.put('*')
        elif tag == 'del' and self.forum:
            self.put('~~')
        elif tag == 'tt' and self.forum:
            self.put('`')

    def handle_data(self, data):
        if not self.code:
            data = data.replace('\r', '').replace('\n', ' ')
        self.put(data)

    def text(self):
        self.nl()
        return '\n'.join(clean_blank(self.lines))


def html2text(s, forum=False):
    p = Html2Text(forum=forum)
    p.feed(s)
    p.close()
    return p.text(), p.classes


# --------------------------------------------------------------------------- forums (SNI)
def load_forums():
    boards = {}
    lp = ROOT + '/raw/bitcointalk/listed_posts.json'
    if os.path.exists(lp):
        boards = {k: html.unescape(v['board']) for k, v in json.loads(read(lp)).items()}
    posts = json.loads(read(RAW_N + '/forum_posts.json'))
    threads = {t['id']: t for t in json.loads(read(RAW_N + '/forum_threads.json'))}
    classes = collections.Counter()
    n = 0
    for p in posts:
        if not p.get('satoshi_id'):
            continue
        th = threads.get(p['thread_id'], {})
        src = th.get('source', '')
        text, cl = html2text(p['text'], forum=True)
        classes.update(cl)
        d = dt.datetime.strptime(p['date'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)
        disputed = d.year >= 2012
        if src == 'p2pfoundation':
            channel, group = 'P2P Foundation forum', 'p2pfoundation'
            frm = 'Satoshi Nakamoto (P2P Foundation profile)'
        else:
            channel, group = 'BitcoinTalk forum', 'bitcointalk'
            frm = 'satoshi (BitcoinTalk user 3)'
        m = re.search(r'msg(\d+)', p.get('url') or '')
        key = '%s:%s' % (group, m.group(1) if m else 'sni%s' % p['id'])
        board = boards.get(m.group(1), '') if (m and src != 'p2pfoundation') else ''
        add(key=key, is_satoshi=True, author='Satoshi Nakamoto', channel=channel,
            group='disputed' if disputed else group,
            to=('public thread, board "%s"' % board) if board else 'public thread', subject=p.get('subject') or th.get('title', ''),
            thread=th.get('title', ''), dt_utc=d, date_raw=p['date'] + ' (forum server time)', tz='', from_addr=frm,
            url=p.get('url') or th.get('url', ''), source='raw/nakamoto-institute/forum_posts.json (id %s)' % p['id'],
            text=text, fmt='md', status='disputed' if disputed else 'verified',
            note=('Posted from the old account years after his last verified message; never signed. '
                  'Authenticity is disputed.') if disputed else '')
        n += 1
    if VERBOSE:
        print('forum posts', n, 'div classes', dict(classes))


# --------------------------------------------------------------------------- pipermail lists
SEP = re.compile(r'^From (\S+ at \S+)\s+(\w{3} \w{3} [ \d]\d \d\d:\d\d:\d\d \d{4})\n', re.M)


def parse_pipermail(raw):
    parts = SEP.split(raw)
    for i in range(1, len(parts), 3):
        rest = parts[i + 2]
        head, _, body = rest.partition('\n\n')
        hdr = {}
        last = None
        for line in head.split('\n'):
            if line[:1] in ' \t' and last:
                hdr[last] += ' ' + line.strip()
            elif ':' in line:
                k, _, v = line.partition(':')
                last = k.strip().lower()
                hdr[last] = v.strip()
        yield parts[i], parts[i + 1], hdr, head, body.rstrip('\n')


def load_pipermail(files, channel, group, sni_source):
    sni = [e for e in json.loads(read(RAW_N + '/emails.json')) if e['source'] == sni_source]
    sni_dt = [(dt.datetime.strptime(e['date'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC), e) for e in sni]
    seen = set()
    n = 0
    for f in files:
        raw = gzip.open(f, 'rb').read().decode('utf-8', 'replace')
        for sender, stamp, hdr, head, body in parse_pipermail(raw):
            if 'satoshi' not in (hdr.get('from', '') + sender).lower():
                continue
            d, off = parse_rfc_date(hdr.get('date', ''))
            iso = d.strftime('%Y-%m-%dT%H:%M:%SZ') if d else ''
            e = None
            if d:   # the Nakamoto Institute dates for the P2P Research list are 7 minutes off, so match loosely
                near = sorted(sni_dt, key=lambda x: abs((x[0] - d).total_seconds()))
                if near and abs((near[0][0] - d).total_seconds()) <= 900 and near[0][1]['id'] not in seen:
                    e = near[0][1]
            if e:
                seen.add(e['id'])
            body = body.replace('\n>From ', '\nFrom ')
            add(key='%s:%s' % (group, e['source_id'] if e else iso), is_satoshi=True, author='Satoshi Nakamoto',
                channel=channel, group=group, to='mailing list', subject=hdr.get('subject', ''),
                thread=re.sub(r'^(Re: ?)+', '', hdr.get('subject', '')).strip(), dt_utc=d, date_raw=hdr.get('date', ''),
                tz=off, from_addr=sender.replace(' at ', '@'), message_id=hdr.get('message-id', ''),
                url=e['url'] if e else '', source='raw/lugaxker-nakamoto-archive/src/' + os.path.basename(f),
                text=body, headers=head)
            n += 1
    missing = [e for e in sni if e.get('satoshi_id') and e['id'] not in seen]
    for e in missing:   # in the SNI archive but not in the raw monthly files we hold
        d = dt.datetime.strptime(e['date'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)
        add(key='%s:%s' % (group, e['source_id']), is_satoshi=True, author='Satoshi Nakamoto', channel=channel,
            group=group, to='mailing list', subject=e['subject'], thread=re.sub(r'^(Re: ?)+', '', e['subject']).strip(),
            dt_utc=d, date_raw=e.get('original_date', ''), tz='', from_addr='', url=e['url'],
            source='raw/nakamoto-institute/emails.json (id %s)' % e['id'], text=e['text'].rstrip(),
            note='Taken from the Nakamoto Institute copy; raw headers not held locally.')
        n += 1
    if VERBOSE:
        print(group, 'emails', n, 'of which only in SNI:', len(missing), '| SNI satoshi count',
              sum(1 for e in sni if e.get('satoshi_id')))


# --------------------------------------------------------------------------- bitcoin-list
def load_bitcoin_list():
    raw = read(RAW_L + '/src/bitcoin-list-archive.txt')
    ids = {}
    for fn in os.listdir(RAW_L + '/doc/bitcoin-list'):
        t = read(RAW_L + '/doc/bitcoin-list/' + fn)
        m = re.search(r'From: .*?<(.*?)\\?> - (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)', t)
        if m:
            ids[m.group(2)] = (fn[:-3], m.group(1))
    chunks = raw.split('\n---\n\n')
    entries = []
    pat = re.compile(r'^From: (.*?) <(.*?)> - (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\s*$')
    for c in chunks:
        lines = c.split('\n')
        if len(lines) >= 2 and pat.match(lines[1]):
            entries.append(c)
        elif entries:
            entries[-1] += '\n---\n\n' + c
    n = 0
    for c in entries:
        lines = c.split('\n')
        m = pat.match(lines[1])
        if 'satoshi' not in m.group(1).lower():
            continue
        stamp = m.group(3)
        d = dt.datetime.strptime(stamp, '%Y-%m-%d %H:%M:%S').replace(tzinfo=UTC)
        mid, addr = ids.get(stamp, ('', ''))
        body = '\n'.join(lines[2:]).strip('\n')
        add(key='bitcoin-list:%s' % (mid or stamp), is_satoshi=True, author='Satoshi Nakamoto',
            channel='bitcoin-list (SourceForge)', group='bitcoin-list', to='mailing list', subject=lines[0].strip(),
            thread=re.sub(r'^(Re: ?)+', '', lines[0].replace('[bitcoin-list]', '')).strip(), dt_utc=d,
            date_raw=stamp + ' (SourceForge archive time, UTC)', tz='', from_addr=addr or m.group(2),
            url='https://sourceforge.net/p/bitcoin/mailman/message/%s/' % mid if mid else '',
            source='raw/lugaxker-nakamoto-archive/src/bitcoin-list-archive.txt', text=body,
            note='The SourceForge archive drops the original Date header, so the sender timezone offset is not available.')
        n += 1
    if VERBOSE:
        print('bitcoin-list satoshi emails', n, 'ids matched', sum(1 for x in msgs if x['group'] == 'bitcoin-list' and x['url']))


# --------------------------------------------------------------------------- Malmi
def redact_postal(body):
    """Martti Malmi's published emails include his 2010 home address. Our copies leave it out (repo rule 3);
    the untouched source under raw/ still has it, as he published it."""
    out = []
    for ln in body.split('\n'):
        core = ln.lstrip('> ').strip()
        if re.fullmatch(r'\d{5} Espoo', core):
            if out:
                out.pop()   # the street line above the postcode
            out.append(ln[:len(ln) - len(ln.lstrip('> '))] + '[postal address removed from this copy]')
            continue
        out.append(ln)
    return '\n'.join(out)


def load_malmi():
    raw = read(RAW_L + '/src/mmalmi-satoshi.html')
    blocks = re.findall(r'<div class="message (satoshi|sirius)" id="email-(\d+)">(.*?)(?=<div class="message (?:satoshi|sirius)"|</body>)',
                        raw, re.S)
    n = 0
    for who, idx, blk in blocks:
        def h(name):
            m = re.search(r'<strong>%s</strong>:\s*(.*?)</div>' % name, blk, re.S)
            return html.unescape(m.group(1)).strip() if m else ''
        m = re.search(r'<div class="body">(.*)</div>\s*</div>\s*$', blk.strip(), re.S)
        body_html = m.group(1) if m else blk
        pm = re.search(r'<pre[^>]*>(.*?)</pre>', body_html, re.S)
        if pm:
            body = html.unescape(re.sub(r'<[^>]+>', '', pm.group(1)))
        else:
            body, _ = html2text(body_html)
        body = redact_postal(body.replace('\r', '').replace('\xa0', ' ').strip('\n'))
        d, off = parse_rfc_date(h('Date'))
        frm = h('From')
        sat = who == 'satoshi'
        add(key='malmi:%s' % idx, is_satoshi=sat, author='Satoshi Nakamoto' if sat else 'Martti Malmi',
            channel='Private email', group='martti-malmi', to=h('To'), subject=h('Subject'), thread=h('Subject'),
            dt_utc=d, date_raw=h('Date'), tz=off, from_addr=frm,
            url='https://mmalmi.github.io/satoshi/#email-%s' % idx,
            source='raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email %s)' % idx, text=body,
            order=int(idx))
        n += 1
    if VERBOSE:
        print('malmi emails', n)


# --------------------------------------------------------------------------- Hearn
def load_hearn():
    n = 0
    for k in range(1, 6):
        # the export is UTF-8 with stray Latin-1 non-breaking spaces (the second space after a period)
        with open(RAW_L + '/src/thread%d.html' % k, 'rb') as fh:
            raw = fh.read().decode('utf-8', 'surrogateescape').replace('\udca0', '\xa0')
        raw = re.sub('[\udc80-\udcff]', '?', raw)
        title = html.unescape(re.search(r'<font size=\+1><b>(.*?)</b>', raw).group(1))
        parts = raw.split('class="message">')[1:]
        for j, part in enumerate(parts):
            m = re.search(r'<b>(.*?)</b>\s*(?:&lt;(.*?)&gt;)?</font></td><td align=right><font size=-1>(.*?)</font>', part, re.S)
            name, addr, stamp = html.unescape(m.group(1)).strip(), m.group(2) or '', m.group(3).strip()
            to = re.search(r'class="recipient"><div>(.*?)</div>', part, re.S)
            to = html.unescape(re.sub(r'<[^>]+>', '', to.group(1))) if to else ''
            b = re.search(r'<div style="overflow: hidden;">(.*)', part, re.S)
            chunk = b.group(1) if b else part
            chunk = re.sub(r'<table[^>]*$', '', chunk)          # opening tag of the next message
            chunk = re.sub(r'(</div>|</td>|</tr>|</table>|<hr>|</body>|</html>|\s)*$', '', chunk)
            body, _ = html2text(chunk)
            try:
                loc = dt.datetime.strptime(stamp, '%a, %b %d, %Y at %I:%M %p')
            except ValueError:
                loc = None
            sat = 'satoshi' in name.lower()
            # The export shows Central European clock time. Check: Hearn's "I sent you 32.51 coins" is stamped 15:08 and
            # the payment is in a block timed 13:08 UTC on 18 April 2009, so the display cannot be more than two hours
            # ahead of UTC, and Central European Summer Time (UTC+2) fits to the minute. Hearn was based in Zurich.
            utc = None
            if loc is not None:
                cest = any(a <= loc < b for a, b in ((dt.datetime(2009, 3, 29, 3), dt.datetime(2009, 10, 25, 3)),
                                                     (dt.datetime(2010, 3, 28, 3), dt.datetime(2010, 10, 31, 3)),
                                                     (dt.datetime(2011, 3, 27, 3), dt.datetime(2011, 10, 30, 3))))
                utc = (loc - dt.timedelta(hours=2 if cest else 1)).replace(tzinfo=UTC)
            add(key='hearn:%d.%d' % (k, j + 1), is_satoshi=sat, author='Satoshi Nakamoto' if sat else name,
                channel='Private email', group='mike-hearn', to=to.replace('To: ', ''), subject=title, thread=title,
                dt_utc=utc, dt_local=None if utc else loc,
                date_raw=stamp + ' (Gmail print view; converted from Central European time, see 07-wallets/tier-1-certain.md)',
                precision='inferred' if utc else 'approx', from_addr=addr,
                url='https://plan99.net/~mike/satoshi-emails/thread%d.html' % k,
                source='raw/lugaxker-nakamoto-archive/src/thread%d.html' % k, text=body, order=k * 1000 + j)
            n += 1
    if VERBOSE:
        print('hearn emails', n)


# --------------------------------------------------------------------------- Trammell
def load_trammell():
    z = zipfile.ZipFile(RAW_L + '/src/Satoshi_Nakamoto.zip')
    n = 0
    for info in sorted(z.infolist(), key=lambda i: i.filename):
        fn = info.filename
        if not fn.endswith('.mbox') or fn.endswith('Archive.mbox'):
            continue
        data = z.read(info)
        msg = email.message_from_bytes(data, policy=email.policy.default)
        try:
            part = msg.get_body(preferencelist=('plain', 'html'))
            body = part.get_content() if part else msg.get_payload()
        except Exception:
            body = msg.get_payload()
        d, off = parse_rfc_date(str(msg.get('Date', '')))
        frm = str(msg.get('From', ''))
        sat = 'satoshi' in frm.lower()
        head = data.decode('utf-8', 'replace').split('\n\n', 1)[0].replace('\r', '')
        add(key='trammell:%s' % os.path.basename(fn)[:16].strip(), is_satoshi=sat,
            author='Satoshi Nakamoto' if sat else 'Dustin Trammell', channel='Private email', group='dustin-trammell',
            to=str(msg.get('To', '')), subject=str(msg.get('Subject', '')),
            thread=re.sub(r'^(Re: ?)+', '', str(msg.get('Subject', ''))).strip(), dt_utc=d,
            date_raw=str(msg.get('Date', '')), tz=off, from_addr=frm, message_id=str(msg.get('Message-ID', '')),
            mailer=str(msg.get('X-Mailer', '') or msg.get('User-Agent', '')),
            url='https://www.dustintrammell.com/s/Satoshi_Nakamoto.zip',
            source='raw/lugaxker-nakamoto-archive/src/Satoshi_Nakamoto.zip :: ' + os.path.basename(fn),
            text=str(body).replace('\r', '').strip('\n'), headers=head)
        n += 1
    if VERBOSE:
        print('trammell emails', n)


# --------------------------------------------------------------------------- lugaxker curated md (Back, Dai, Finney)
ORIGIN = {
    'adam-back-exhibit-ab1.pdf': 'https://s3.documentcloud.org/documents/24439625/adam-back-exhibit-ab1-1.pdf',
    'nakamoto-dai-emails.txt': 'https://gwern.net/doc/bitcoin/2008-nakamoto',
    'finneynakamotoemails.pdf': 'https://online.wsj.com/public/resources/documents/finneynakamotoemails.pdf',
    'QEI3NJOWY5FXJOOR7CEMNT7O3U.avif': 'https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/',
    'WQEY5CWEN5ASLKLCSGSL5ZNXLQ.avif': 'https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/',
    '66FEUFUEIVC3LOIOA6ESVKGGKM.avif': 'https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/',
    'bitcoin-list-archive.txt': 'https://sourceforge.net/p/bitcoin/mailman/bitcoin-list/',
}


def md_plain(s):
    s = re.sub(r'<br>\s*$', '', s, flags=re.M)
    s = s.replace('&nbsp;', ' ').replace('\\>', '>').replace('\\<', '<').replace('\\[', '[').replace('\\]', ']')
    s = s.replace('\\*', '*').replace('\\_', '_').replace('\\#', '#')
    return html.unescape(s)


def parse_lug(path):
    t = read(path).replace('\r', '')
    lines = t.split('\n')
    title = lines[0].lstrip('# ').strip()
    rest = '\n'.join(lines[1:])
    m = re.search(r'\n---\n\s*\nSource files?:\s*(.*?)\s*(?:\n\s*\nExternal link:\s*(\S+))?\s*$', rest, re.S)
    src, ext, main = (m.group(1), m.group(2) or '', rest[:m.start()]) if m else ('', '', rest)
    main = main.strip('\n')
    first, _, body = main.partition('\n\n')
    if re.match(r'^(From|Date|Sent|To|Subject)\b', first):
        header = md_plain(first)
    else:
        header, body = '', main
    return title, header, md_plain(body).strip('\n'), src, ext


def hdr_get(header, name):
    m = re.findall(r'^%s:\s*(.*)$' % name, header, re.M)
    return m[-1].strip() if m else ''


def lug_date(header):
    """Return dt_utc, dt_local, raw, tz, precision."""
    raw = hdr_get(header, 'Date') or hdr_get(header, 'Sent')
    if not raw:
        return None, None, '', '', 'unknown'
    d, off = parse_rfc_date(raw)
    if d:
        return d, None, raw, off, 'exact'
    m = re.match(r'\w+ (\d+)/(\d+)/(\d{4}) (\d+):(\d\d):(\d\d) (AM|PM) \(UTC([+-]\d\d:\d\d)?\)', raw)
    if m:   # Outlook export in the Adam Back exhibit
        mo, da, yr, hh, mi, ss, ap, off = m.groups()
        hh = int(hh) % 12 + (12 if ap == 'PM' else 0)
        loc = dt.datetime(int(yr), int(mo), int(da), hh, int(mi), int(ss))
        off = off or '+00:00'
        delta = dt.timedelta(hours=int(off[1:3]), minutes=int(off[4:6])) * (1 if off[0] == '+' else -1)
        return (loc - delta).replace(tzinfo=UTC), None, raw, off.replace(':', ''), 'exact'
    for fmt in ('%a, %b %d, %Y at %I:%M %p', '%A, %B %d, %Y %I:%M %p'):
        try:
            return None, dt.datetime.strptime(raw, fmt), raw + ' (recipient\'s local time, timezone not stated)', '', 'approx'
        except ValueError:
            pass
    m = re.match(r'\w+, (\w+ \d+, \d{4})', raw)
    if m:
        try:
            return None, dt.datetime.strptime(m.group(1), '%b %d, %Y'), raw, '', 'day'
        except ValueError:
            pass
    return None, None, raw, '', 'unknown'


def load_lug(folder, group, counterpart, overrides):
    n = 0
    d0 = RAW_L + '/doc/' + folder
    for fn in sorted(os.listdir(d0), key=lambda x: int(x[:-3])):
        k = int(fn[:-3])
        title, header, body, src, ext = parse_lug(d0 + '/' + fn)
        frm = hdr_get(header, 'From')
        mfrom = re.match(r'^From (\S+@\S+)', header)
        if mfrom and not frm:
            frm = mfrom.group(1)
        d, loc, raw, off, prec = lug_date(header)
        sat = 'satoshi' in frm.lower()
        ov = overrides.get(k, {})
        if 'sat' in ov:
            sat = ov['sat']
        if not sat and 'satoshi' in frm.lower():
            frm = counterpart    # transcription listed both parties under "From"
        if 'local' in ov:
            loc, prec, d = ov['local'], ov.get('precision', 'day'), None
            raw = raw or ov.get('raw', '')
        if 'utc' in ov:
            d, loc, prec = ov['utc'], None, 'exact'
            raw = ov.get('raw', raw)
        if group == 'hal-finney' and prec == 'approx' and loc is not None:
            # WSJ PDF: times as shown in Hal Finney's Gmail. His crash report is stamped 19:13 UTC on the
            # public list and Satoshi's reply to it shows 11:52 AM, so the display clock was US Pacific (UTC-8).
            d, prec = (loc + dt.timedelta(hours=8)).replace(tzinfo=UTC), 'inferred'
            raw = raw.replace("(recipient's local time, timezone not stated)",
                              "(as shown in Hal Finney's Gmail; converted as US Pacific, UTC-8)")
            loc = None
        url = ext or ORIGIN.get(src, '')
        add(key='%s:%d' % (group, k), is_satoshi=sat, author='Satoshi Nakamoto' if sat else counterpart,
            channel='Private email', group=group, to=hdr_get(header, 'To'), subject=title,
            thread=re.sub(r'^(R[Ee]: ?)+', '', title).strip(), dt_utc=d, dt_local=loc, date_raw=raw, tz=off,
            precision=prec, from_addr=frm, mailer=hdr_get(header, 'X-Mailer'), message_id=hdr_get(header, 'Message-ID'),
            url=url, source='raw/lugaxker-nakamoto-archive/doc/%s/%s (transcribed from %s)' % (folder, fn, src),
            text=body, headers=header if ('Received:' in header or 'X-Mailer' in header) else '', order=k,
            note=ov.get('note', ''))
        n += 1
        if VERBOSE:
            print('  %s %2d sat=%-5s prec=%-7s %s | %s | from=%s | %r ... %r' % (
                group, k, sat, prec, (d or loc), title[:34], frm[:34], body[:30], body[-24:]))
    if VERBOSE:
        print(group, n)


# --------------------------------------------------------------------------- single emails
def load_singles():
    t = read(RAW_L + '/src/email-to-jon-matonis.txt').replace('\r', '')
    body = t.split('Date: Thursday, March 4, 2010, 9:55 PM', 1)[1].strip('\n')
    add(key='matonis:1', is_satoshi=True, author='Satoshi Nakamoto', channel='Private email', group='jon-matonis',
        to='Jon Matonis <matonis@yahoo.com>', subject='Re: Introduction', thread='Introduction',
        dt_local=dt.datetime(2010, 3, 4, 21, 55), precision='approx',
        date_raw='Thursday, March 4, 2010, 9:55 PM (as shown in the recipient\'s Yahoo mail, timezone not stated)',
        from_addr='Satoshi Nakamoto <satoshin@gmx.com>',
        url='https://web.archive.org/web/20140511100607/https://bitcoinfoundation.org/forum/index.php?/topic/54-my-first-message-to-satoshi/#entry514',
        source='raw/lugaxker-nakamoto-archive/src/email-to-jon-matonis.txt', text=body,
        note='Published by Jon Matonis on the Bitcoin Foundation forum on 22 December 2012. He says the rest of his correspondence was purged.')

    t = read(RAW_L + '/src/email-to-laszlo-hanyecz.txt').replace('\r', '')
    body = t.split('Here is the email Satoshi wrote to Laszlo.', 1)[1].split('Thanks to Laszlo for sharing', 1)[0].strip('\n')
    add(key='hanyecz:1', is_satoshi=True, author='Satoshi Nakamoto', channel='Private email', group='laszlo-hanyecz',
        to='Laszlo Hanyecz', subject='(GPU mining)', thread='GPU mining', dt_local=dt.datetime(2010, 5, 17),
        precision='day', date_raw='May 2010 (the archive dates it 2010-05-17; the publication gives no date)',
        from_addr='', url='https://www.reddit.com/r/Bitcoin/comments/36vnmr/heres_what_satoshi_wrote_to_the_man_responsible/',
        source='raw/lugaxker-nakamoto-archive/src/email-to-laszlo-hanyecz.txt', text=body,
        note='Published by Nathaniel Popper (author of Digital Gold) on Reddit in May 2015, shared by Laszlo Hanyecz. '
             'Excerpt only, no headers. Hanyecz says he exchanged hundreds of emails; only this one is public.')

    t = read(RAW_L + '/src/email-to-gavin-andresen.txt').replace('\r', '')
    first, reply = t.split('My reply:', 1)
    body = first.split('26 Apr 2011, 10:29', 1)[1].strip('\n')
    add(key='andresen:1', is_satoshi=True, author='Satoshi Nakamoto', channel='Private email', group='gavin-andresen',
        to='Gavin Andresen', subject='alert key', thread='alert key',
        dt_utc=dt.datetime(2011, 4, 26, 8, 29, tzinfo=UTC), precision='exact',
        date_raw='"26 Apr 2011, 10:29" in Gavin\'s post; his quoted reply header says "Tue, Apr 26, 2011 at 4:29 AM" '
                 '(his Gmail, US Eastern daylight time, UTC-4), which gives 08:29 UTC',
        from_addr='Satoshi Nakamoto <satoshin@gmx.com>', url='http://gavinandresen.ninja/eleven-years-ago-today',
        source='raw/lugaxker-nakamoto-archive/src/email-to-gavin-andresen.txt', text=body,
        note='Last message from Satoshi that any recipient has published. Posted by Gavin Andresen on 26 April 2022. '
             'The UTC time assumes Gavin\'s Gmail showed US Eastern time.')
    add(key='andresen:2', is_satoshi=False, author='Gavin Andresen', channel='Private email', group='gavin-andresen',
        to='Satoshi Nakamoto <satoshin@gmx.com>', subject='Re: alert key', thread='alert key',
        dt_local=dt.datetime(2011, 4, 26, 23, 59), precision='day', date_raw='26 April 2011 (time not given)',
        url='http://gavinandresen.ninja/eleven-years-ago-today',
        source='raw/lugaxker-nakamoto-archive/src/email-to-gavin-andresen.txt', text=reply.strip('\n'),
        note='Gavin\'s reply, which tells Satoshi about the invitation to speak at In-Q-Tel (CIA). Satoshi never answered.')


# --------------------------------------------------------------------------- Nicholas Bohm (court exhibit, PDF text)
def uk_local_to_utc(loc):
    """Clock time in the UK to UTC (British Summer Time ran 29 Mar to 25 Oct 2009)."""
    bst = dt.datetime(2009, 3, 29, 2) <= loc < dt.datetime(2009, 10, 25, 2)
    return (loc - dt.timedelta(hours=1 if bst else 0)).replace(tzinfo=UTC)


def load_bohm():
    p = ROOT + '/raw/copa-trial-mirror/bohm-exhibit-nb1.json'
    if not os.path.exists(p):
        return
    items = json.loads(read(p))['emails']
    # words seen elsewhere in the corpus, used to put back letters the PDF extraction lost (shown as U+FFFD)
    vocab = set()
    for m in msgs:
        vocab.update(w.lower() for w in re.findall(r"[A-Za-z']+", m['text']))
    vocab.update(['attachment', 'attachments', 'attached', 'attach', 'operation', 'operations', 'reporting', 'consisting',
                  'little', 'getting', 'setting', 'settings', 'better', 'letter', 'matter', 'pattern', 'button', 'bottom',
                  'written', 'putting', 'committed', 'transmitted', 'omitted', 'permitted', 'software', 'after', 'often',
                  'left', 'shift', 'draft', 'section', 'action', 'option', 'options', 'position', 'function', 'question',
                  'questions', 'information', 'situation', 'notification', 'application', 'generation', 'transaction',
                  'transactions', 'connection', 'connections', 'confirmation', 'confirmations', 'mention', 'attention',
                  'time', 'times', 'still', 'until', 'entire', 'entirely', 'particular', 'article', 'active', 'native'])
    vocab.update(['quarantined', 'predisposition', 'faulting', 'http', 'microsoft', 'settings', 'application'])
    cands = ('ti', 'tt', 'ft', 'tti', 'tf', 'ffi', 'fj')

    def fix_word(w):
        k = w.count('\ufffd')
        if not k or k > 2:
            return w
        hits = []
        combos = [(a,) for a in cands] if k == 1 else [(a, b) for a in cands for b in cands]
        for combo in combos:
            cand = w
            for c in combo:
                cand = cand.replace('\ufffd', c, 1)
            if cand.lower().strip("'") in vocab and cand not in hits:
                hits.append(cand)
        return hits[0] if len(hits) == 1 else w

    def restore(text):
        # work on runs of letters so that paths and URLs are repaired word by word
        return re.sub(r"[A-Za-z']*\ufffd[A-Za-z'\ufffd]*", lambda mm: fix_word(mm.group(0)), text)

    def norm(s):
        # compare on letters and digits only: survives re-wrapping and the damaged characters
        return re.sub(r'[^a-z0-9]+', '', s.lower())

    prepared = []
    for d in items:
        body = d['body']             # quotes are matched on the unrepaired text, repairs come after
        sat = 'satoshi' in d['from'].lower()
        bohm = 'bohm' in d['from'].lower()
        on_list = 'bitcoin-list' in (d['to'] + ' ' + d['cc']).lower()
        if not (sat or bohm):
            continue                 # other people's list posts that happen to be in the exhibit
        if sat and (on_list or d['subject'].startswith('[bitcoin-list]')):
            continue                 # already in public-lists/bitcoin-list.md
        prepared.append((d, body, sat))
    n = 0
    left = 0
    for i, (d, body, sat) in enumerate(prepared):
        # the PDF print dropped the ">" quote marks; put them back on lines that repeat the other side's earlier mail
        other_lines, other_blob = set(), ''
        for d2, b2, s2 in prepared[:i]:
            if s2 != sat:
                other_lines.update(norm(l) for l in b2.split('\n') if len(norm(l)) >= 3)
                other_blob += '|' + norm(b2)
        out = []
        for ln in body.split('\n'):
            nl = norm(ln)
            low = ln.strip().lower()
            quoted = bool(nl) and (nl in other_lines or (len(nl) >= 16 and nl in other_blob)
                                   or re.match(r'^from: .+ \d{4}-\d\d-\d\d \d\d:\d\d$', low) or re.search(r' wrote:$', low))
            out.append(('> ' + restore(ln)) if quoted else restore(ln))
        text = '\n'.join(out).strip('\n')
        left += text.count('\ufffd')
        try:
            loc = dt.datetime.strptime(d['date_display'], '%d/%m/%Y, %H:%M')
            utc = uk_local_to_utc(loc)
        except ValueError:
            loc = utc = None
        add(key='bohm:%s-%s' % (d['date8'], d['id']), is_satoshi=sat, author='Satoshi Nakamoto' if sat else 'Nicholas Bohm',
            channel='Private email', group='nicholas-bohm', to=re.sub(r'<[^>]*>', '', d['to']).strip() if not sat else 'Nicholas Bohm',
            subject=d['subject'], thread=re.sub(r'^(R[Ee]: ?)+', '', d['subject']).strip(), dt_utc=utc,
            date_raw=d['date_display'] + " (as shown in Nicholas Bohm's mail program, UK clock; converted to UTC)",
            precision='inferred', from_addr=d['from'] if sat else 'Nicholas Bohm',
            url='https://huggingface.co/datasets/YL95/copa_v_wright_CPT_raw',
            source='raw/copa-trial-mirror/bohm-exhibit-nb1.json (%s)' % d['file'], text=text, order=i,
            note='From exhibit NB1 to Nicholas Bohm\'s witness statement in COPA v Wright (2024), a PDF print of each email. '
                 'The text comes from a third-party extraction of those PDFs: quote marks were lost and have been put back '
                 'by matching lines against the other person\'s earlier emails, and letters lost in extraction were '
                 'restored by dictionary lookup. Treat spelling and spacing in this file as less reliable than elsewhere.')
        n += 1
    if VERBOSE:
        print('bohm emails', n, 'from satoshi', sum(1 for d, b, s in prepared if s), '| unresolved lost characters', left)


EXTRA = [
    ('bitcoin-dev-2015-08-15-bitcoin-xt-fork.eml',
     'https://mirror.b10c.me/lists/bitcoindev/6EC9DDF352DC4838AE9B088AB372428A25E1F42A@DS04/',
     'Sent to the bitcoin-dev list from the vistomail address more than four years after his last verified message. '
     'The headers show it passing through vistomail\'s own server, so someone had access to that account or to the '
     'provider. It is not signed with his PGP key and developers on the list treated it as unverified.'),
    ('bitcoin-dev-2015-12-10-not-this-again.eml',
     'https://mirror.b10c.me/lists/bitcoindev/20151210065446.BU5Ev-eA85CGcmB3niSOBRJQ24ideF3F5VDZhCf4BCw@z/',
     'Sent to the bitcoin-dev list two days after Wired and Gizmodo named Craig Wright. The headers show it did not '
     'come from vistomail\'s server: the relay was a residential cable address presenting itself as mail.vistomail.com, '
     'with no Date or Message-ID of its own. That is the pattern of a forged sender address.'),
]


def load_extra():
    """Raw .eml files collected by hand under raw/extra (both are disputed messages from 2015)."""
    for fn, url, note in EXTRA:
        p = RAW_X + '/' + fn
        if not os.path.exists(p):
            continue
        data = open(p, 'rb').read()
        msg = email.message_from_bytes(data, policy=email.policy.default)
        try:
            body = msg.get_body(preferencelist=('plain',)).get_content()
        except Exception:
            body = msg.get_payload()
        body = str(body).replace('\r', '')
        body = re.split(r'\n_{20,}\nbitcoin-dev mailing list', body)[0].strip('\n')
        d, off = parse_rfc_date(str(msg.get('Date', '')))
        head = data.decode('utf-8', 'replace').replace('\r', '').split('\n\n', 1)[0]
        add(key='bitcoin-dev:' + fn[12:22], is_satoshi=True, author='Satoshi Nakamoto', channel='bitcoin-dev mailing list',
            group='disputed', to='bitcoin-dev@lists.linuxfoundation.org', subject=str(msg.get('Subject', '')),
            thread=str(msg.get('Subject', '')).replace('[bitcoin-dev] ', ''), dt_utc=d, date_raw=str(msg.get('Date', '')),
            tz=off, from_addr='satoshi@vistomail.com', message_id=str(msg.get('Message-ID', '')), url=url,
            source='raw/extra/' + fn, text=body, headers=head, status='disputed', note=note)


# --------------------------------------------------------------------------- commits
def load_commits():
    t = tarfile.open(RAW_L + '/src/sourceforge-bitcoin-code-revisions.tgz')
    s = t.extractfile('all_rev_summary.txt').read().decode('utf-8', 'replace').replace('\r', '')
    out = []
    for blk in s.split('-' * 72 + '\n'):
        m = re.match(r'r(\d+) \| (\S+) \| (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) ([+-]\d{4}) \(.*?\) \| \d+ lines?\n', blk)
        if not m:
            continue
        rest = blk[m.end():]
        paths, _, message = rest.partition('\n\n')
        npaths = len([l for l in paths.split('\n') if l.startswith('   ')])
        out.append(dict(rev=int(m.group(1)), author=m.group(2), date_utc=m.group(3), offset=m.group(4),
                        files_changed=npaths, message=message.strip()))
    out.sort(key=lambda c: c['rev'])
    return out


# --------------------------------------------------------------------------- run loaders
load_lug('adam-back', 'adam-back', 'Adam Back', {})
load_lug('wei-dai', 'wei-dai', 'Wei Dai', {
    3: {'note': 'Timezone of the "11:17 AM" is not stated (Wei Dai\'s mail client). If it was US Pacific this is '
                '19:17 UTC, 31 minutes after the near-identical announcement Satoshi sent to Adam Back (18:46 UTC).'},
    2: {'local': dt.datetime(2008, 8, 22, 23, 59), 'precision': 'day', 'raw': 'undated reply (after 22 August 2008)',
        'note': 'The published copy gives no date for this reply.'},
})
FINNEY_OV = {
    2: {'sat': True, 'local': dt.datetime(2008, 11, 19, 23, 59), 'precision': 'day',
        'raw': "undated; reply to Hal Finney's email of 19 November 2008",
        'note': 'No dated copy of this reply exists. The text survives because Satoshi pasted it into a compilation '
                'of his own answers that he sent to Martti Malmi on 3 May 2009 (Malmi email 3).'},
    4: {'sat': False, 'local': dt.datetime(2009, 1, 9, 12, 0), 'precision': 'day'},
    6: {'sat': False, 'utc': dt.datetime(2009, 1, 10, 19, 13, 18, tzinfo=UTC),
        'raw': '2009-01-10 19:13:18 (bitcoin-list archive time, UTC)'},
    8: {'sat': False, 'local': dt.datetime(2009, 1, 10, 21, 0), 'precision': 'day'},
    11: {'sat': False, 'local': dt.datetime(2009, 1, 11, 2, 0), 'precision': 'day'},
    15: {'sat': False, 'local': dt.datetime(2009, 1, 12, 1, 0), 'precision': 'day'},
    18: {'sat': False, 'local': dt.datetime(2009, 1, 12, 6, 0), 'precision': 'day'},
    20: {'sat': False, 'local': dt.datetime(2009, 1, 12, 17, 0), 'precision': 'day'},
    24: {'sat': False, 'local': dt.datetime(2009, 1, 13, 7, 0), 'precision': 'day'},
}
load_lug('hal-finney', 'hal-finney', 'Hal Finney', FINNEY_OV)
load_pipermail([RAW_L + '/src/cryptography-mailing-list-2008-October.txt.gz',
                RAW_L + '/src/cryptography-mailing-list-2008-November.txt.gz',
                RAW_L + '/src/cryptography-mailing-list-2009-January.txt.gz'],
               'Cryptography mailing list (metzdowd.com)', 'cryptography-list', 'cryptography')
load_pipermail([RAW_L + '/src/p2p-research-mailing-list-2009-February.txt.gz'],
               'P2P Research mailing list', 'p2p-research-list', 'p2p-research')
load_bitcoin_list()
load_trammell()
load_hearn()
load_malmi()
load_singles()
load_forums()
load_bohm()      # after the others: it uses their vocabulary to repair PDF extraction damage
load_extra()
commits = load_commits()

# --------------------------------------------------------------------------- order + number
EPOCH = dt.datetime(1970, 1, 1)


def sort_dt(m):
    if m['dt_utc']:
        return m['dt_utc'].replace(tzinfo=None)
    return m['dt_local'] or dt.datetime(2099, 1, 1)


for m in msgs:
    m['sort'] = sort_dt(m)

sat = sorted([m for m in msgs if m['is_satoshi']], key=lambda m: (m['sort'], m['order']))
for i, m in enumerate(sat, 1):
    m['n'] = i

# Numbers move when a message is added or re-dated. Hand-written notes cite messages as "#0123", so carry those
# citations over to the new numbers (old numbers are read from the data file about to be replaced).
HAND_WRITTEN = ['06-leads/README.md', '05-candidates/README.md', '00-sources/README.md']
prev = ROOT + '/data/messages.jsonl'
if os.path.exists(prev):
    old_key = {}
    for line in open(prev, encoding='utf-8'):
        r = json.loads(line)
        if r.get('n'):
            old_key[r['n']] = r['key']
    new_n = {m['key']: m['n'] for m in sat}
    moved = {o: new_n[k] for o, k in old_key.items() if k in new_n and new_n[k] != o}
    if moved:
        for rel in HAND_WRITTEN:
            p = ROOT + '/' + rel
            if not os.path.exists(p):
                continue
            s = read(p)
            s2 = re.sub(r'#(\d{4})\b', lambda mm: '#%04d' % moved.get(int(mm.group(1)), int(mm.group(1))), s)
            if s2 != s:
                with open(p, 'w', encoding='utf-8', newline='\n') as fh:
                    fh.write(s2)
        print('renumbered citations in hand-written notes: %d message numbers moved' % len(moved))

# duplicates (same text posted to two places)
seen = {}
for m in sat:
    norm = re.sub(r'\W+', '', m['text'].lower())
    if len(norm) < 200:
        continue
    if norm in seen:
        m['dup_of'] = seen[norm]['n']
    else:
        seen[norm] = m

# --------------------------------------------------------------------------- file assignment
GROUP_FILES = {
    'cryptography-list': 'public-lists/cryptography-list.md',
    'p2p-research-list': 'public-lists/p2p-research-list.md',
    'bitcoin-list': 'public-lists/bitcoin-list.md',
    'p2pfoundation': 'forums/p2pfoundation.md',
    'adam-back': 'private-emails/adam-back.md',
    'wei-dai': 'private-emails/wei-dai.md',
    'hal-finney': 'private-emails/hal-finney.md',
    'dustin-trammell': 'private-emails/dustin-trammell.md',
    'nicholas-bohm': 'private-emails/nicholas-bohm.md',
    'mike-hearn': 'private-emails/mike-hearn.md',
    'jon-matonis': 'private-emails/jon-matonis.md',
    'laszlo-hanyecz': 'private-emails/laszlo-hanyecz.md',
    'gavin-andresen': 'private-emails/gavin-andresen.md',
    'disputed': 'disputed/after-april-2011.md',
}
TITLES = {
    'public-lists/cryptography-list.md': 'Cryptography mailing list (metzdowd.com)',
    'public-lists/p2p-research-list.md': 'P2P Research mailing list',
    'public-lists/bitcoin-list.md': 'bitcoin-list (SourceForge)',
    'forums/p2pfoundation.md': 'P2P Foundation forum',
    'private-emails/adam-back.md': 'Private emails with Adam Back',
    'private-emails/wei-dai.md': 'Private emails with Wei Dai',
    'private-emails/hal-finney.md': 'Private emails with Hal Finney',
    'private-emails/dustin-trammell.md': 'Private emails with Dustin Trammell',
    'private-emails/nicholas-bohm.md': 'Private emails with Nicholas Bohm (court exhibit)',
    'private-emails/mike-hearn.md': 'Private emails with Mike Hearn',
    'private-emails/jon-matonis.md': 'Private email to Jon Matonis',
    'private-emails/laszlo-hanyecz.md': 'Private email to Laszlo Hanyecz',
    'private-emails/gavin-andresen.md': 'Private email to Gavin Andresen (the last one)',
    'disputed/after-april-2011.md': 'Messages after April 2011 (disputed, never signed)',
}
for m in msgs:
    g = m['group']
    if g == 'bitcointalk':
        m['file'] = 'forums/bitcointalk/%s.md' % m['dt_utc'].strftime('%Y-%m')
        TITLES[m['file']] = 'BitcoinTalk posts, %s' % m['dt_utc'].strftime('%B %Y')
    elif g == 'martti-malmi':
        m['file'] = 'private-emails/martti-malmi-%d.md' % m['sort'].year
        TITLES[m['file']] = 'Private emails with Martti Malmi (sirius), %d' % m['sort'].year
    else:
        m['file'] = GROUP_FILES.get(g) or ('other/%s.md' % g)
        TITLES.setdefault(m['file'], g)
    m['anchor'] = ('m%04d' % m['n']) if m.get('n') else ('c-' + re.sub(r'[^a-z0-9]+', '-', m['key'].lower()).strip('-'))


# --------------------------------------------------------------------------- rendering
def when(m, short=False):
    if m['dt_utc']:
        tag = '~' if m['precision'] == 'inferred' else ''
        return tag + m['dt_utc'].strftime('%Y-%m-%d %H:%M') + ('' if short else (' UTC (inferred)' if tag else ' UTC'))
    if m['dt_local']:
        if m['precision'] == 'day':
            return m['dt_local'].strftime('%Y-%m-%d') + (' (day only)' if not short else '')
        return m['dt_local'].strftime('%Y-%m-%d %H:%M') + (' local*' if short else ' (local time, zone unknown)')
    return 'undated'


def md_body(text):
    out = []
    lines = text.split('\n')
    fence = False
    for i, ln in enumerate(lines):
        m = re.match(r'^((?:> ?)*)(.*)$', ln)
        pre, rest = m.group(1), m.group(2)
        if rest.strip().startswith('```'):
            fence = not fence
            out.append(ln)
            continue
        if fence:
            out.append(ln)
            continue
        rest = rest.replace('<', '\\<')
        if re.match(r'^\s{0,3}#', rest) or re.match(r'^\s{0,3}(=+|-{2,}|\*{3,}|_{3,})\s*$', rest):
            rest = '\\' + rest.lstrip()
        ln2 = pre + rest
        nxt = lines[i + 1] if i + 1 < len(lines) else ''
        same_depth = re.match(r'^((?:> ?)*)', nxt).group(1).count('>') == pre.count('>')
        both = rest.strip() and nxt.strip('> ').strip()
        if both and same_depth and not nxt.strip('> ').startswith('```'):
            ln2 += '  '
        out.append(ln2)
        if both and not same_depth:
            out.append('')   # without a blank line markdown would pull the next line into the quote
    if fence:
        out.append('```')
    return '\n'.join(out)


def render_body(m):
    t = m['text']
    if m['fmt'] == 'md':
        return md_body(t)
    longest = max((len(l) for l in t.split('\n')), default=0)
    if longest <= 110 and '```' not in t:
        return '```text\n' + t + '\n```'
    return md_body(t)


def render(m):
    L = []
    L.append('<a id="%s"></a>' % m['anchor'])
    subj = m['subject'] or '(no subject)'
    if m['is_satoshi']:
        L.append('### #%04d · %s · %s' % (m['n'], when(m), subj))
    else:
        L.append('### Context: %s · %s · %s' % (m['author'], when(m), subj))
    L.append('')
    if m['status'] == 'disputed':
        L.append('> **DISPUTED.** %s' % m['note'])
        L.append('')
    frm = m['from_addr'] or m['author']
    L.append('- **From:** %s' % frm.replace('<', '\\<'))
    if m['to']:
        L.append('- **To:** %s' % m['to'].replace('<', '\\<'))
    if m['date_raw']:
        tz = (' · sender offset `%s`' % m['tz']) if m['tz'] else ''
        L.append('- **Date as recorded:** `%s`%s' % (m['date_raw'], tz))
    if m['message_id'] or m['mailer']:
        bits = []
        if m['mailer']:
            bits.append('mailer `%s`' % m['mailer'])
        if m['message_id']:
            bits.append('Message-ID `%s`' % m['message_id'].strip('<>'))
        L.append('- **Client trace:** ' + ' · '.join(bits))
    if m['url']:
        L.append('- **Published at:** <%s>' % m['url'])
    L.append('- **Local source:** `%s`' % m['source'])
    if m.get('dup_of'):
        L.append('- **Same text as:** #%04d' % m['dup_of'])
    if m['note'] and m['status'] != 'disputed':
        L.append('- **Note:** %s' % m['note'])
    L.append('')
    L.append(render_body(m))
    if m['headers']:
        L.append('')
        L.append('<details><summary>Raw headers</summary>')
        L.append('')
        L.append('```text')
        L.append(m['headers'].replace('```', "'''"))
        L.append('```')
        L.append('')
        L.append('</details>')
    L.append('')
    L.append('---')
    L.append('')
    return '\n'.join(L)


for sub in ('public-lists', 'forums', 'private-emails', 'disputed', 'other'):
    p = OUT + '/' + sub
    if os.path.isdir(p):
        shutil.rmtree(p)

files = collections.defaultdict(list)
for m in msgs:
    files[m['file']].append(m)

file_stats = {}
for f, items in files.items():
    if f.startswith('private-emails/martti-malmi') or f.startswith('private-emails/'):
        items.sort(key=lambda m: (m['order'] if m['group'] in ('martti-malmi', 'mike-hearn', 'hal-finney', 'adam-back', 'wei-dai', 'gavin-andresen', 'nicholas-bohm') else 0, m['sort']))
    else:
        items.sort(key=lambda m: (m['sort'], m['order']))
    ns = [m['n'] for m in items if m.get('n')]
    path = OUT + '/' + f
    os.makedirs(os.path.dirname(path), exist_ok=True)
    depth = f.count('/')
    up = '../' * depth
    head = ['# %s' % TITLES[f], '']
    head.append('%d messages by Satoshi (#%04d to #%04d)%s. [Back to the message index](%sindex.md) · [All sources](%s../00-sources/README.md)' % (
        len(ns), min(ns) if ns else 0, max(ns) if ns else 0,
        (' plus %d messages from the other side, kept as context' % (len(items) - len(ns))) if len(items) > len(ns) else '',
        up, up))
    head.append('')
    head.append('Numbers are the position of each message in the full chronological list. Text is unedited; '
                'double spaces after periods are kept in the file (your viewer may collapse them).')
    head.append('')
    head.append('---')
    head.append('')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(head))
        for m in items:
            fh.write(render(m))
    file_stats[f] = (len(ns), len(items) - len(ns), min(ns) if ns else 0, max(ns) if ns else 0)

# --------------------------------------------------------------------------- index + data
CH_SHORT = {
    'cryptography-list': 'Cryptography list', 'p2p-research-list': 'P2P Research list', 'bitcoin-list': 'bitcoin-list',
    'p2pfoundation': 'P2P Foundation', 'bitcointalk': 'BitcoinTalk', 'disputed': 'DISPUTED',
}
PEOPLE = {'adam-back': 'Adam Back', 'wei-dai': 'Wei Dai', 'hal-finney': 'Hal Finney', 'dustin-trammell': 'Dustin Trammell',
          'nicholas-bohm': 'Nicholas Bohm',
          'mike-hearn': 'Mike Hearn', 'martti-malmi': 'Martti Malmi', 'jon-matonis': 'Jon Matonis',
          'laszlo-hanyecz': 'Laszlo Hanyecz', 'gavin-andresen': 'Gavin Andresen'}


def chan(m):
    g = m['group']
    if g in PEOPLE:
        return 'Email to ' + PEOPLE[g]
    return CH_SHORT.get(g, m['channel'])


with open(OUT + '/index.md', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('# Every message by Satoshi, in order\n\n')
    fh.write('%d messages, #0001 (%s) to #%04d (%s). Times are UTC unless marked `local*` '
             '(the published copy shows the recipient\'s clock and no timezone). '
             'Rows marked DISPUTED were never signed and came after his last verified message.\n\n' % (
                 len(sat), when(sat[0]), len(sat), when(sat[-1])))
    fh.write('[Back to the messages overview](README.md)\n\n')
    year = None
    for m in sat:
        y = m['sort'].year
        if y != year:
            year = y
            fh.write('\n## %d\n\n| # | Date | Where | Subject / thread | Words | Open |\n|---|---|---|---|---|---|\n' % y)
        words = len(re.findall(r'\S+', re.sub(r'^>.*$', '', m['text'], flags=re.M)))
        m['words'] = words
        subj = (m['subject'] or '').replace('|', '\\|')
        if len(subj) > 70:
            subj = subj[:67] + '...'
        fh.write('| %04d | %s | %s | %s | %d | [open](%s#%s) |\n' % (m['n'], when(m, short=True), chan(m), subj, words, m['file'], m['anchor']))

os.makedirs(ROOT + '/data', exist_ok=True)
FIELDS = ['n', 'key', 'is_satoshi', 'author', 'status', 'channel', 'group', 'to', 'subject', 'thread', 'date_utc',
          'date_local', 'date_precision', 'date_raw', 'sender_tz_offset', 'from_addr', 'message_id', 'mailer', 'url',
          'source', 'file', 'words', 'dup_of', 'note']
with open(ROOT + '/data/messages.jsonl', 'w', encoding='utf-8', newline='\n') as fj, \
        open(ROOT + '/data/messages.csv', 'w', encoding='utf-8', newline='') as fc:
    w = csv.writer(fc)
    w.writerow(FIELDS)
    for m in sorted(msgs, key=lambda m: (m['sort'], m['order'])):
        rec = {
            'n': m.get('n'), 'key': m['key'], 'is_satoshi': m['is_satoshi'], 'author': m['author'], 'status': m['status'],
            'channel': m['channel'], 'group': m['group'], 'to': m['to'], 'subject': m['subject'], 'thread': m['thread'],
            'date_utc': m['dt_utc'].strftime('%Y-%m-%dT%H:%M:%SZ') if m['dt_utc'] else None,
            'date_local': m['dt_local'].strftime('%Y-%m-%dT%H:%M:%S') if m['dt_local'] else None,
            'date_precision': m['precision'], 'date_raw': m['date_raw'], 'sender_tz_offset': m['tz'],
            'from_addr': m['from_addr'], 'message_id': m['message_id'], 'mailer': m['mailer'], 'url': m['url'],
            'source': m['source'], 'file': '01-messages/' + m['file'] + '#' + m['anchor'],
            'words': m.get('words', len(re.findall(r'\S+', m['text']))), 'dup_of': m.get('dup_of'), 'note': m['note'],
        }
        w.writerow([rec[f] for f in FIELDS])
        rec['headers'] = m['headers']
        rec['text'] = m['text']
        fj.write(json.dumps(rec, ensure_ascii=False) + '\n')

with open(ROOT + '/data/commits.csv', 'w', encoding='utf-8', newline='') as fc:
    w = csv.writer(fc)
    w.writerow(['rev', 'author', 'date_utc', 'files_changed', 'message'])
    for c in commits:
        w.writerow([c['rev'], c['author'], c['date_utc'], c['files_changed'], c['message']])

sc = [c for c in commits if 'nakamoto' in c['author'].lower()]
with open(OUT + '/code-commits.md', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('# Code commit messages (SourceForge SVN)\n\n')
    fh.write('%d commits by `s_nakamoto` out of %d in the SourceForge repository, r%d (%s UTC) to r%d (%s UTC). '
             'Commit times are server timestamps in UTC, so they are exact. Source: '
             '`raw/lugaxker-nakamoto-archive/src/sourceforge-bitcoin-code-revisions.tgz` (`all_rev_summary.txt`). '
             'All commits by every author are in `data/commits.csv`.\n\n' % (
                 len(sc), len(commits), sc[0]['rev'], sc[0]['date_utc'], sc[-1]['rev'], sc[-1]['date_utc']))
    fh.write('[Back to the messages overview](README.md)\n\n| Rev | Date (UTC) | Files | Message |\n|---|---|---|---|\n')
    for c in sc:
        fh.write('| r%d | %s | %d | %s |\n' % (c['rev'], c['date_utc'], c['files_changed'],
                                                c['message'].replace('|', '\\|').replace('\n', '<br>').replace('<br><br>', '<br>')))

# --------------------------------------------------------------------------- summary for README
summary = {
    'total_satoshi': len(sat), 'total_context': len(msgs) - len(sat),
    'first': when(sat[0]), 'last': when(sat[-1]),
    'last_verified': when([m for m in sat if m['status'] == 'verified'][-1]),
    'words': sum(m.get('words', 0) for m in sat),
    'files': {f: file_stats[f] for f in sorted(file_stats)},
    'by_group': collections.Counter(m['group'] for m in sat),
    'context_by_group': collections.Counter(m['group'] for m in msgs if not m['is_satoshi']),
    'commits_satoshi': len(sc), 'commits_total': len(commits),
    'commit_first': sc[0]['date_utc'], 'commit_last': sc[-1]['date_utc'],
    'dups': sum(1 for m in sat if m.get('dup_of')),
    'exact_time': sum(1 for m in sat if m['dt_utc']),
}
with open(ROOT + '/data/summary.json', 'w', encoding='utf-8') as fh:
    json.dump(summary, fh, indent=1, default=str)

# --------------------------------------------------------------------------- 01-messages/README.md
ver = [m for m in sat if m['status'] == 'verified']
R = []
R.append('# Messages')
R.append('')
R.append('Every message by Satoshi Nakamoto that is public and can be traced to a source: **%d messages, about %s words**, '
         'from %s to %s. %d of them are verified; %d came years later from an old account and are disputed. '
         '%d messages written to him by other people are kept next to his replies as context.' % (
             len(sat), format(summary['words'], ','), when(sat[0]), when(ver[-1]), len(ver), len(sat) - len(ver),
             len(msgs) - len(sat)))
R.append('')
R.append('- **[index.md](index.md)**: all %d messages in order, one row each, with a link to the full text.' % len(sat))
R.append('- **[code-commits.md](code-commits.md)**: his %d commit messages in the SourceForge code repository.' % len(sc))
R.append('- Machine-readable copies: [`../data/messages.jsonl`](../data/messages.jsonl) (full text and headers), '
         '[`../data/messages.csv`](../data/messages.csv) (one row per message, no text), [`../data/commits.csv`](../data/commits.csv).')
R.append('')
R.append('## Files')
R.append('')
R.append('| File | By Satoshi | Context | Numbers |')
R.append('|---|---|---|---|')


def frow(f):
    a, b, lo, hi = file_stats[f]
    return '| [%s](%s) | %d | %s | #%04d to #%04d |' % (TITLES[f], f, a, b or '', lo, hi)


order = ['public-lists/cryptography-list.md', 'public-lists/bitcoin-list.md', 'public-lists/p2p-research-list.md',
         'forums/p2pfoundation.md']
order += sorted(f for f in file_stats if f.startswith('forums/bitcointalk/'))
order += ['private-emails/adam-back.md', 'private-emails/wei-dai.md', 'private-emails/hal-finney.md',
          'private-emails/dustin-trammell.md', 'private-emails/nicholas-bohm.md', 'private-emails/mike-hearn.md']
order += sorted(f for f in file_stats if f.startswith('private-emails/martti-malmi'))
order += ['private-emails/jon-matonis.md', 'private-emails/laszlo-hanyecz.md', 'private-emails/gavin-andresen.md',
          'disputed/after-april-2011.md']
order += sorted(f for f in file_stats if f not in order)
for f in order:
    if f in file_stats:
        R.append(frow(f))
R.append('')
R.append('## How to read the entries')
R.append('')
R.append('- **Numbering.** `#0001` is the earliest message by Satoshi. Numbers follow time, across all channels. '
         'If a new message is found and added, later numbers shift, so quote the date and source along with the number.')
R.append('- **Dates.** UTC when the source gives a full timestamp (%d of %d). `~` marks a time converted from the recipient\'s '
         'clock (Hal Finney\'s emails, US Pacific). `local*` marks a time shown on the recipient\'s clock with no known timezone '
         '(Mike Hearn, Wei Dai, Jon Matonis).' % (summary['exact_time'], len(sat)))
R.append('- **Date as recorded** is the raw string from the source. For emails written in his own mail program it includes the '
         'clock offset of his computer. See [`../02-facts/measured-from-corpus.md`](../02-facts/measured-from-corpus.md).')
R.append('- **Text** is not edited. Emails are shown in a fixed-width block exactly as archived. Forum posts are converted from '
         'the forum HTML: quotes of other users become `>` blocks and are not his words.')
R.append('- **Local source** points to the untouched file under `raw/` that the entry was parsed from.')
R.append('')
R.append('## Completeness checks')
R.append('')
R.append('- **BitcoinTalk:** the forum\'s own "show posts" pages for user 3 list 539 posts. All 539 IDs are in this archive and '
         'there is no extra one (checked 2026-12-05, pages saved in `raw/bitcointalk/`). His profile page shows a post count of 575, '
         'so 36 posts are counted by the forum but not publicly listed (deleted, or in boards that are not public).')
R.append('- **Cryptography list:** %d emails, the same count as the Nakamoto Institute archive.' % summary['by_group'].get('cryptography-list', 0))
R.append('- **bitcoin-list:** %d emails found in the full list archive. The community archive we started from had 15; '
         'the extra one is the reply of 22 February 2009.' % summary['by_group'].get('bitcoin-list', 0))
R.append('- **Private emails** exist only where the recipient or a court published them. Known gaps are listed in '
         '[`../06-leads/README.md`](../06-leads/README.md).')
R.append('')
R.append('Rebuild everything in this folder with `python -I scripts/build_corpus.py <repo root>`.')
R.append('')
with open(OUT + '/README.md', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(R))
print(json.dumps({k: v for k, v in summary.items() if k != 'files'}, indent=1, default=str))
