# Sources

Where everything in this repo comes from. Rule for the whole project: a fact goes in only if a public source backs it,
and the source is named next to it.

[Back to the root](../README.md)

## 1. Raw files held locally (`raw/`)

Nothing under `raw/` is edited. The message files in `01-messages/` are generated from these by `scripts/build_corpus.py`.

| Folder | What it is | Origin | Version |
|---|---|---|---|
| `raw/nakamoto-institute/` | `emails.json`, `forum_posts.json` and thread lists behind "The Complete Satoshi", plus his PGP public key | <https://github.com/NakamotoInstitute/nakamotoinstitute.org> (site: <https://satoshi.nakamotoinstitute.org/>) | commit `602fb8c658171d47f58670f6da1c5816a4efe736`, 2026-12-04 |
| `raw/lugaxker-nakamoto-archive/` | Community archive of his writings and productions: original source files (`src/`) with SHA256 and origin URL for each, and transcriptions (`doc/`) | <https://github.com/lugaxker/nakamoto-archive> | commit `8405b13482ae1a1bc55d6fe5bb3a5f2f46a58ffc`, 2026-09-03 |
| `raw/bitcointalk/` | His BitcoinTalk profile page and the forum's 27 "show posts" pages for user 3, saved 2026-12-05, plus `listed_posts.json` (the 539 post IDs and boards parsed from them) | <https://bitcointalk.org/index.php?action=profile;u=3> | fetched 2026-12-05 |
| `raw/extra/` | The two disputed 2015 emails to the bitcoin-dev list, as raw messages with all headers | <https://mirror.b10c.me/lists/bitcoindev/> (public mirror of the list) | fetched 2026-12-05 |
| `raw/wayback-sourceforge/` | Four 2009 captures of the old project site and wiki, plus the Wayback Machine index listing for `bitcoin.sourceforge.net` | <https://web.archive.org/web/2009*/bitcoin.sourceforge.net*> | fetched 2026-12-05 |
| `raw/registry/` | Public registry records (RDAP) for `bitcoin.org`, `bitcoin.net` and his mail providers' domains, and SourceForge's public record for the `bitcoin` project | <https://rdap.org/domain/bitcoin.org> (same pattern for the others), <https://sourceforge.net/rest/p/bitcoin> | fetched 2026-12-05 |
| `raw/copa-trial-mirror/` | `bohm-exhibit-nb1.json`: the 64 emails in exhibit NB1 to Nicholas Bohm's witness statement (COPA v Wright), cleaned by `scripts/prepare_bohm.py` (duplicates, print footers and his signature block with home address removed) | <https://huggingface.co/datasets/YL95/copa_v_wright_CPT_raw>, a third-party text extraction of the trial bundle | dataset last modified 2024-07-08, fetched 2026-12-05 |
| `raw/chain/` | Blockstream explorer responses for the February 2009 transfers with Bohm, and the published list of blocks attributed to the Satoshi miner | <https://blockstream.info/api/>, <https://github.com/bensig/patoshi-addresses> | fetched 2026-12-05 |
| `raw/chain/blockchair-blocks/` | One file per day, 3 January 2009 to 30 June 2010, with every block's height, time, nonce and reward-transaction data | <https://gz.blockchair.com/bitcoin/blocks/> (Blockchair database dumps) | fetched 2026-12-05 |
| `raw/artifacts/` | Primary files saved while documenting artifacts (see `04-artifacts/`) | listed per file in `04-artifacts/` | fetched 2026-12-05 |

The table of every file in `raw/lugaxker-nakamoto-archive/src/` with its hash and origin is in
[`raw/lugaxker-nakamoto-archive/README.md`](../raw/lugaxker-nakamoto-archive/README.md).

Licences: the Nakamoto Institute repository is AGPL-3.0; the lugaxker archive states no licence. The texts themselves
were written by Satoshi and the people he wrote to. Keep this repo private, or check these terms before publishing it.

## 2. Where each set of messages was first published

