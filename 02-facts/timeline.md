# Timeline of Satoshi Nakamoto's verified traces

Compiled 2026-12-05. Times are UTC unless a zone is stated. "Measured from" means read in this session from a local primary file (`lugaxker/` = `raw/lugaxker-nakamoto-archive/src/`, `sni/` = `raw/nakamoto-institute/`). A URL means the page was opened in this session. Where a bitcointalk.org post URL follows "post:", the address comes from the Nakamoto Institute data file and the text was read locally.

Caution on email times before March 2009: the vistomail service stamped the Date header when a message was started, minutes to hours before it was sent (see `04-artifacts/network-traces.md`). Those entries are marked "(Date header)".

## Before the first trace (his own later statements)

| Date | Event | Source |
|------|-------|--------|
| 2007, first half | Start of the work, as he described it later: "Since 2007" (said 2010-06-18); "the last year and a half while coding it" (said 2008-11-17); "three years ago" (said 2010-03-04) | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=195.msg1617#msg1617), `sni/emails.json` (http://www.metzdowd.com/pipermail/cryptography/2008-November/014863.html), `lugaxker/email-to-jon-matonis.txt` |
| before July 2008 | Wrote the SHA-256 mining code ("When I wrote it more than 2 years ago", said 2010-07-18) | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=453.msg4068#msg4068) |

## August 2008 to April 2011

