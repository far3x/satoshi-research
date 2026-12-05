# Messages

Every message by Satoshi Nakamoto that is public and can be traced to a source: **780 messages, about 96,070 words**, from 2008-08-20 17:30 UTC to 2011-04-26 08:29 UTC. 777 of them are verified; 3 came years later from an old account and are disputed. 157 messages written to him by other people are kept next to his replies as context.

- **[index.md](index.md)**: all 780 messages in order, one row each, with a link to the full text.
- **[code-commits.md](code-commits.md)**: his 159 commit messages in the SourceForge code repository.
- Machine-readable copies: [`../data/messages.jsonl`](../data/messages.jsonl) (full text and headers), [`../data/messages.csv`](../data/messages.csv) (one row per message, no text), [`../data/commits.csv`](../data/commits.csv).

## Files

| File | By Satoshi | Context | Numbers |
|---|---|---|---|
| [Cryptography mailing list (metzdowd.com)](public-lists/cryptography-list.md) | 18 |  | #0004 to #0055 |
| [bitcoin-list (SourceForge)](public-lists/bitcoin-list.md) | 16 |  | #0020 to #0764 |
| [P2P Research mailing list](public-lists/p2p-research-list.md) | 5 |  | #0060 to #0064 |
| [P2P Foundation forum](forums/p2pfoundation.md) | 3 |  | #0059 to #0066 |
| [BitcoinTalk posts, November 2009](forums/bitcointalk/2009-11.md) | 10 |  | #0140 to #0153 |
| [BitcoinTalk posts, December 2009](forums/bitcointalk/2009-12.md) | 13 |  | #0159 to #0176 |
| [BitcoinTalk posts, January 2010](forums/bitcointalk/2010-01.md) | 11 |  | #0180 to #0190 |
| [BitcoinTalk posts, February 2010](forums/bitcointalk/2010-02.md) | 48 |  | #0192 to #0256 |
| [BitcoinTalk posts, March 2010](forums/bitcointalk/2010-03.md) | 11 |  | #0259 to #0277 |
| [BitcoinTalk posts, May 2010](forums/bitcointalk/2010-05.md) | 16 |  | #0279 to #0295 |
| [BitcoinTalk posts, June 2010](forums/bitcointalk/2010-06.md) | 47 |  | #0296 to #0344 |
| [BitcoinTalk posts, July 2010](forums/bitcointalk/2010-07.md) | 144 |  | #0345 to #0506 |
| [BitcoinTalk posts, August 2010](forums/bitcointalk/2010-08.md) | 128 |  | #0507 to #0642 |
| [BitcoinTalk posts, September 2010](forums/bitcointalk/2010-09.md) | 38 |  | #0643 to #0680 |
| [BitcoinTalk posts, October 2010](forums/bitcointalk/2010-10.md) | 29 |  | #0681 to #0711 |
| [BitcoinTalk posts, November 2010](forums/bitcointalk/2010-11.md) | 22 |  | #0712 to #0733 |
| [BitcoinTalk posts, December 2010](forums/bitcointalk/2010-12.md) | 22 |  | #0735 to #0762 |
| [Private emails with Adam Back](private-emails/adam-back.md) | 3 | 2 | #0001 to #0025 |
| [Private emails with Wei Dai](private-emails/wei-dai.md) | 2 | 1 | #0003 to #0024 |
| [Private emails with Hal Finney](private-emails/hal-finney.md) | 18 | 9 | #0019 to #0054 |
| [Private emails with Dustin Trammell](private-emails/dustin-trammell.md) | 10 | 11 | #0036 to #0056 |
| [Private emails with Mike Hearn](private-emails/mike-hearn.md) | 16 | 17 | #0069 to #0776 |
| [Private emails with Martti Malmi (sirius), 2009](private-emails/martti-malmi-2009.md) | 78 | 60 | #0077 to #0179 |
| [Private emails with Martti Malmi (sirius), 2010](private-emails/martti-malmi-2010.md) | 63 | 52 | #0191 to #0765 |
| [Private emails with Martti Malmi (sirius), 2011](private-emails/martti-malmi-2011.md) | 3 | 4 | #0767 to #0772 |
| [Private email to Jon Matonis](private-emails/jon-matonis.md) | 1 |  | #0264 to #0264 |
| [Private email to Laszlo Hanyecz](private-emails/laszlo-hanyecz.md) | 1 |  | #0285 to #0285 |
| [Private email to Gavin Andresen (the last one)](private-emails/gavin-andresen.md) | 1 | 1 | #0777 to #0777 |
| [Messages after April 2011 (disputed, never signed)](disputed/after-april-2011.md) | 3 |  | #0778 to #0780 |

## How to read the entries

- **Numbering.** `#0001` is the earliest message by Satoshi. Numbers follow time, across all channels. If a new message is found and added, later numbers shift, so quote the date and source along with the number.
- **Dates.** UTC when the source gives a full timestamp (761 of 780). `~` marks a time converted from the recipient's clock (Hal Finney's emails, US Pacific). `local*` marks a time shown on the recipient's clock with no known timezone (Mike Hearn, Wei Dai, Jon Matonis).
- **Date as recorded** is the raw string from the source. For emails written in his own mail program it includes the clock offset of his computer. See [`../02-facts/measured-from-corpus.md`](../02-facts/measured-from-corpus.md).
- **Text** is not edited. Emails are shown in a fixed-width block exactly as archived. Forum posts are converted from the forum HTML: quotes of other users become `>` blocks and are not his words.
- **Local source** points to the untouched file under `raw/` that the entry was parsed from.

## Completeness checks

- **BitcoinTalk:** the forum's own "show posts" pages for user 3 list 539 posts. All 539 IDs are in this archive and there is no extra one (checked 2026-12-05, pages saved in `raw/bitcointalk/`). His profile page shows a post count of 575, so 36 posts are counted by the forum but not publicly listed (deleted, or in boards that are not public).
- **Cryptography list:** 18 emails, the same count as the Nakamoto Institute archive.
- **bitcoin-list:** 16 emails found in the full list archive. The community archive we started from had 15; the extra one is the reply of 22 February 2009.
- **Private emails** exist only where the recipient or a court published them. Known gaps are listed in [`../06-leads/README.md`](../06-leads/README.md).

Rebuild everything in this folder with `python -I scripts/build_corpus.py <repo root>`.
