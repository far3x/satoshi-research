# Satoshi research archive

Everything publicly verifiable about Satoshi Nakamoto, collected in one place: every message he wrote, every
identifier he used, every trace he left, and what the people who dealt with him have said. Each fact names its source.

Status: first pass, 5 December 2026. The message archive is complete against the public record as far as we could check.

## Start here

| If you want | Go to |
|---|---|
| Every message he wrote, in order | [`01-messages/index.md`](01-messages/index.md) |
| What he let slip about himself, in his own words | [`02-facts/said-about-himself.md`](02-facts/said-about-himself.md) |
| Hard numbers measured from his messages (hours, clock, spelling, spacing) | [`02-facts/measured-from-corpus.md`](02-facts/measured-from-corpus.md) |
| Coins and addresses proven to be his | [`04-artifacts/onchain-transfers-with-bohm.md`](04-artifacts/onchain-transfers-with-bohm.md) |
| Who dealt with him and what they said | [`03-people/README.md`](03-people/README.md) |
| How to tell which coins are his, and the mining pattern measured | [`07-wallets/README.md`](07-wallets/README.md) |
| Open questions and details worth chasing | [`06-leads/README.md`](06-leads/README.md) |

## Tree

```
satoshi-research/
├── README.md                    this file
├── 00-sources/
│   └── README.md                every source: raw files held, where each message set was first published, studies used
├── 01-messages/                 ALL his messages, #0001 to #0804, generated from raw/
│   ├── README.md                overview, counts per file, how to read an entry, completeness checks
│   ├── index.md                 one row per message in time order, linked to the full text
│   ├── public-lists/            cryptography list (18), bitcoin-list (16), P2P Research list (5)
│   ├── forums/                  P2P Foundation (3) and BitcoinTalk (539, one file per month)
│   ├── private-emails/          Adam Back, Wei Dai, Hal Finney, Dustin Trammell, Nicholas Bohm, Mike Hearn,
│   │                            Martti Malmi, Jon Matonis, Laszlo Hanyecz, Gavin Andresen (with their replies)
│   ├── disputed/                3 unsigned messages from 2014 and 2015, with raw headers
│   └── code-commits.md          his 159 commit messages in the code repository
├── 02-facts/
│   ├── identifiers.md           every name, handle, email address, key, account and domain tied to him
│   ├── known-details.md         documented facts about the person, grouped by topic, each with a source
│   ├── timeline.md              dated events from August 2008 to April 2011, and the disputed ones after
│   ├── said-about-himself.md    64 of his own sentences about his work, tools, situation and time (auto-verified)
│   ├── measured-from-corpus.md  measurements: activity by hour and month, email clock offsets, spelling, spacing
│   ├── references-he-used.md    every service, currency, tool and place he names, and the ones he never names
│   └── urls-he-mentioned.md     every web address he wrote, and which ones were his
├── 03-people/
│   ├── README.md                everyone with documented contact, first and last contact, what is published
│   └── <person>.md              28 files, one per person: who they are and what they said about him, with sources
├── 04-artifacts/
│   ├── README.md                index
│   ├── whitepaper.md            versions of the paper and their PDF metadata
│   ├── genesis-block.md         the first block and its embedded headline
│   ├── bitcoin-v0.1-release.md  the first software release and what the code shows
│   ├── pgp-key.md               his public key and whether it was ever used
│   ├── onchain-transfers-with-bohm.md  coins and addresses proven to be his by his own emails
│   └── network-traces.md        IP addresses, mail headers and how reliable each is
├── 05-candidates/
│   └── README.md                names other people have put forward, the stated basis and the stated objection
├── 06-leads/
│   └── README.md                gaps in the record, details worth a closer look, next steps
├── 07-wallets/
│   ├── README.md                the tiers of evidence and a procedure for checking any address or coin
│   ├── tier-1-certain.md        payments documented in his emails matched to the chain; coins of his that still sit unspent
│   ├── mining-pattern.md        the two-part miner fingerprint measured on 63,562 blocks and tested against known blocks
│   └── claims-and-labels.md     what does not count as evidence, and what would
├── data/
│   ├── messages.jsonl           every message with full text and headers (one JSON object per line)
│   ├── messages.csv             the same list without text, for spreadsheets
│   ├── commits.csv              all commits in the SourceForge repository
│   ├── summary.json             counts used in the READMEs
│   ├── wallet_trace.json        the traced payments (input of 07-wallets)
│   ├── patoshi_pattern.json     every number in the mining pattern file
│   ├── tier1_coins.csv          proven blocks and addresses, his and other people's
│   └── early_blocks.csv         every block to June 2010 with nonce byte, extraNonce and list membership
├── raw/                         untouched source files (never edited by hand)
│   ├── nakamoto-institute/      data files from the Satoshi Nakamoto Institute repository
│   ├── lugaxker-nakamoto-archive/  community archive: original files with hashes, plus transcriptions
│   ├── bitcointalk/             his profile page and the forum's own list of his posts, saved 2026-12-05
│   ├── extra/                   the two 2015 mailing list emails in raw form
│   ├── wayback-sourceforge/     2009 captures of the old project site and wiki
│   ├── registry/                public registry records for his domains and the SourceForge project
│   ├── copa-trial-mirror/       cleaned copy of Nicholas Bohm's court exhibit (64 emails)
│   ├── chain/                   block chain lookups, daily block files for 2009 to mid-2010, the published miner list
│   └── artifacts/               primary files saved for 04-artifacts
└── scripts/
    ├── build_corpus.py          raw/ -> 01-messages/ and data/
    ├── prepare_bohm.py          trial bundle text -> raw/copa-trial-mirror/ (run once, needs the downloaded dataset)
    ├── measure.py               data/ -> 02-facts/measured-from-corpus.md
    ├── build_statements.py      checks every quote and writes 02-facts/said-about-himself.md
    ├── references.py            data/ -> 02-facts/references-he-used.md
    ├── urls.py                  data/ -> 02-facts/urls-he-mentioned.md
    ├── trace_wallets.py         follows the payments his emails document back to the blocks they came from
    ├── patoshi_pattern.py       measures the miner fingerprint on the raw block files
    ├── build_wallets.py         writes 07-wallets/ from the two results above
    └── show_trace.py            prints the traced payments as a tree
```

