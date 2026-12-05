# On-chain: the transfers between Satoshi and Nicholas Bohm (February 2009)

In February 2009 Satoshi and Nicholas Bohm sent coins back and forth as a test, and wrote about it in emails that
became a court exhibit in 2024. The emails and the block chain match to the minute. That gives a short list of coins
and one address that were certainly under Satoshi's control, from evidence that does not depend on any mining analysis.

All chain data below was read from the Blockstream explorer API on 2026-12-05 and saved in `raw/chain/`.
Message numbers link to [`../01-messages/private-emails/nicholas-bohm.md`](../01-messages/private-emails/nicholas-bohm.md).

[Back to the artifacts index](README.md)

## The four transactions

| Block time (UTC) | Block | Transaction | What the chain shows | What the emails say |
|---|---|---|---|---|
| 2009-02-01 16:25 | 2616 | `7d73200eac9b66ea105fe63378c69f5d68663f925297117ed178deaddb6fc3d5` | 100 BTC to Bohm's address `1CHE5JRfc5mr8ZtVUP7nnsS5HC4bWcXoc6`, paid with the full rewards of blocks 2459 and 2485 | Satoshi, 1 February 2009: "BTW, I sent a transfer to your Bitcoin address in case you're curious what that looks like." Bohm's reply quotes his screen: "01/02/2009 16:25 ... +100.00" |
| 2009-02-02 18:21 | 2754 | `4b96658d39f7fd4241442e6dc9877c8ee0fe0d82477e6014e1681d1efe052c8d` | The full 50 BTC reward of block 688 moved to address `18jANvQ6AuVGJnea4EhmXiAf6bHR5qKjPB` | Not mentioned. The address is spent in the last row, so it was his |
| 2009-02-03 22:55 | 2914 | `d85a3b216f8d8fb27c83d340649966e0b1ae3124bcd8373ffb6284dd775c49e8` | Bohm sends 19 BTC (from his own block 1285) to `1GtkM4wviwohP192tec9g83hd9X5qtbk9j` | Satoshi, 3 February 2009, 22:29 UTC: "Sure, it's 1GtkM4wviwohP192tec9g83hd9X5qtbk9j" and "I'll send back +0.01 as a confirmation." |
| 2009-02-03 23:04 | 2915 | `66ac54c1a3196e839c32c7700fbd91ee37b1ed4a53332e491bf5ddcd3901d0b1` | 19.01 BTC to Bohm's address, paid from `18jANvQ6...`, with 30.99 BTC change to a new key | The "+0.01" he announced 35 minutes earlier |

## Coins and addresses this proves were his

| What | When | Status on 2026-12-05 |
|---|---|---|
| Reward of block 2459 (key `04c94e9201bc666a...`) | mined 2009-01-31 10:43 | spent by him on 2009-02-01 |
| Reward of block 2485 (key `0449beba546b46a5...`) | mined 2009-01-31 14:51 | spent by him on 2009-02-01 |
| Reward of block 688 (key `045e2fe4e8b458a8...`) | mined 2009-01-16 09:40 | moved by him on 2009-02-02 |
| Address `18jANvQ6AuVGJnea4EhmXiAf6bHR5qKjPB` | received 50 BTC on 2009-02-02 | spent by him on 2009-02-03 |
| Address `1GtkM4wviwohP192tec9g83hd9X5qtbk9j`, given by him in an email | received 19 BTC on 2009-02-03 | **never spent**: 19.00001761 BTC (the extra 1,761 satoshis are a dust deposit from 2026-11-08) |
| Change output of the 19.01 BTC payment (30.99 BTC, pay-to-public-key) | created 2009-02-03 | **never spent** |

## What this is good for

1. **A test of the "Patoshi" mining list.** Blocks 688, 2459 and 2485 are all on the published list of blocks attributed to
   the Satoshi miner (`raw/chain/patoshi-list-bensig.csv`, 21,953 blocks, from <https://github.com/bensig/patoshi-addresses>).
   Bohm's own block 1285, the control, is not on it. Three hits and one correct miss is a consistency check, not proof
   of the whole list, but it is the only check we have that rests on his own emails rather than on pattern analysis.
2. **He did spend mined coins in early 2009.** At least 150 BTC from three blocks, in the first month. "His coins never
   moved" is true of the period after that, not of January and February 2009.
3. **Two leftovers have not moved since.** 19 BTC on an address he typed into an email, and 30.99 BTC of change. Like
   the genesis and block 9 coins, they are places where a movement would be a strong sign of someone holding his keys.

## Limits

- Block times are set by the miner's clock and can be off by an hour or more.
- "Certainly his" rests on the exhibit being genuine. It was filed by Bohm with a signed witness statement and relied
  on in the judgment (see [`../03-people/nicholas-bohm.md`](../03-people/nicholas-bohm.md)).
- The email text comes from a third-party extraction of the exhibit PDFs. The address and amounts were checked
  against the chain, which is how the extraction was confirmed for these lines.
