# The mining pattern: what actually separates one early miner from the others

Measured by `scripts/patoshi_pattern.py` on 63,562 blocks (height 0 to 63561, 2009-01-03 to 2010-06-30) from Blockchair's daily block files (`raw/chain/blockchair-blocks/`), compared with the published list of 21,953 block heights attributed to the Satoshi miner (`raw/chain/patoshi-list-bensig.csv`). 21,953 of the listed blocks fall inside our data.

[Back to the wallets overview](README.md)

The pattern was first described by Sergio Demian Lerner and is usually called "Patoshi". The list we test was made by other people. What follows is our own measurement of it.

## Feature A: the lowest byte of the nonce

Every block has a nonce, a number the miner changes until the block is valid. A normal miner ends up with any of 256 values in its lowest byte. This miner only ever produced 50 of them: 0 to 9 and 19 to 58.

| Blocks | Count | Low byte in the 50-value set | Share | Different byte values seen |
|---|---|---|---|---|
| On the list | 21,953 | 21,953 | 100.00% | 50 |
| All other blocks in the same period | 28,021 | 5,647 | 20.15% | 256 |
| Expected by chance (50 of 256) | | | 19.53% | |

This feature was not used to build the list (the list comes mainly from feature B), so it is an independent check: a list drawn up from one property turns out to obey a second property with no exception.

On its own the byte is weak for a single block, because about one block in five from any miner lands in the set by chance.

## Feature B: the extraNonce keeps climbing

The block reward transaction holds a counter called the extraNonce. The original software reset it when the program started and increased it as it worked. Blocks from one continuously running machine therefore show a counter that keeps rising from block to block, at that machine's own rate. Blocks from other machines sit on their own separate lines.

| Sequence | Blocks | Next block has a higher counter | Next block has a lower counter |
|---|---|---|---|
| Listed blocks in order | 21,953 | 21,660 (98.7%) | 286 restarts |
| All other blocks in order | 28,021 | 15,327 (54.7%) | 12,589 |

The listed blocks form 287 rising runs over 21,953 blocks. The other blocks, which are a mix of many machines, go up or down about as often as a coin flip. The median rise between two listed blocks is 4.0 counter steps per block of chain height.

## The test that matters: blocks whose miner we know from emails

| Group | Blocks | On the list | Nonce byte in the set |
|---|---|---|---|
| Mined by Satoshi (proven by his payments to Finney, Bohm and Hearn) | 5 | **5 of 5** | 5 of 5 |
| Mined by other people (Trammell, Bohm, Hearn, proven by their own payments) | 59 | **0 of 59** | 12 of 59 |

Every block we can prove was his is on the list, and none of the blocks we can prove were someone else's is. The 12 other-miner blocks that happen to have a matching nonce byte are the chance hits feature A predicts (about one in five), and the list correctly leaves them out. The block heights are in [`tier-1-certain.md`](tier-1-certain.md).

## How much of the chain this miner produced

| Month | All blocks | Listed blocks | Share |
|---|---|---|---|
| 2009-01 | 2,544 | 2,061 | 81.0% |
| 2009-02 | 3,380 | 2,447 | 72.4% |
| 2009-03 | 3,466 | 2,658 | 76.7% |
| 2009-04 | 3,442 | 2,613 | 75.9% |
| 2009-05 | 3,383 | 2,450 | 72.4% |
| 2009-06 | 2,236 | 1,506 | 67.4% |
| 2009-07 | 1,925 | 1,272 | 66.1% |
| 2009-08 | 1,564 | 893 | 57.1% |
| 2009-09 | 2,159 | 1,442 | 66.8% |
| 2009-10 | 2,126 | 644 | 30.3% |
| 2009-11 | 2,217 | 729 | 32.9% |
| 2009-12 | 4,048 | 866 | 21.4% |
| 2010-01 | 5,004 | 782 | 15.6% |
| 2010-02 | 5,603 | 701 | 12.5% |
| 2010-03 | 5,201 | 730 | 14.0% |
| 2010-04 | 5,578 | 159 | 2.9% |

Last listed block: height 49,973, 2010-04-10 12:47:06 UTC.

## Restarts: when the machine was started again

The counter dropped back 286 times. If every drop were him sitting down and starting the program, the drops would avoid the hours when he was never online. This table tests that.

| Hour (UTC) | Restarts | Bar |
|---|---|---|
| 00:00 | 14 | ############################### |
| 01:00 | 9 | #################### |
| 02:00 | 18 | ######################################## |
| 03:00 | 17 | ###################################### |
| 04:00 | 12 | ########################### |
| 05:00 | 9 | #################### |
| 06:00 | 9 | #################### |
| 07:00 | 11 | ######################## |
| 08:00 | 9 | #################### |
| 09:00 | 8 | ################## |
| 10:00 | 6 | ############# |
| 11:00 | 12 | ########################### |
| 12:00 | 12 | ########################### |
| 13:00 | 14 | ############################### |
| 14:00 | 11 | ######################## |
| 15:00 | 14 | ############################### |
| 16:00 | 12 | ########################### |
| 17:00 | 7 | ################ |
| 18:00 | 14 | ############################### |
| 19:00 | 17 | ###################################### |
| 20:00 | 12 | ########################### |
| 21:00 | 11 | ######################## |
| 22:00 | 14 | ############################### |
| 23:00 | 14 | ############################### |