| Date | Event | Source |
|------|-------|--------|
| 2008-08-18 13:19:55 | Domain bitcoin.org created. Registrar eNom; registrant of record Anonymousspeech LLC | https://rdap.publicinterestregistry.org/rdap/domain/bitcoin.org ; https://web.archive.org/web/20090712063441/http://www.who.is/whois/bitcoin.org |
| 2008-08-20 17:30:39 | Earliest known message: email from `satoshi@anonymousspeech.com` to Adam Back asking to confirm the Hashcash citation, with a link to a "pre-release draft" titled "Electronic Cash Without a Trusted Third Party". Says a C++ implementation is "nearly finished" | measured from `lugaxker/adam-back-exhibit-ab1.pdf` |
| 2008-08-21 17:59:49 | Reply to Adam Back: "I wasn't aware of the b-money page, but my ideas start from exactly that point." Signed "Satoshi" | same |
| 2008-08-22 (4:38 PM, recipient's clock) | Email to Wei Dai, From name "Satoshi Nakamoto", asking the publication year of b-money. First dated use of the full name | measured from `lugaxker/nakamoto-dai-emails.txt`; https://gwern.net/doc/bitcoin/2008-nakamoto |
| 2008-08-28 01:23:15 | Link timestamp of the custom OpenSSL library (`libeay32.dll`) later shipped with v0.1 | measured from `lugaxker/bitcoin-0.1.0.tgz` |
| 2008-09-10 18:02:08 | Timestamp of the test genesis block in the pre-release source | measured from `lugaxker/bitcoin-nov08.tgz` |
| 2008-10-03 20:49:58 (13:49:58 at UTC minus 7) | October version of the paper exported to PDF. Title now "Bitcoin: A Peer-to-Peer Electronic Cash System"; contact `satoshi@vistomail.com` | measured from `lugaxker/bitcoin-20081003.pdf` |
| 2008-10-30 18:19:19 | PGP key created, user ID `Satoshi Nakamoto <satoshin@gmx.com>` | measured from `raw/artifacts/pgp/satoshinakamoto.asc` (https://bitcoin.org/satoshinakamoto.asc) |
| 2008-10-31 18:10:00 (Date header) | Paper announced on the cryptography mailing list: "I've been working on a new electronic cash system that's fully peer-to-peer, with no trusted third party." | https://www.metzdowd.com/pipermail/cryptography/2008-October/014810.html ; measured from `lugaxker/cryptography-mailing-list-2008-October.txt.gz` |
| 2008-11-01 | Date printed on the first news item of the bitcoin.org front page ("01 Nov 2008") | measured from `lugaxker/bitcoin-org-20090303.tgz` |
| 2008-11-02 to 2008-11-17 | 14 more list emails defending the design against questions from Ray Dillinger, James A. Donald, Hal Finney and others | measured from `lugaxker/cryptography-mailing-list-2008-November.txt.gz` |
| 2008-11-07 19:48:25 | bitcoin.org registration record last updated | https://web.archive.org/web/20090712063441/http://www.who.is/whois/bitcoin.org |
| 2008-11-09 01:58:48 (Date header) | "I had to write all the code before I could convince myself that I could solve every problem, then I wrote the paper." | measured from `sni/emails.json` (http://www.metzdowd.com/pipermail/cryptography/2008-November/014832.html) |
| 2008-11-09 18:58 (as shown by SourceForge) | SourceForge account `nakamoto2` registers the project "Bitcoin" | https://web.archive.org/web/20090106201347/https://sourceforge.net/projects/bitcoin/ |
| 2008-11-14 18:55:35 (Date header) | "I'm better with code than with words though." | measured from `sni/emails.json` (http://www.metzdowd.com/pipermail/cryptography/2008-November/014853.html) |
| 2008-11-17 17:24:43 (Date header) | Last list post of 2008. Says the main source files have been sent privately: "available by request at the moment, full release soon" | measured from `sni/emails.json` (http://www.metzdowd.com/pipermail/cryptography/2008-November/014863.html) |
| 2008-11-19 15:20:46 | Hal Finney replies to Satoshi under the subject "Re: Bitcoin source files attached", copied to two other list members | measured from `lugaxker/QEI3NJOWY5FXJOOR7CEMNT7O3U.txt` |
| 2008-12-10 | SourceForge account `s_nakamoto` created | https://web.archive.org/web/20111129031713/http://sourceforge.net/users/s_nakamoto |
| 2008-12-10 17:00:23 | First message on the new bitcoin-list: "Welcome to the Bitcoin mailing list!" | measured from `lugaxker/bitcoin-list-archive.txt` |
| December 2008 | `s_nakamoto` adds Hal Finney (`hal`) to the SourceForge project ("4 weeks ago" as of 6 January 2009) | https://web.archive.org/web/20090106201347/https://sourceforge.net/projects/bitcoin/ |
| 2009-01-03 18:15:05 | Timestamp of the genesis block, which embeds "The Times 03/Jan/2009 Chancellor on brink of second bailout for banks" | https://blockstream.info/api/block/000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f |
| 2009-01-07 | Date stamped on the v0.1.0 release files. Two release folders were last modified at 15:36 and 15:37 by the packing computer's clock | measured from `lugaxker/bitcoin-0.1.0.rar` |
| 2009-01-08 19:27:40 (Date header) | "Bitcoin v0.1 released" announced on the cryptography list. "Windows only for now." | https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html ; measured from `lugaxker/cryptography-mailing-list-2009-January.txt.gz` |
| 2009-01-09 02:54:25 | Block 1 | https://blockstream.info/api/block/00000000839a8e6886ab5951d76f411475428afc90947ee320161bbf18eb6048 |
| 2009-01-09 03:54:39 | Block 9, the block whose reward Satoshi later spent | https://blockstream.info/api/block/000000008d9dc510f23c2657fc4f67bea30078cc05a90eb89e84cc475c080805 |
| 2009-01-09 05:21:04 (Date header) | Private note to Hal Finney: the release "is up on Sourceforge" | measured from `lugaxker/WQEY5CWEN5ASLKLCSGSL5ZNXLQ.txt`; https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/ |
| 2009-01-10 18:46:45 | Email to Adam Back announcing the release. A similar email goes to Wei Dai the same day | measured from `lugaxker/adam-back-exhibit-ab1.pdf`, `lugaxker/nakamoto-dai-emails.txt` |
| 2009-01-10 19:13:18 | Hal Finney posts "Crash in bitcoin 0.1.0" with his `debug.log`. The log shows his node connecting to the only other node, at 68.164.57.219 | measured from `lugaxker/bitcoin-list-archive.txt`, `lugaxker/hal-debug.log` |
| 2009-01-10, 19:52 to 03:11 next day (shown as 11:52 AM to 7:11 PM Pacific) | Four emails from Satoshi to Finney while debugging the crash; the third attaches `bitcoin-0.1.1.rar` | measured from `lugaxker/finneynakamotoemails.pdf` |
| 2009-01-10 23:16:00 | Link timestamp of the fixed `bitcoin.exe` (the 0.1.1 build that survives under the 0.1.0 name) | measured from `lugaxker/bitcoin-0.1.0.tgz` |
| 2009-01-11 22:32:18 | "Bitcoin v0.1.2 now available" | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2009-01-12 03:30:25 | Block 170 contains the first transaction between two people: 10 BTC from the block 9 key to Hal Finney | https://blockstream.info/api/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16 ; https://bitcointalk.org/index.php?topic=155054.0 |
| 2009-01-12 22:48:23 | "Bitcoin v0.1.3" | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2009-01-12 to 2009-01-25 | Correspondence with Dustin Trammell (10 emails from Satoshi). On 13 January: "If you give me your IP, I'll send you some coins." | measured from `lugaxker/Satoshi_Nakamoto.zip` |
| 2009-01-25 15:47:10 (Date header) | Last post to the cryptography list | measured from `lugaxker/cryptography-mailing-list-2009-January.txt.gz` |
| 2009-02-04 19:46:04 | "Bitcoin v0.1.5 released" | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2009-02-11 22:27 | P2P Foundation forum post "Bitcoin open source implementation of P2P currency" | measured from `sni/forum_posts.json` (http://p2pfoundation.ning.com/forum/topics/bitcoin-open-source) |
| 2009-02-11 22:30:54 | Same text sent to the P2P research mailing list. First dated email from `satoshin@gmx.com` | measured from `lugaxker/p2p-research-mailing-list-2009-February.txt.gz` |
| 2009-02-18 20:50 | Last P2P Foundation post of 2009 | measured from `sni/forum_posts.json` |
| 2009-03-04 16:59:12 | Last public post from the vistomail address (bitcoin-list). Public channels then go quiet for 233 days | measured from `lugaxker/bitcoin-list-archive.txt`, `sni/emails.json` |
| 2009-03-24 17:33:15 (11:33:15 at UTC minus 6) | Current version of the paper exported to PDF; contact now `satoshin@gmx.com` | measured from `lugaxker/bitcoin.pdf` (https://bitcoin.org/bitcoin.pdf) |
| 2009-04-12 (10:44 PM in the recipient's mailbox) | First reply to Mike Hearn | measured from `lugaxker/thread1.html` |
| 2009-05-02 17:06:58 | First email to Martti Malmi | https://mmalmi.github.io/satoshi/ |
| 2009-07-21 03:14:43 | To Malmi: "pretty busy with work, and need a break from it after 18 months development" | https://mmalmi.github.io/satoshi/ |
| 2009-08-24 22:00:35 | To Malmi: "I tried to buy bitcoin.com before I started" | https://mmalmi.github.io/satoshi/ |
| 2009-08-30 03:46:39 | SourceForge SVN repository starts (revision 1 by Malmi, `sirius-m`) | measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz` |
| 2009-10-21 01:08:05 | First SVN commit by `s_nakamoto` (revision 15) | same |
| 2009-10-23 23:57:51 | Returns to the bitcoin-list, now from the gmx address | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2009-10-29 02:05:30 | To Malmi: "I've been working on getting my linux machine set up" | https://mmalmi.github.io/satoshi/ |
| 2009-11-19 19:12:39 (forum time) | Forum account `satoshi` (user 3) registered | https://bitcointalk.org/index.php?action=profile;u=3 |
| 2009-11-22 18:04:28 | First forum post: "Welcome to the new Bitcoin forum!" | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=5.msg28#msg28) |
| 2009-12-16 22:45:36 | Version 0.2 announced (Linux version, Tor proxy support, multi-processor mining) | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=16.msg73#msg73) |
| 2010-03-04 (9:55 PM in the recipient's mailbox) | Email to Jon Matonis | measured from `lugaxker/email-to-jon-matonis.txt` |
| 2010-03-24 to 2010-05-16 | 53 days with no public post. On 16 May he tells Malmi he has "been busy with other things for the last month and a half" | measured from `sni/forum_posts.json`; https://mmalmi.github.io/satoshi/ |
| 2010-06-18 16:17:14 | "Since 2007... Much more of the work was designing than coding." | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=195.msg1617#msg1617) |
| 2010-06-22 and 2010-06-23 | Arranges for an anonymous donor to post cash to Malmi, who becomes "the project's treasurer" | https://mmalmi.github.io/satoshi/ |
| 2010-07-06 21:53:53 | "Bitcoin 0.3 released!" | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2010-07 | Busiest month: 146 posts and list emails | measured from `sni/forum_posts.json`, `sni/emails.json` |
| 2010-07-25 22:06:57 | Posts the link to his PGP key: "It's the same one that's been there since the bitcoin.org site first went up in 2008." | https://bitcointalk.org/index.php?topic=458.msg5772 |
| 2010-08-15 20:38:33 | "ALERT - we are investigating a problem" (the value overflow incident). The alert system and its key follow | measured from `lugaxker/bitcoin-list-archive.txt`; https://en.bitcoin.it/wiki/Alert_system |
| 2010-11-23 19:16:36 | Commits `coding.txt`, his written coding style rules (revision 189) | measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz` |
| 2010-12-05 09:08:08 | "I make this appeal to WikiLeaks not to try to use Bitcoin." | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=1735.msg26999#msg26999) |
| 2010-12-11 23:39:16 | "WikiLeaks has kicked the hornet's nest, and the swarm is headed towards us." | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=2216.msg29280#msg29280) |
| 2010-12-12 18:22:33 | **Last forum post** (version 0.3.19) | measured from `sni/forum_posts.json` (post: https://bitcointalk.org/index.php?topic=2228.msg29479#msg29479) |
| 2010-12-13 16:12:09 | **Last mailing list email**: "Bitcoin 0.3.19 is released" | measured from `lugaxker/bitcoin-list-archive.txt` |
| 2010-12-13 16:45:41 (forum time) | Last time the forum account was active | https://bitcointalk.org/index.php?action=profile;u=3 |
| 2010-12-15 22:43:51 | **Last code commit** (revision 202, "get external ip from irc") | measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz` |
| 2010-12-29, 2011-01-10, 2011-03-09 (dates in the recipient's mailbox) | Private technical emails to Mike Hearn continue after the public silence | measured from `lugaxker/thread3.html`, `lugaxker/thread4.html` |
| 2011-02-22 19:49:19 | Last email in Martti Malmi's published archive | https://mmalmi.github.io/satoshi/ |
| 2011-04-20 (11:39 AM in the recipient's mailbox) | Explains to Mike Hearn how to build a time-locked deposit contract | https://plan99.net/~mike/satoshi-emails/thread5.html |
| 2011-04-23 (3:40 PM in the recipient's mailbox) | To Mike Hearn: "I've moved on to other things. It's in good hands with Gavin and everyone." | https://plan99.net/~mike/satoshi-emails/thread5.html |
| 2011-04-26 (shown as 10:29, and as 4:29 AM in the recipient's reply) | **Last verified message.** To Gavin Andresen, subject "alert key": "I wish you wouldn't keep talking about me as a mysterious shadowy figure... I've moved on to other things and will probably be unavailable." Hands over the alert key | https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today |

## After April 2011 (unverified or disputed)

Nothing in this list is confirmed to come from Satoshi. None of it is signed with his PGP key or with the block 9 key.

| Date | Event | Status | Source |
|------|-------|--------|--------|
| 2011-04-26 | Gavin Andresen replies the same day, mentioning an invitation to speak to US intelligence agencies about Bitcoin. No answer from Satoshi is recorded | Not a Satoshi message; marks the end of contact | https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today |
| 2014-03-07 01:17 | P2P Foundation account posts "I am not Dorian Nakamoto." within a day of a magazine article naming another man as Bitcoin's creator. Its first message in five years | Disputed. Unsigned; the account was shown to be under someone else's control six months later | https://web.archive.org/web/20171008180743/http://p2pfoundation.ning.com/forum/topic/listForContributor?user=0ye0gncqg772o ; https://en.wikipedia.org/wiki/Satoshi_Nakamoto ; date measured from `sni/forum_posts.json` |
| 2014-09-08 | `satoshin@gmx.com` is taken over. The forum administrator warns that the address "is compromised". The P2P Foundation account posts a message addressed to Satoshi, and the SourceForge page is reported defaced | Compromise confirmed by the site operators; the attacker's claims are unverified | https://bitcointalk.org/index.php?topic=775174.0 ; https://blog.p2pfoundation.net/satoshi-nakamotos-account-hacked/ |
| 2015-08-15 17:43 | An email From "Satoshi Nakamoto" at vistomail.com, subject "Bitcoin XT Fork", reaches the bitcoin-dev list | Disputed, generally treated as not authentic. Unsigned; the provider's server was shown to be poorly secured | https://mirror.b10c.me/lists/bitcoindev/?q=s%3A%22Bitcoin+XT+Fork%22+f%3Avistomail ; https://mirror.b10c.me/lists/bitcoindev/CAL0tybf2q=Mw8tmJFGJ+Y7n2vTi83XrMMOi2K0Bysr2KNaQtLg@mail.gmail.com/t/ |
| 2015-12 to 2016-05 | A named individual is put forward, and then puts himself forward, as Satoshi | Rejected by a court in 2024 (below) | https://en.wikipedia.org/wiki/Satoshi_Nakamoto |
| 2017-01-19 | Final network alert broadcast by the developers; the alert system Satoshi created is retired | Not a Satoshi action | https://bitcoin.org/en/alert/2016-11-01-alert-retirement |
| 2018-07-03 | The alert private key is disclosed publicly | Not a Satoshi action | https://bitcoin.org/en/alert/2016-11-01-alert-retirement |
| 2024 (exhibit PDF dated February) | Martti Malmi publishes his emails with Satoshi, saying he did so for a UK trial in 2024 where he was a witness; Adam Back's three emails are entered as an exhibit | Authentic correspondence from 2008 to 2011, published late | https://mmalmi.github.io/satoshi/ ; measured from `lugaxker/adam-back-exhibit-ab1.pdf` (PDF created 2024-02-21) |
| 2024-05-20 | COPA v Wright, [2024] EWHC 1198 (Ch): the High Court of England and Wales declares that Craig Wright is not the author of the paper, not the person behind the pseudonym in 2008 to 2011, and not the author of the software | Court finding about a claimant; says nothing about who Satoshi is | https://www.judiciary.uk/judgments/copa-v-wright/ ; https://en.wikipedia.org/wiki/Satoshi_Nakamoto |
| 2026-12-05 | State today: the genesis output and the block 1 reward are unspent; the genesis address has received 57.74 BTC from the public and spent nothing | Measured | https://blockstream.info/api/address/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa ; https://blockstream.info/api/tx/0e3e2357e806b6cdb1f70b54c3a3a17b6714ee1f0e68bebb44a74b1efd512098/outspends |

## Unverified

- 2008-07-20 and 2008-08-17: registration of `e-cash.org` and `netcoin.org`, which some attribute to Satoshi. Reported at https://gwern.net/doc/bitcoin/2008-nakamoto from sources I could not check. Not placed in the main table for that reason.
- 2010-05-17: date given by the lugaxker archive for the email to Laszlo Hanyecz about GPU mining. The text itself is undated.
- 2015-12: a second vistomail message to bitcoin-dev (subject "Not this again."). Seen only in a search result summary.
- 2018 and later: reported activity on the P2P Foundation account. Not checked.
- Reports that some 2009 coinbase rewards outside the Patoshi pattern were moved in later years. Not checked in this session.
- Exact UTC times for the Hearn, Matonis, Wei Dai and Andresen emails. The published copies show the recipient's local display time without a zone, so only the date is safe.
- The zone of the SourceForge "Registered : 2008-11-09 18:58" stamp and of BitcoinTalk's profile times. I have written them as shown.
- Whether the genesis block was really created on 3 January 2009 (see `04-artifacts/genesis-block.md`).
