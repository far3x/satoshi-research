"""Measure the mining fingerprint attributed to Satoshi ("Patoshi") on raw block data.

Usage:  python -X utf8 -I scripts/patoshi_pattern.py <repo root>

Inputs
  raw/chain/blockchair-blocks/*.tsv.gz   one row per block: height, time, nonce, coinbase data (Blockchair daily dumps)
  raw/chain/patoshi-list-bensig.csv      published list of block heights attributed to the Satoshi miner
  data/wallet_trace.json                 block rewards that his own emails prove he spent (optional)
Output
  data/patoshi_pattern.json              every number used in 07-wallets/

Two independent features are measured. The list was built by others mainly from the extraNonce (feature B), so the
nonce byte (feature A) is a check that does not depend on how the list was made.
"""
import collections
import csv
import glob
import gzip
import json
import os
import sys

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')

blocks = {}
for f in sorted(glob.glob(ROOT + '/raw/chain/blockchair-blocks/*.tsv.gz')):
    rows = gzip.open(f, 'rt', encoding='utf-8').read().split('\n')
    h = rows[0].split('\t')
    ix = {k: i for i, k in enumerate(h)}
    for r in rows[1:]:
        c = r.split('\t')
        if len(c) < len(h):
            continue
        blocks[int(c[ix['id']])] = {'time': c[ix['time']], 'nonce': int(c[ix['nonce']]), 'cb': c[ix['coinbase_data_hex']]}

listed = set()
for r in list(csv.reader(open(ROOT + '/raw/chain/patoshi-list-bensig.csv', encoding='utf-8')))[1:]:
    try:
        listed.add(int(r[0]))
    except ValueError:
        pass

heights = sorted(blocks)
top = heights[-1]
gaps = [h for h in range(heights[0], top + 1) if h not in blocks]


def extranonce(cb):
    """Version 0.1 to 0.3 coinbase: push(4 bytes of nBits) push(n bytes of extraNonce, little endian)."""
    try:
        b = bytes.fromhex(cb)
        if b[0] != 4:
            return None
        n = b[5]
        if not 1 <= n <= 4 or len(b) < 6 + n:
            return None
        return int.from_bytes(b[6:6 + n], 'little')
    except Exception:
        return None


IN_RANGE = set(range(0, 10)) | set(range(19, 59))     # the 50 byte values reported for the Satoshi miner


def lsb(n):
    return n & 0xFF


res = {'blocks_loaded': len(blocks), 'first_height': heights[0], 'last_height': top, 'missing_heights': len(gaps),
       'first_time': blocks[heights[0]]['time'], 'last_time': blocks[top]['time'],
       'listed_total': len(listed), 'listed_in_data': sum(1 for h in listed if h in blocks),
       'listed_last_height': max(listed), 'listed_last_time': blocks.get(max(listed), {}).get('time')}

# ---- feature A: lowest byte of the nonce
span_end = max(listed)
A = {'listed': collections.Counter(), 'other': collections.Counter()}
for h in heights:
    if h > span_end:
        break
    A['listed' if h in listed else 'other'][lsb(blocks[h]['nonce'])] += 1
for k in ('listed', 'other'):
    tot = sum(A[k].values())
    inr = sum(v for b, v in A[k].items() if b in IN_RANGE)
    res['nonce_' + k] = {'blocks': tot, 'in_range': inr, 'share_in_range': round(100.0 * inr / tot, 2) if tot else None,
                         'distinct_byte_values': len(A[k])}
res['nonce_expected_if_random'] = round(100.0 * len(IN_RANGE) / 256, 2)
res['nonce_hist_listed'] = [A['listed'].get(b, 0) for b in range(256)]
res['nonce_hist_other'] = [A['other'].get(b, 0) for b in range(256)]

# ---- feature B: extraNonce along the listed blocks
seq = [(h, extranonce(blocks[h]['cb'])) for h in sorted(listed) if h in blocks]
seq = [(h, e) for h, e in seq if e is not None]
ups = downs = same = 0
runs = 1
incs = []
for (h0, e0), (h1, e1) in zip(seq, seq[1:]):
    if e1 > e0:
        ups += 1
        incs.append((e1 - e0) / float(h1 - h0))
    elif e1 < e0:
        downs += 1
        runs += 1
    else:
        same += 1
