"""Make a cleaned copy of Nicholas Bohm's exhibit NB1 (COPA v Wright) from the public text mirror of the trial bundle.

Usage:  python -X utf8 -I scripts/prepare_bohm.py <folder with rows-0.json, rows-100.json, rows-200.json> <repo root>

Input: the rows of the Hugging Face dataset YL95/copa_v_wright_CPT_raw as returned by
       https://datasets-server.huggingface.co/rows?dataset=YL95%2Fcopa_v_wright_CPT_raw&config=default&split=train&offset=N&length=100
Output: raw/copa-trial-mirror/bohm-exhibit-nb1.json

Only the exhibit emails are kept. Each email appears twice in the bundle; one copy is kept. Page footers added by the
print-to-PDF step are removed. Bohm's signature block (home address, phone numbers, key fingerprint) is removed
because this repo does not store private details of individuals. Nothing else is changed here.
"""
import json
import re
import sys

SRC = sys.argv[1].replace('\\', '/').rstrip('/')
ROOT = sys.argv[2].replace('\\', '/').rstrip('/')

rows = []
for off in (0, 100, 200):
    rows += [r['row'] for r in json.load(open('%s/rows-%d.json' % (SRC, off), encoding='utf-8'))['rows']]
docs = [r for r in rows if r['folder name'].startswith('Nicholas Bohm Witness Statement - Exhibit')]

# A signature block is found by its shape, so that no part of the address has to be written in this script:
# a line holding only "--", followed within a few lines by phone numbers or a key fingerprint.
SIG_TAIL = re.compile(r'^\s*(Phone|Mobile)\b|PGP public key ID|^\s*[0-9A-F]{4}( [0-9A-F]{4}){3,}')
PHONE = re.compile(r'\(\+44 \d{4} \d{6}\)|\b0\d{4} \d{6}\b')
LIG = {'\ufb01': 'fi', '\ufb00': 'ff', '\ufb02': 'fl', '\ufb03': 'ffi', '\ufb04': 'ffl'}

seen = {}
for r in sorted(docs, key=lambda r: r['file name']):
    m = re.match(r'^(\d{8})-(.*)-(\d+)(\(\d+\.\d+\))?\.pdf$', r['file name'])
    if not m:
        continue
    key = (m.group(1), m.group(3))
    if key in seen:
        continue
    text = r['text'].replace('\r', '')
    for a, b in LIG.items():
        text = text.replace(a, b)
    text = text.replace('\\\\', '\\')   # the mirror doubles every backslash in Windows paths
    lines = text.split('\n')
    hdr = {}
    i = 0
    while i < len(lines) and i < 8:
        mm = re.match(r'^(Subject|From|Date|To|CC|BCC):\s?(.*)$', lines[i])
        if not mm or mm.group(1).lower() in hdr:
            break
        hdr[mm.group(1).lower()] = mm.group(2).strip()
        i += 1
    body = '\n'.join(lines[i:])
    # page footer: "<subject> mailbox:///...\n<n> of <m> dd/mm/yyyy, hh:mm"
    body = re.sub(r'(?:%s)? ?mailbox:///\S*\s*\n\d+ of \d+ \d\d/\d\d/\d{4}, \d\d:\d\d\n?' % re.escape(hdr.get('subject', '\x00')), '\n', body)
    body = re.sub(r'[^\n]*mailbox:///\S*\s*\n\d+ of \d+ \d\d/\d\d/\d{4}, \d\d:\d\d\n?', '\n', body)
    L = body.split('\n')
    out, i = [], 0
    while i < len(L):
        if L[i].strip() == '--':
            j, last = i + 1, None
            while j < len(L) and j <= i + 8 and L[j].strip():
                if SIG_TAIL.search(L[j]) or PHONE.search(L[j]):
                    last = j
                j += 1
            if last is not None:
                out.append('[signature block removed: home address, phone numbers, key fingerprint]')
                i = last + 1
                continue
        out.append(L[i])
        i += 1
    body = '\n'.join(out).strip('\n')
    seen[key] = {'file': r['file name'], 'date8': m.group(1), 'id': m.group(3), 'subject': hdr.get('subject', ''),
                 'from': hdr.get('from', ''), 'to': hdr.get('to', ''), 'cc': hdr.get('cc', ''),
                 'date_display': hdr.get('date', ''), 'body': body}

items = sorted(seen.values(), key=lambda d: (d['date8'], int(d['id'])))
meta = {
    'what': 'Emails in exhibit NB1 to the witness statement of Nicholas Bohm, COPA v Wright (UK High Court, 2024)',
    'origin': 'https://huggingface.co/datasets/YL95/copa_v_wright_CPT_raw (third-party text extraction of the trial bundle PDFs)',
    'fetched': '2026-12-05',
    'changes': 'duplicates dropped; print footers removed; f-ligature characters expanded; doubled backslashes halved; '
               'Bohm signature block removed (home address, phone numbers, key fingerprint). '
               'Characters lost by the PDF extraction are left as U+FFFD.',
    'emails': items,
}
with open(ROOT + '/raw/copa-trial-mirror/bohm-exhibit-nb1.json', 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(meta, fh, ensure_ascii=False, indent=1)
leak = [d['file'] for d in items if PHONE.search(d['body']) or 'PGP public key ID' in d['body']]
print('emails kept', len(items), '| from satoshi', sum(1 for d in items if 'satoshi' in d['from'].lower()),
      '| to or cc list', sum(1 for d in items if 'bitcoin-list' in (d['to'] + d['cc']).lower()),
      '| signature lines left', len(leak), leak[:3])
