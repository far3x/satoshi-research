# Tier 4: claims and labels

Things that get called "Satoshi's wallet" without meeting tier 1, 2 or 3. Nothing here is wrong by definition. It is just not shown, and each item says what would move it up.

[Back to the wallets overview](README.md)

| Kind of claim | Example | Why it is not enough | What would settle it |
|---|---|---|---|
| A label on an analytics site | Arkham showed "Satoshi Nakamoto: Patoshi Mining Wallet" on the address that moved 50 BTC on 5 December 2026, then changed it to "Miner" the same day | A label is the company's own inference and can be edited at any time | Check the block yourself with the two features in [`mining-pattern.md`](mining-pattern.md). For that block the check passes |
| "A 2009 wallet woke up" | Any old block reward that moves | Thousands of people mined in 2009 and 2010. In our data 28,021 blocks from the period are not on the list | Height on the list, nonce byte in the set, extraNonce on the rising line |
| Small deposits ("dust") arriving on old addresses | The 19 BTC address in tier 1 received 1,761 satoshis on 8 November 2026 | Anyone can send to any address. Dust shows that someone is marking or messaging old addresses, not who owns them | Nothing. Incoming payments never identify an owner |
| Deposits on the genesis address | Strangers have sent coins to `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa` for years | Same as above | A spend from that address of coins other than the block 0 reward |
| A signed message offered as proof | Past claimants have shown signatures that turned out to be copied or invalid | A signature only counts if it is made with a tier 1 key over a fresh message that you choose | Verify it yourself against a key from [`tier-1-certain.md`](tier-1-certain.md) |
| "The million coins" as one wallet | The total is often quoted as a balance | It is about 21,953 separate 50 BTC rewards on 21,953 different keys, attributed by the pattern, with no single address | Treat it as tier 3, per block |

