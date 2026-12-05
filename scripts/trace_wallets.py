"""Trace the payments that Satoshi's own messages document, and save what the chain shows.

Usage:  python -X utf8 -I scripts/trace_wallets.py <repo root>

For each address that appears in the correspondence the script downloads its transactions from the Blockstream
explorer, then follows the inputs of each early transaction back to the block reward they came from (up to four
steps), and records what happened to every output. Everything fetched is cached in raw/chain/.
Output: data/wallet_trace.json (read by scripts/build_wallets.py).
"""
import datetime
import json
import os
import sys
import time
import urllib.request

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
CACHE = ROOT + '/raw/chain'
API = 'https://blockstream.info/api'

# address, whose it is, and the message that establishes that
# address, whose it is, the message that establishes that, and the window in which the exchange with Satoshi took place
# (addresses of other people stayed in use for years; only the window is traced)
ADDRESSES = [
    ('1NSwywA5Dvuyw89sfs3oLPvLiDNGf48cPD', 'satoshi', 'He gave it to Hal Finney on 12 January 2009: "You can send to my Bitcoin address if you want to"', '2009-01-01', '2010-12-31'),
    ('12higDjoCCNXSA95xZMWUdPvXNmkAduhWv', 'Dustin Trammell', 'Trammell reports a transfer received from Satoshi on this address, 18 January 2009', '2009-01-12', '2009-01-31'),
    ('1CHE5JRfc5mr8ZtVUP7nnsS5HC4bWcXoc6', 'Nicholas Bohm', 'Bohm quotes his screen showing a +100.00 transfer from Satoshi on this address, 1 February 2009', '2009-01-25', '2009-07-31'),
    ('1GtkM4wviwohP192tec9g83hd9X5qtbk9j', 'satoshi', 'He gave it to Nicholas Bohm on 3 February 2009: "Sure, it\'s 1GtkM4w..."', '2009-01-01', '2010-12-31'),
    ('1PhUXucRd8FzQved2KGK3g1eKfTHPGjgFu', 'satoshi', 'He gave it to Mike Hearn on 14 April 2009: "If you send to 1PhUXuc..."', '2009-01-01', '2010-12-31'),
    ('1JuEjh9znXwqsy5RrnKqgzqY4Ldg7rnj5n', 'Mike Hearn', 'Hearn, 18 April 2009: "I sent you 32.51 coins, my bitcoin address is 1JuEjh9..."', '2009-04-01', '2009-06-30'),
    ('1auaDZCFYqaGx4FKS5WenNfurk2SkoDu4h', 'unknown', 'Used by Satoshi as an example address in a forum post, June 2010', '2009-01-01', '2010-12-31'),
]
# the first transaction between two people: block 9 reward, 10 BTC to Hal Finney, 12 January 2009
FIRST_TX = 'f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16'
CUTOFF = 1293840000   # only look at activity before 2011; later movements on these addresses are other people's


def get(path, name):
    fn = '%s/%s.json' % (CACHE, name)
    if os.path.exists(fn):
        return json.load(open(fn, encoding='utf-8'))
    for attempt in range(4):
        try:
            req = urllib.request.Request(API + path, headers={'User-Agent': 'Mozilla/5.0'})
            data = json.load(urllib.request.urlopen(req, timeout=40))
            json.dump(data, open(fn, 'w', encoding='utf-8'))
            time.sleep(0.35)
            return data
        except Exception as e:
            if getattr(e, 'code', None) == 400:
                return None     # the explorer rejects the string: not a valid address
            time.sleep(2 + 3 * attempt)
    raise RuntimeError('could not fetch ' + path)


def all_txs(addr):
    """Every confirmed transaction of an address, oldest last (the explorer pages 25 at a time)."""
    out, last, page = [], None, 0
    while True:
        path = '/address/%s/txs/chain' % addr + ('/' + last if last else '')
        chunk = get(path, 'address-%s-txs-%d' % (addr, page))
        if not chunk:
            break
        out += chunk
        if len(chunk) < 25 or page > 40:
            break
        last, page = chunk[-1]['txid'], page + 1
    return out


def tx(txid):
    return get('/tx/' + txid, 'tx-' + txid)


def when(t):
    return datetime.datetime.utcfromtimestamp(t['status']['block_time']).strftime('%Y-%m-%d %H:%M')


def origin(txid, vout, depth=0):
    """Follow one input back to block rewards. Returns a list of steps."""
    t = tx(txid)
    o = t['vout'][vout]
    node = {'txid': txid, 'vout': vout, 'value': o['value'] / 1e8, 'block': t['status']['block_height'], 'time': when(t),
            'type': o.get('scriptpubkey_type'), 'address': o.get('scriptpubkey_address'),
            'pubkey': o['scriptpubkey'][2:-2] if o.get('scriptpubkey_type') == 'p2pk' else None,
            'coinbase': bool(t['vin'][0].get('is_coinbase')), 'from': []}
    if not node['coinbase'] and depth < 3 and len(t['vin']) <= 6:
        for i in t['vin']:
            node['from'].append(origin(i['txid'], i['vout'], depth + 1))
    return node