incs.sort()
res['extranonce_listed'] = {'blocks': len(seq), 'next_higher': ups, 'next_lower_restart': downs, 'next_equal': same,
                            'runs': runs, 'median_increase_per_block_of_height': round(incs[len(incs) // 2], 2) if incs else None}
# the same statistic on everything else, as a contrast: many separate miners, so no steady climb
oth = [(h, extranonce(blocks[h]['cb'])) for h in heights if h not in listed and h <= span_end]
oth = [(h, e) for h, e in oth if e is not None]
ou = sum(1 for (a, x), (b, y) in zip(oth, oth[1:]) if y > x)
od = sum(1 for (a, x), (b, y) in zip(oth, oth[1:]) if y < x)
res['extranonce_other'] = {'blocks': len(oth), 'next_higher': ou, 'next_lower': od}

# ---- both features together
both = collections.Counter()
for h in heights:
    if h > span_end:
        break
    both[('listed' if h in listed else 'other', 'in' if lsb(blocks[h]['nonce']) in IN_RANGE else 'out')] += 1
res['confusion'] = {'%s_%s' % k: v for k, v in both.items()}

# ---- share of all blocks by month
by_month = collections.OrderedDict()
for h in heights:
    m = blocks[h]['time'][:7]
    d = by_month.setdefault(m, [0, 0])
    d[0] += 1
    if h in listed:
        d[1] += 1
res['by_month'] = [{'month': m, 'blocks': v[0], 'listed': v[1], 'share': round(100.0 * v[1] / v[0], 1)} for m, v in by_month.items()]

# ---- miner restarts: the extraNonce starts again from a low value when the program is started
restarts = []
for (h0, e0), (h1, e1) in zip(seq, seq[1:]):
    if e1 < e0:
        restarts.append({'height': h1, 'time': blocks[h1]['time'], 'extranonce_before': e0, 'extranonce_after': e1})
rh = collections.Counter(int(r['time'][11:13]) for r in restarts)
res['restarts'] = {'count': len(restarts), 'by_hour_utc': [rh.get(h, 0) for h in range(24)],
                   'first': restarts[:3], 'last': restarts[-3:]}
res['restart_list'] = restarts

# ---- pauses: longest stretches with no listed block
lt = [(h, blocks[h]['time']) for h in sorted(listed) if h in blocks]


def secs(t):
    import datetime
    return (datetime.datetime.strptime(t, '%Y-%m-%d %H:%M:%S') - datetime.datetime(1970, 1, 1)).total_seconds()


pauses = sorted(((secs(b[1]) - secs(a[1])) / 3600.0, a, b) for a, b in zip(lt, lt[1:]))[-15:]
res['pauses'] = [{'hours': round(g, 1), 'from_height': a[0], 'from_time': a[1], 'to_height': b[0], 'to_time': b[1],
                  'blocks_by_others_between': sum(1 for h in range(a[0] + 1, b[0]) if h in blocks and h not in listed)}
                 for g, a, b in reversed(pauses)]

# ---- hour of day of listed blocks against the rest (a machine left running shows no daily rhythm)
hl, ho = collections.Counter(), collections.Counter()
for h in heights:
    if h > span_end:
        break
    (hl if h in listed else ho)[int(blocks[h]['time'][11:13])] += 1
res['block_hours_listed'] = [hl.get(x, 0) for x in range(24)]
res['block_hours_other'] = [ho.get(x, 0) for x in range(24)]

# ---- ground truth from the payment tracing: who mined the block rewards that documented payments spent
truth = {}
tp = ROOT + '/data/wallet_trace.json'
if os.path.exists(tp):
    tr = json.load(open(tp, encoding='utf-8'))
    senders = tr.get('senders', {})

    def who(txid):
        for k, v in senders.items():
            if txid.startswith(k):
                return v
        return None

    def walk(n, owner, why):
        if n.get('coinbase'):
            truth.setdefault(n['block'], (owner, why))
        for f in n.get('from', []):
            walk(f, owner, why)

    alltx = [tr['first_tx']] + [t for a in tr['addresses'] if not a.get('invalid') for t in a.get('early', [])]
    for t in alltx:
        w = who(t['txid'])
        if w:
            for i in t['inputs']:
                walk(i, w[0], w[1])


def facts(h):
    b = blocks.get(h)
    return {'height': h, 'on_list': h in listed, 'time': b['time'] if b else None,
            'nonce_byte': lsb(b['nonce']) if b else None, 'nonce_byte_in_range': (lsb(b['nonce']) in IN_RANGE) if b else None,
            'extranonce': extranonce(b['cb']) if b else None}


res['truth_blocks'] = [dict(facts(h), owner=o, why=w) for h, (o, w) in sorted(truth.items())]
ts = [t for t in res['truth_blocks'] if t['owner'] == 'satoshi']
to = [t for t in res['truth_blocks'] if t['owner'] != 'satoshi']
res['truth_summary'] = {'satoshi_blocks': len(ts), 'satoshi_on_list': sum(1 for t in ts if t['on_list']),
                        'satoshi_nonce_in_range': sum(1 for t in ts if t['nonce_byte_in_range']),
                        'other_blocks': len(to), 'other_on_list': sum(1 for t in to if t['on_list']),
                        'other_nonce_in_range': sum(1 for t in to if t['nonce_byte_in_range'])}

# ---- case study: the block whose reward moved on 5 December 2026
case = 30178
if case in blocks:
    prev = max((h for h in listed if h < case and h in blocks), default=None)
    nxt = min((h for h in listed if h > case and h in blocks), default=None)
    res['case_30178'] = dict(facts(case), prev_listed=facts(prev) if prev is not None else None,
                             next_listed=facts(nxt) if nxt is not None else None)

with open(ROOT + '/data/early_blocks.csv', 'w', encoding='utf-8', newline='') as fh:
    c = csv.writer(fh)
    c.writerow(['height', 'time_utc', 'nonce', 'nonce_low_byte', 'nonce_byte_in_set', 'extranonce', 'coinbase_data_hex', 'on_miner_list'])
    for h in heights:
        b = blocks[h]
        c.writerow([h, b['time'], b['nonce'], lsb(b['nonce']), int(lsb(b['nonce']) in IN_RANGE), extranonce(b['cb']), b['cb'], int(h in listed)])

json.dump(res, open(ROOT + '/data/patoshi_pattern.json', 'w', encoding='utf-8'), indent=1)
show = {k: v for k, v in res.items() if not k.startswith('nonce_hist') and k not in ('by_month', 'restart_list', 'truth_blocks', 'pauses')}
print(json.dumps(show, indent=1))
print('months:', [(m['month'], m['blocks'], m['share']) for m in res['by_month']])
print('pauses:', [(p['hours'], p['from_time'][:10], p['to_time'][:10], p['blocks_by_others_between']) for p in res['pauses']])
