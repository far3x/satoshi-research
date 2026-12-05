# Wallets: how to tell which coins are his

There is no "Satoshi wallet". There are thousands of separate keys, and the evidence for each is of a different strength. This folder sorts them into tiers, shows the evidence for each tier, and gives a procedure for checking any address or coin.

[Back to the root](../README.md)

## The tiers

| Tier | What is in it | Evidence | Size | File |
|---|---|---|---|---|
| 1. Certain | Coins and addresses named in verified messages, with the chain showing the same payment | His own words, or the recipient's, plus the chain | 5 block rewards he mined; 4 places still holding about 117.99 BTC | [`tier-1-certain.md`](tier-1-certain.md) |
| 2. Linked by the chain | Change and follow-on outputs of tier 1 payments | Standard chain logic: the change of a payment belongs to the payer | Included in the tier 1 tables | [`tier-1-certain.md`](tier-1-certain.md) |
| 3. Mining pattern | Block rewards that carry the two-part fingerprint of one early miner | Statistical, and tested: 5 of 5 proven-his blocks are on the list, 0 of 59 proven-other blocks are | 21,953 blocks, about 1,097,650 BTC if all 50 BTC rewards | [`mining-pattern.md`](mining-pattern.md) |
| 4. Claims | Labels, dust, "old wallet woke up" posts | None until checked | Open-ended | [`claims-and-labels.md`](claims-and-labels.md) |

## How coins get linked to each other

1. **Named in a message.** He wrote the address, or the other person did, and the amount and time match the chain. Strongest.
2. **Change.** When he paid 19.01 BTC from a 50 BTC coin, the other 30.99 went to a new key of his. Same owner as the payment.
3. **Spent together.** Coins used as inputs of one transaction were controlled by one party at that moment.
4. **Same machine.** Block rewards whose nonce byte and extraNonce follow the fingerprint came from one miner setup.

Links 1 to 3 are facts about control at a moment in time. Link 4 is a statistical statement about a machine. None of them says who holds the keys today.

## Procedure: checking any address or coin

1. **Find the coin's origin.** Follow the inputs back until you reach block rewards. Note their heights.
2. **Tier 1 first.** Compare addresses, keys and block heights with [`tier-1-certain.md`](tier-1-certain.md) and `data/tier1_coins.csv`.
3. **If it is a block reward mined before June 2010,** test both features:
   - nonce low byte in 0 to 9 or 19 to 58;
   - extraNonce higher than the nearest listed block before it and lower than the nearest listed block after it.
   Both true: tier 3. Only the byte: nothing (one block in five passes by chance). `data/early_blocks.csv` has both values for every block.
4. **If it is not a block reward,** the question becomes who spent the tier 1 or tier 3 coin it descends from, and when. After the first spend the coin is someone's payment and stops telling you anything about him.
5. **Ignore incoming deposits.** Anyone can send to any address.
6. **A movement is a key event, not an identity event.** It proves someone has the key. Say that, and nothing more, until there is a signed message.

## Numbers at a glance

| | |
|---|---|
| Blocks in our data | 63,562 (to 2010-06-30) |
| Blocks on the published miner list | 21,953 |
| Listed blocks whose nonce byte is in the 50-value set | 21,953 of 21,953 (100.00%) |
| Other blocks whose nonce byte is in the set | 20.15% (chance: 19.53%) |
| Proven-his blocks on the list | 5 of 5 |
| Proven-other blocks on the list | 0 of 59 |
| Miner restarts found | 286 |

## Files

- [`tier-1-certain.md`](tier-1-certain.md): the documented exchanges, proven blocks, where his coins still sit, and the control blocks.
- [`mining-pattern.md`](mining-pattern.md): the two features measured, the test against known blocks, monthly share, restarts, pauses, the December 2026 case.
- [`claims-and-labels.md`](claims-and-labels.md): what does not count and what would make it count.
- `../data/tier1_coins.csv`, `../data/early_blocks.csv`, `../data/wallet_trace.json`, `../data/patoshi_pattern.json`: the data behind the tables.

Rebuild: `trace_wallets.py`, then `patoshi_pattern.py`, then `build_wallets.py` (all in `scripts/`).