def describe(t):
    sp = get('/tx/%s/outspends' % t['txid'], 'outspends-' + t['txid'])
    return {
        'txid': t['txid'], 'block': t['status']['block_height'], 'time': when(t),
        'inputs': [origin(i['txid'], i['vout']) for i in t['vin'] if not i.get('is_coinbase')],
        'coinbase': bool(t['vin'][0].get('is_coinbase')),
        'outputs': [{'n': n, 'value': o['value'] / 1e8, 'type': o.get('scriptpubkey_type'), 'address': o.get('scriptpubkey_address'),
                     'pubkey': o['scriptpubkey'][2:-2] if o.get('scriptpubkey_type') == 'p2pk' else None,
                     'spent': bool(s.get('spent')), 'spent_by': s.get('txid'),
                     'spent_time': (datetime.datetime.utcfromtimestamp(s['status']['block_time']).strftime('%Y-%m-%d %H:%M')
                                    if s.get('spent') and s.get('status', {}).get('block_time') else None)}
                    for n, (o, s) in enumerate(zip(t['vout'], sp))],
    }


# Who created each traced transaction, as the emails establish it. This is the ground truth used to test
# the mining pattern: the block rewards spent by a transaction were mined by its sender.
SENDERS = {
    'f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16': ('satoshi', 'First transaction: 10 BTC to Hal Finney, 12 January 2009'),
    '7d73200eac9b66ea105fe63378c69f5d68663f925297117ed178deaddb6fc3d5': ('satoshi', '100 BTC to Nicholas Bohm, 1 February 2009 ("I sent a transfer to your Bitcoin address")'),
    '66ac54c1a3196e839c32c7700fbd91ee37b1ed4a53332e491bf5ddcd3901d0b1': ('satoshi', '19.01 BTC back to Nicholas Bohm, 3 February 2009 ("I\'ll send back +0.01")'),
    'ea84d39ef6f7b3b2': ('satoshi', '50 BTC to Mike Hearn, 18 April 2009 ("I sent back 32.51 and 50.00")'),
    'd85a3b216f8d8fb27c83d340649966e0b1ae3124bcd8373ffb6284dd775c49e8': ('Nicholas Bohm', '19 BTC from Bohm to Satoshi, 3 February 2009'),
    'ed7eec75f884fbc0': ('Mike Hearn', '32.51 BTC from Hearn to Satoshi, 18 April 2009 ("I sent you 32.51 coins")'),
    '2c230fa752edc229': ('Mike Hearn', '50 BTC from Hearn to Satoshi, 18 April 2009 ("I sent you back 50")'),
    '6f7cf9580f1c2dfb': ('Dustin Trammell', 'Trammell moving his own coins from work to home, January 2009 ("I sent myself 100.00")'),
    '90ff15e5a8059397': ('Dustin Trammell', 'Trammell moving his own coins to the same address, January 2009'),
    '59bf8acbc9d60dfa': ('Dustin Trammell', 'Trammell moving his own coins to the same address, January 2009'),
    '8ed5a0af151cdbc8': ('Dustin Trammell', 'Trammell moving his own coins to the same address, January 2009'),
    '5559270f3e12c0b9': ('Dustin Trammell', 'Trammell moving his own coins to the same address, January 2009'),
    '0da3014156ed70f8': ('Dustin Trammell', 'Trammell moving his own coins to the same address, January 2009'),
}


def follow_change(first):
    """Follow the change of the first transaction (it returns to the block 9 key each time) until it stops."""
    steps, cur, key = [], first, first['inputs'][0]['pubkey']
    for _ in range(20):
        nxt = next((o for o in cur['outputs'] if o['pubkey'] == key and o['spent']), None)
        if not nxt:
            break
        cur = describe(tx(nxt['spent_by']))
        steps.append(cur)
    return steps


first = describe(tx(FIRST_TX))
out = {'fetched': '2026-12-05', 'addresses': [], 'first_tx': first, 'first_tx_change_chain': follow_change(first),
       'senders': SENDERS}
def stamp(day, end=False):
    d = datetime.datetime.strptime(day, '%Y-%m-%d')
    return (d + datetime.timedelta(days=1 if end else 0) - datetime.datetime(1970, 1, 1)).total_seconds()


for addr, owner, basis, w0, w1 in ADDRESSES:
    stats = get('/address/' + addr, 'address-' + addr)
    if stats is None:
        out['addresses'].append({'address': addr, 'owner': owner, 'basis': basis, 'invalid': True})
        print(addr, 'is not a valid address (checksum fails): never usable')
        continue
    txs = all_txs(addr)
    c = stats['chain_stats']
    early = [t for t in txs if stamp(w0) <= t['status'].get('block_time', 9e12) < stamp(w1, True)]
    out['addresses'].append({
        'address': addr, 'owner': owner, 'basis': basis, 'tx_count': c['tx_count'],
        'received': c['funded_txo_sum'] / 1e8, 'spent': c['spent_txo_sum'] / 1e8,
        'balance': (c['funded_txo_sum'] - c['spent_txo_sum']) / 1e8, 'window': [w0, w1],
        'early': [describe(t) for t in sorted(early, key=lambda t: t['status']['block_height'])],
        'later_txs': len(txs) - len(early),
    })
    print(addr, owner, '| txs', c['tx_count'], '| received', c['funded_txo_sum'] / 1e8, '| balance', (c['funded_txo_sum'] - c['spent_txo_sum']) / 1e8,
          '| before 2011:', len(early))
json.dump(out, open(ROOT + '/data/wallet_trace.json', 'w', encoding='utf-8'), indent=1)
print('written data/wallet_trace.json')