| Messages | Published by | Original location |
|---|---|---|
| Cryptography mailing list, Oct 2008 to Jan 2009 | The list's public archive | <https://www.metzdowd.com/pipermail/cryptography/> |
| bitcoin-list, Dec 2008 to Dec 2010 | SourceForge mail archive | <https://sourceforge.net/p/bitcoin/mailman/bitcoin-list/> |
| P2P Research list, Feb 2009 | The list's archive (mirror) | <https://diyhpl.us/~bryan/irc/bitcoin-satoshi/p2presearch-again/p2pfoundation.net/backups/p2p_research-archives/2009-February.txt.gz> |
| P2P Foundation forum, Feb 2009 | The forum | <https://p2pfoundation.ning.com/forum/topics/bitcoin-open-source> |
| BitcoinTalk, Nov 2009 to Dec 2010 | The forum | <https://bitcointalk.org/index.php?action=profile;u=3;sa=showPosts> |
| Emails with Adam Back, Aug 2008 and Jan 2009 | Exhibit AB1 in COPA v Wright (UK High Court, 2024) | <https://s3.documentcloud.org/documents/24439625/adam-back-exhibit-ab1-1.pdf> |
| Emails with Wei Dai, Aug 2008 and Jan 2009 | Wei Dai, hosted by Gwern | <https://gwern.net/doc/bitcoin/2008-nakamoto> |
| Emails with Hal Finney, Nov 2008 to Jan 2009 | Finney's family via the Wall Street Journal (2014) and CoinDesk (2020) | <https://online.wsj.com/public/resources/documents/finneynakamotoemails.pdf>, <https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/> |
| Emails with Dustin Trammell, Jan 2009 | Dustin Trammell (2013), raw `.mbox` files with full headers | <https://www.dustintrammell.com/s/Satoshi_Nakamoto.zip> |
| Emails with Nicholas Bohm, Jan to Jul 2009 | Nicholas Bohm, as exhibit NB1 to his witness statement in COPA v Wright (2024). Not public before the trial | <https://huggingface.co/datasets/YL95/copa_v_wright_CPT_raw> (text mirror); judgment: <https://www.judiciary.uk/wp-content/uploads/2024/05/COPA-v-Wright-Judgment.pdf> |
| Emails with Mike Hearn, Apr 2009 to Apr 2011 | Mike Hearn (2017) | <https://plan99.net/~mike/satoshi-emails/thread1.html> (threads 1 to 5) |
| Emails with Martti Malmi, May 2009 to Feb 2011 | Martti Malmi (February 2024, after testifying in COPA v Wright) | <https://mmalmi.github.io/satoshi/> |
| Email to Jon Matonis, Mar 2010 | Jon Matonis on the Bitcoin Foundation forum (2012) | <https://web.archive.org/web/20140511100607/https://bitcoinfoundation.org/forum/index.php?/topic/54-my-first-message-to-satoshi/#entry514> |
| Email to Laszlo Hanyecz, May 2010 | Nathaniel Popper, with Hanyecz's permission (2015) | <https://www.reddit.com/r/Bitcoin/comments/36vnmr/heres_what_satoshi_wrote_to_the_man_responsible/> |
| Last email to Gavin Andresen, 26 Apr 2011 | Gavin Andresen (2022) | <http://gavinandresen.ninja/eleven-years-ago-today> |
| Code commits, Oct 2009 to Dec 2010 | SourceForge SVN | <https://sourceforge.net/projects/bitcoin/> |

Other compilations of the same material: The Book of Satoshi (Phil Champagne, 2014), "Kicking the Hornet's Nest" (2019),
and Deryk Makgill's Satoshi Archive on bitcoin.com (2021). They are listed in the lugaxker README; we did not use them.

## 3. Reporting and studies used so far

| Topic | Source |
|---|---|
| New York Times investigation naming Adam Back (April 2026), his denial | <https://www.theblock.co/post/396663>, <https://www.tomshardware.com/tech-industry/cryptocurrency/british-cryptographer-adam-back-is-the-secret-creator-of-bitcoin-claims-new-report-back-refutes-investigation-says-parallels-to-satoshi-are-just-a-coincidence> |
| Aston University stylometry study pointing to Nick Szabo (2014) | <https://coindesk.com/linguistic-researchers-name-nick-szabo-author-bitcoin-whitepaper/> |
| Blind stylometric search across 12,979 authors (2026, self-published by a law firm) | <https://www.ulclegal.com/en/satoshi-nakamoto-found-cypherpunk-bitcoin/> |
| Overview of earlier claims (Newsweek 2014, HBO 2024) | <https://theweek.com/personal-finance/satoshi-nakamoto-the-mystery-behind-the-creator-of-bitcoin> |
| FBI "neither confirm nor deny" reply (2024) | <https://cointelegraph.com/news/satoshi-nakamoto-bitcoin-creator-fbi-foia-response> |
| CIA "neither confirm nor deny" reply (2018) | <https://cointelegraph.com/news/report-cia-neither-confirms-nor-denies-knowledge-of-true-identity-of-satoshi-nakamoto> |
| What the Malmi emails show | <https://cointelegraph.com/magazine/satoshi-nakamoto-malmi-email-bitcoin>, <https://fortune.com/crypto/2024/02/26/who-created-bitcoin-new-emails-satoshi-nakamoto/> |
| Laszlo Hanyecz describing Satoshi (2018) | <https://crypto.news/bossy-eccentric-and-kind-of-weird-laszlo-hanyecz-describes-bitcoin-founder-satoshi-nakamoto/> |
| The last emails and the CIA-visit theory | <https://cointelegraph.com/news/satoshi-nakamoto-final-email-revisited-after-13-years>, <https://thenextweb.com/news/satoshi-nakamoto-left-bitcoin-because-of-the-cia-theory-cryptocurrency> |

More sources, one per fact, are inside the files of [`02-facts/`](../02-facts/), [`03-people/`](../03-people/README.md)
and [`04-artifacts/`](../04-artifacts/README.md).

## 4. What we do not use

- Anything from the 2014 break-in to his GMX mailbox, or any other hacked or leaked dump.
- Home addresses, family members or other private details of living people.
- Claims with no source. If something is only remembered and not yet checked, the file says so.
