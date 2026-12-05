# Artifact: the genesis block (block 0) and the first blocks

Compiled 2026-12-05. Chain values were read today from the Blockstream explorer API (URLs given). Source code values were measured from the v0.1 source inside `raw/lugaxker-nakamoto-archive/src/bitcoin-0.1.0.tgz`.

## Block 0

| Field | Value | Source |
|-------|-------|--------|
| Hash | `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f` | https://blockstream.info/api/block-height/0 |
| Timestamp (nTime) | 1231006505 = 2009-01-03 18:15:05 UTC | https://blockstream.info/api/block/000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f |
| Version | 1 | same |
| Bits | 486604799 (0x1d00ffff), difficulty 1.0 | same |
| Nonce | 2083236893 | same |
| Merkle root (also the only txid) | `4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b` | same |
| Size | 285 bytes, 1 transaction | same |
| Previous block | none | same |

The same constants are hard coded in `main.cpp` of the v0.1 source: `block.nTime = 1231006505; block.nBits = 0x1d00ffff; block.nNonce = 2083236893;` (lines 1468 to 1470, measured). The block was not received from a peer; every node builds it from this code.

## The embedded text

- Coinbase scriptSig (hex): `04ffff001d0104455468652054696d65732030332f4a616e2f32303039204368616e63656c6c6f72206f6e206272696e6b206f66207365636f6e64206261696c6f757420666f722062616e6b73`. Source: https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b
- The last 69 bytes decode (measured, ASCII) to: `The Times 03/Jan/2009 Chancellor on brink of second bailout for banks`
- In the source it is the variable `pszTimestamp` (line 1456 of `main.cpp`, measured). The variable name shows the stated purpose: a timestamp, proof the block was not made before that date.
- The date is written day first with a three letter month ("03/Jan/2009"). Measured.
- The headline is from the UK newspaper The Times of 3 January 2009. The New Yorker describes it as "a reference to a Times of London article": https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency
- The Chain Bulletin analysis says the text matches the print front page, while the article on the Times website carried a different title, "Chancellor Alistair Darling on brink of second bailout for banks", and argues from this that the author saw the UK print edition. It also lists ways someone outside the UK could have seen the print headline (a page of front page images on the Times site, an e-paper edition, a Reuters press digest). [analysis] Source: https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know

## The reward and the address

- Output: 50 BTC (5,000,000,000 satoshi) paid to a raw public key (pay-to-pubkey): `04678afdb0fe5548271967f1a67130b7105cd6a828e03909a67962e0ea1f61deb649f6bc3f4cef38c4f35504e51ec112de5c384df7ba0b8d578a4c702b6bf11d5f`. Source: https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b
- Address form of that key: `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa`. I derived this from the public key myself (SHA-256, RIPEMD-160, Base58Check) and it matches the address given on the Bitcoin Wiki: https://en.bitcoin.it/wiki/Genesis_block
- In the v0.1 source the key is written as the big number constant `0x5F1DF16B...8A6704`, which is the same 65 bytes in reverse order (measured: reversing the source constant gives exactly the on-chain key).
- The 50 BTC cannot be spent. The explorer shows the output as unspent (`"spent": false`): https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b/outspends . The Bitcoin Wiki says the reward "can't be spent due to a quirk in the way that the genesis block is expressed in the code. It is not known if this was done intentionally or accidentally.": https://en.bitcoin.it/wiki/Genesis_block
- People have sent coins to the address since. Today the explorer counts 83,655 funded outputs totalling 57.73910941 BTC on the address form (this count excludes the original 50 BTC pay-to-pubkey output) and zero spent outputs: https://blockstream.info/api/address/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
- The Bitcoin Wiki notes it is unknown whether Satoshi holds a private key for this address "if one existed at all": https://en.bitcoin.it/wiki/Genesis_block

## The gap before block 1