58 of 286 restarts (20.3%) fall between 07:00 and 13:00 UTC, the window in which he almost never posted or emailed (about 1% of his messages and commits, see [`../02-facts/measured-from-corpus.md`](../02-facts/measured-from-corpus.md)). An even spread would put 25% there.

**Result: the restarts are spread almost evenly over the day, so most of them were not him starting the program by hand.** Crashes, automatic restarts or the counter running over would all look like this. Restart times are therefore not a record of his activity, and should not be used as one.

## Pauses: the longest stretches with no listed block

Unlike restarts, long pauses do line up with his messages. The last two columns show his nearest message on each side (from `data/messages.jsonl`).

| Hours | Miner stops (UTC) | Miner back (UTC) | Blocks by others meanwhile | His last message before | His first message after | His messages during |
|---|---|---|---|---|---|---|
| 240 | 2009-08-14 21:37 | 2009-08-24 21:04 | 158 | #0109, 2009-07-21 03:14 | #0110, 2009-08-24 22:00 | 0 |
| 130 | 2009-07-29 18:30 | 2009-08-04 03:57 | 99 | #0109, 2009-07-21 03:14 | #0110, 2009-08-24 22:00 | 0 |
| 61 | 2010-01-30 22:43 | 2010-02-02 11:58 | 426 | #0214, 2010-01-29 00:42 | #0215, 2010-02-03 20:25 | 0 |
| 57 | 2010-01-18 10:01 | 2010-01-20 19:25 | 307 | #0205, 2010-01-14 20:17 | #0206, 2010-01-20 20:07 | 0 |
| 48 | 2009-10-31 01:54 | 2009-11-02 02:07 | 65 | #0124, 2009-10-30 01:05 | #0126, 2009-11-03 15:53 | 1 |
| 40 | 2010-04-08 03:22 | 2010-04-09 19:49 | 313 | #0301, 2010-03-24 18:02 | #0302, 2010-05-16 19:12 | 0 |
| 40 | 2009-07-25 09:33 | 2009-07-27 01:28 | 24 | #0109, 2009-07-21 03:14 | #0110, 2009-08-24 22:00 | 0 |
| 36 | 2009-12-03 22:30 | 2009-12-05 10:23 | 59 | #0179, 2009-12-02 17:47 | #0181, 2009-12-06 03:21 | 1 |
| 36 | 2009-07-17 16:39 | 2009-07-19 04:06 | 5 | #0105, 2009-06-14 20:30 | #0107, 2009-07-20 15:05 | 1 |
| 35 | 2009-09-22 01:01 | 2009-09-23 12:26 | 23 | #0112, 2009-08-29 17:31 | #0113, 2009-09-30 18:12 | 0 |
| 33 | 2009-10-23 18:46 | 2009-10-25 03:49 | 94 | #0117, 2009-10-21 17:58 | #0120, 2009-10-26 17:50 | 2 |
| 25 | 2009-05-22 13:35 | 2009-05-23 14:43 | 0 | #0100, 2009-05-07 02:35 | #0101, 2009-05-24 20:45 | 0 |
| 25 | 2009-06-05 06:43 | 2009-06-06 07:50 | 0 | #0102, 2009-05-24 22:03 | #0104, 2009-06-11 21:24 | 1 |
| 24 | 2009-01-09 04:33 | 2009-01-10 04:45 | 0 | #0021, 2009-01-08 19:27 | #0024, 2009-01-10 11:17 | 2 |
| 20 | 2009-06-06 23:07 | 2009-06-07 19:37 | 0 | #0103, 2009-06-05 20:40 | #0104, 2009-06-11 21:24 | 0 |

The longest pause ends on 24 August 2009 at 21:04 UTC, and his first message in five weeks is sent less than an hour later. Where "blocks by others" is 0, nobody else was mining: when his machine was off the whole chain stood still.

**The miner stops for good at block 49,973, 2010-04-10 12:47 UTC.** His last message before that is #0301 on 2010-03-24 and his next is #0302 on 2010-05-16. He kept writing for another year, but no block with this fingerprint appears after that date.

## Case: the 50 BTC that moved on 5 December 2026

The reward of block 30,178 (mined 2009-12-18 00:56:39 UTC) was spent for the first time on 5 December 2026. Our check of that block:

| Check | Result |
|---|---|
| On the published list | yes |
| Nonce low byte | 53, inside the 50-value set |
| extraNonce | 123, with the listed blocks before and after at 113 (block 30169) and 137 (block 30218): it sits on the rising line |

So the coin belongs to the same miner as tier 1. Who signed the December 2026 transaction is a separate question that the chain cannot answer.

## Limits

- The pattern identifies one machine setup, not a person. It is tied to Satoshi only through the 5 blocks in tier 1.
- Our ground truth covers January to April 2009. Nothing independent confirms who ran that setup in late 2009 and 2010.
- The list is other people's work. We tested it; we did not rebuild it. A full rebuild from feature B alone is the next step.
- Why the nonce byte is restricted is explained in the literature as a private multi-threaded miner; we did not verify the cause, only the effect.
- Block times come from the miner's own clock and can be off by an hour or more.

