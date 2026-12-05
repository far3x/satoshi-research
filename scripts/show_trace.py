"""Print data/wallet_trace.json as an indented tree (a reading aid, writes nothing).

Usage:  python -X utf8 -I scripts/show_trace.py <repo root> [max transactions per address]
"""
import json
import sys

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 8
d = json.load(open(ROOT + '/data/wallet_trace.json', encoding='utf-8'))


def show_in(n, ind=6):
    tag = ('BLOCK REWARD of block %d' % n['block']) if n['coinbase'] else ('tx in block %d' % n['block'])
    print(' ' * ind + '<- %.2f  %s  %s  %s' % (n['value'], tag, n['time'], n['address'] or ('key ' + (n['pubkey'] or '')[:16])))
    for f in n['from']:
        show_in(f, ind + 3)


def show(t):
    print('   tx %s  block %d  %s%s' % (t['txid'][:16], t['block'], t['time'], '  (block reward)' if t['coinbase'] else ''))
    for i in t['inputs']:
        show_in(i)
    for o in t['outputs']:
        print('      -> %.4f  %s  | %s' % (o['value'], o['address'] or ('key ' + (o['pubkey'] or '')[:16]),
                                           ('spent ' + str(o['spent_time'])) if o['spent'] else 'UNSPENT'))


print('FIRST TRANSACTION')
show(d['first_tx'])
for a in d['addresses']:
    if a.get('invalid'):
        print('\n%s [%s] not a valid address' % (a['address'], a['owner']))
        continue
    print('\n%s [%s] txs %d, received %.4f, balance %.8f, after 2010: %d txs' % (
        a['address'], a['owner'], a['tx_count'], a['received'], a['balance'], a['later_txs']))
    for t in a['early'][:LIMIT]:
        show(t)