| Block | Hash | Timestamp (UTC) | Source |
|-------|------|-----------------|--------|
| 0 | `000000000019d668...8ce26f` | 2009-01-03 18:15:05 | as above |
| 1 | `00000000839a8e6886ab5951d76f411475428afc90947ee320161bbf18eb6048` | 2009-01-09 02:54:25 | https://blockstream.info/api/block/00000000839a8e6886ab5951d76f411475428afc90947ee320161bbf18eb6048 |
| 9 | `000000008d9dc510f23c2657fc4f67bea30078cc05a90eb89e84cc475c080805` | 2009-01-09 03:54:39 | https://blockstream.info/api/block/000000008d9dc510f23c2657fc4f67bea30078cc05a90eb89e84cc475c080805 |
| 170 | `00000000d1145790a8694403d4063f323d499e655c83426834d4ce2f8dd4a2ee` | 2009-01-12 03:30:25 | https://blockstream.info/api/block/00000000d1145790a8694403d4063f323d499e655c83426834d4ce2f8dd4a2ee |

- Gap between block 0 and block 1: 463,160 seconds = 5 days, 8 hours, 39 minutes, 20 seconds (measured from the two timestamps). The Bitcoin Wiki rounds this to "a full 6 days".
- Block 1 was mined about 7.5 hours after the v0.1 release announcement (announcement Date header: Fri, 09 Jan 2009 03:27:40 +0800 = 2009-01-08 19:27:40 UTC; measured from the cryptography list archive, page https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html).
- Two explanations offered on the Bitcoin Wiki: the block was built later with a timestamp set back to match the headline, or it was mined around 3 January and the network was only started on 9 January. Neither is proven. https://en.bitcoin.it/wiki/Genesis_block
- Block 1's own coinbase output is unspent today: https://blockstream.info/api/tx/0e3e2357e806b6cdb1f70b54c3a3a17b6714ee1f0e68bebb44a74b1efd512098/outspends

## Block 9 and the first transaction (block 170)

- Block 9 coinbase paid 50 BTC to public key `0411db93e1dcdb8a016b49840f8c53bc1eb68a382e97b1482ecad7b148a6909a5cb2e0eaddfb84ccf9744464f82e160bfa9b8b64f9d4c03f999b8643f656b412a3` (address form, derived by me: `12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S`). Coinbase txid `0437cd7f8525ceed2324359c2d0ba26006d92d856a9c20fa0241106ee5a597c9`. Source: https://blockstream.info/api/block/000000008d9dc510f23c2657fc4f67bea30078cc05a90eb89e84cc475c080805/txids and the transaction below.
- Transaction `f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16` in block 170 spends that coinbase: 10 BTC to public key `04ae1a62fe09c5f51b13905f07f06b99a2f7159b2225f374cd378d71302fa28414e7aab37397f554a7df5f142c21c1b7303b8a0626f1baded5c72a704f7e6cd84c` (address form, derived: `1Q2TWHE3GMdB6BZKafqwxXtWAWgFt5Jvm3`) and 40 BTC change back to the block 9 key. Fee zero. Source: https://blockstream.info/api/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16
- Hal Finney wrote in 2013: "I mined block 70-something, and I was the recipient of the first bitcoin transaction, when Satoshi sent ten coins to me as a test." Source: https://bitcointalk.org/index.php?topic=155054.0 . This is the link between the block 9 key and Satoshi: whoever signed the block 170 transaction held the block 9 key, and the recipient says the sender was Satoshi.
- The 40 BTC change output was spent again in block 181 (2009-01-12 06:02:13 UTC). The 10 BTC output stayed unspent until block 92240 (block time 1289939967, 2010-11-16). Source: https://blockstream.info/api/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16/outspends

## An earlier genesis block in the November 2008 source

The pre-release source that Satoshi circulated privately in November 2008 has a different genesis block. Measured from `main.cpp` in `raw/lugaxker-nakamoto-archive/src/bitcoin-nov08.tgz`:

- `hashGenesisBlock = 0x000006b15d1327d67e971d1de9116bd60a3a01556c91b6ebaa416ebc0cfaa646`
- `block.nTime = 1221069728` = 2008-09-10 18:02:08 UTC, `block.nBits = 20`, `block.nNonce = 141755`
- No headline text; the coinbase scriptSig is just the number 247422313; output value 10000 with `COIN = 1000000` (six decimal places at that stage, not eight).

So a test chain existed in code by 10 September 2008, and the Times headline block replaced it for the public launch.

## Unverified

- Why the genesis output is unspendable: I quote the Bitcoin Wiki. I did not open the linked Stack Exchange answer (the site refused the request) and did not trace the code path myself.
- Whether the genesis block was mined on 3 January 2009 or built later. No primary evidence settles it.
- I did not view an image of the Times front page myself; the print versus web headline difference is the Chain Bulletin's report.