## The archive in numbers

| | |
|---|---|
| Messages by Satoshi | 804 (801 verified, 3 disputed) |
| Words | about 98,000 |
| First message | 20 August 2008, email to Adam Back |
| Last verified message | 26 April 2011, email to Gavin Andresen |
| Messages with a timestamp to the minute | 801 |
| Messages from other people kept as context | 197 |
| Code commits | 159, from 21 October 2009 to 15 December 2010 |

## Rules of this repo

1. **Public and verifiable only.** A fact goes in with its source. Anything not yet checked is marked as such.
2. **No hacked material.** Nothing from the 2014 break-in to his mailbox or any leaked dump.
3. **No private details of living people.** No home addresses, no family members. One known case: Martti Malmi's
   published emails include his 2010 postal address and some old site passwords (he says they are no longer valid).
   Our generated copies leave the address out; his original file under `raw/` is kept as he published it.
   Nicholas Bohm's court exhibit carries his home address and phone numbers in every signature; the copy under
   `raw/copa-trial-mirror/` has those blocks removed and the full download is not kept here. He also posted with
   that signature on the public bitcoin-list in 2009, so it is present in the two third-party list archives under
   `raw/`, which are kept byte for byte. None of it appears in `01-messages/`, `data/` or any file we wrote.
4. **Record, do not accuse.** `05-candidates/` lists what others have claimed. Any comparison we make ourselves is
   written up as similarity, not identity. A wrong name hurts a real person, as it did in 2014.
5. **Raw stays raw.** Files under `raw/` are never edited. Everything in `01-messages/` and `data/` is generated from
   them and can be rebuilt.

## Rebuild

```
python -I scripts/build_corpus.py     <path to this folder>
python -I scripts/measure.py          <path to this folder>
python -I scripts/build_statements.py <path to this folder>
python -I scripts/references.py       <path to this folder>
python -I scripts/urls.py             <path to this folder>
python -I scripts/trace_wallets.py    <path to this folder>   (uses the network on first run)
python -I scripts/patoshi_pattern.py  <path to this folder>
python -I scripts/build_wallets.py    <path to this folder>
```

Python 3.9 or later, standard library only. `-I` runs Python in isolated mode because the raw files are downloads.

## Credits

The message texts come from the archives kept by the [Satoshi Nakamoto Institute](https://satoshi.nakamotoinstitute.org/)
and [lugaxker/nakamoto-archive](https://github.com/lugaxker/nakamoto-archive), and from the people who published their
correspondence. See [`00-sources/README.md`](00-sources/README.md).
