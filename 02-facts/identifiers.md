# Identifiers used by Satoshi Nakamoto

Compiled 2026-12-05. Every row has a URL that was opened during compilation, or says "measured from" a local primary file under `raw/`. "First seen" and "Last seen" are the earliest and latest dated public traces I could verify, in UTC unless stated. Status values: **confirmed** (used by Satoshi during 2008 to 2011, on solid evidence), **disputed** (attribution or authenticity argued), **compromised** (later controlled or imitated by someone else), **attributed** (assigned by an analysis, not by Satoshi).

Short paths: `lugaxker/` means `raw/lugaxker-nakamoto-archive/src/`; `sni/` means `raw/nakamoto-institute/`.

## Names and how he signed

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| `Satoshi Nakamoto` | Pseudonym, full form | Author line of the paper; From name on emails; copyright lines in code ("Copyright (c) 2008 Satoshi Nakamoto" in the November 2008 source, "Copyright (c) 2009" in v0.1); public name on SourceForge and P2P Foundation | 2008-08-22 (From name on the email to Wei Dai) | 2011-04-26 (From name on the last email to Gavin Andresen) | confirmed (as a pseudonym; no person is verified behind it) | measured from `lugaxker/nakamoto-dai-emails.txt`, `lugaxker/bitcoin-nov08.tgz`, `lugaxker/bitcoin-0.1.0.tgz`; https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today |
| `Satoshi` | Short sign-off | Private emails (Wei Dai, Adam Back from 21 Aug 2008, Dustin Trammell, Hal Finney) | 2008-08-21 | 2009-01 in the published private mail | confirmed | measured from `lugaxker/adam-back-exhibit-ab1.pdf`, `lugaxker/Satoshi_Nakamoto.zip`, `lugaxker/finneynakamotoemails.pdf` |
| `satoshi@anonymousspeech.com` used as the only signature | Sign-off on the very first known email | Email to Adam Back, 20 Aug 2008. The From name on that email was the address itself, not "Satoshi Nakamoto" | 2008-08-20 17:30:39 | same | confirmed | measured from `lugaxker/adam-back-exhibit-ab1.pdf` |

Sign-off habits, measured from `sni/emails.json`, `sni/forum_posts.json` and `lugaxker/mmalmi-satoshi.html`:

- Cryptography list (18 emails): 15 end with the line "Satoshi Nakamoto", 1 with "Satoshi", 1 with "Satoshi Nakamoto" followed by "http://www.bitcoin.org", 1 has no sign-off.
- BitcoinTalk (539 posts): none ends with a name line. He did not sign forum posts.
- Emails to Martti Malmi (144): none ends with a name line.
- Release announcements on the lists end with "Satoshi Nakamoto".
- Nothing was ever signed with his PGP key (see `04-artifacts/pgp-key.md`).

## Email addresses

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| `satoshi@anonymousspeech.com` | Email (paid anonymous mail service) | First contacts with Adam Back and Wei Dai | 2008-08-20 17:30:39 | 2008-08-22 | confirmed | measured from `lugaxker/adam-back-exhibit-ab1.pdf`, `lugaxker/nakamoto-dai-emails.txt`; https://gwern.net/doc/bitcoin/2008-nakamoto |
| `satoshi@vistomail.com` | Email (same service under another domain; mail left through `mail.anonymousspeech.com`) | Printed in the October 2008 paper; all 18 cryptography list posts; bitcoin-list until March 2009; private mail to Finney, Trammell, Back | 2008-10-03 (paper PDF created) and 2008-10-31 18:10:00 (first list post) | 2009-03-04 16:59:12 (last bitcoin-list post from it) | confirmed for 2008 to 2009; **compromised or impersonated** in 2015 (see below) | measured from `lugaxker/bitcoin-20081003.pdf`, `lugaxker/cryptography-mailing-list-*.txt.gz`, `lugaxker/bitcoin-list-archive.txt`, `lugaxker/Satoshi_Nakamoto.zip`; https://www.metzdowd.com/pipermail/cryptography/2008-October/014810.html |
| `satoshin@gmx.com` | Email (free webmail provider) | User ID of the PGP key; printed in the March 2009 paper; P2P research list; bitcoin-list from October 2009; all mail to Malmi, Hearn, Matonis, Andresen | 2008-10-30 18:19:19 (PGP key user ID); 2009-02-11 22:30:54 (first dated email) | 2011-04-26 (last known email) | confirmed for 2008 to 2011; **compromised** on or before 2014-09-08 (see below) | measured from the PGP key file, `lugaxker/p2p-research-mailing-list-2009-February.txt.gz`, `lugaxker/bitcoin.pdf`, `lugaxker/mmalmi-satoshi.html`; https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today |
| an `@anonymousspeech.com` contact address on the bitcoin.org WHOIS record | Registrant email of the proxy service (local part hidden in the capture) | Domain registration | visible in a record dated 2009-07-08 | n/a | confirmed as the proxy's contact, not a personal address | https://web.archive.org/web/20090712063441/http://www.who.is/whois/bitcoin.org |

No other email address is documented. I found no evidence of a SourceForge mail alias being used.

## PGP key

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| Key ID `18C09E865EC948A1` (short `5EC948A1`); fingerprint `DE4E FCA3 E1AB 9E41 CE96 CECB 18C0 9E86 5EC9 48A1`; DSA 1024 primary, ElGamal 2048 subkey `CF1857E6D6AAA69F`; user ID `Satoshi Nakamoto <satoshin@gmx.com>`; exported with "GnuPG v1.4.7 (MingW32)" | OpenPGP public key | Linked from the bitcoin.org front page ("PGP key", `Satoshi_Nakamoto.asc`); pointed to once on the forum | Created 2008-10-30 18:19:19 | Still served at bitcoin.org today; last mentioned by Satoshi 2010-07-25 | confirmed (published by him). Never used to sign anything public | measured from `raw/artifacts/pgp/satoshinakamoto.asc` (downloaded from https://bitcoin.org/satoshinakamoto.asc); https://bitcointalk.org/index.php?topic=458.msg5772 ; full details in `04-artifacts/pgp-key.md` |

## Accounts

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| `satoshi` (user id 3, position "Founder") | BitcoinTalk forum account (originally the bitcoin.org forum) | 575 posts counted by the forum; 539 in the Nakamoto Institute collection | Registered 2009-11-19 19:12:39; first post 2009-11-22 18:04:28 | Last post 2010-12-12 18:22:33; last active 2010-12-13 16:45:41 | confirmed | https://bitcointalk.org/index.php?action=profile;u=3 ; post dates measured from `sni/forum_posts.json` |
| `nakamoto2` (user id 2238460, public name "Satoshi Nakamoto") | SourceForge account | Registered the Bitcoin project on SourceForge; project admin | 2008-11-09 18:58 (project registration by this account) | Listed as admin 2009-01-06 | confirmed | https://web.archive.org/web/20090106201347/https://sourceforge.net/projects/bitcoin/ ; https://web.archive.org/web/20090105145118/http://sourceforge.net/project/memberlist.php?group_id=244765 |
| `s_nakamoto` (user id 2321442, public name "Satoshi Nakamoto") | SourceForge account | Added to the project by `nakamoto2`; added Hal Finney (`hal`) to the project; author of 159 SVN commits | Joined 2008-12-10; first commit r15 2009-10-21 01:08:05 | Last commit r202 2010-12-15 22:43:51 | confirmed; the project page was reported defaced during the 2014 account takeover | https://web.archive.org/web/20111129031713/http://sourceforge.net/users/s_nakamoto ; commits measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz` |
| "the alternate account" | Satoshi's own phrase for a second SourceForge login: "I went in and granted us access using the alternate account." Most likely `nakamoto2` | Email to Martti Malmi | 2009-05-24 | 2009-05-24 | confirmed that a second account existed; the mapping to `nakamoto2` is my inference | https://mmalmi.github.io/satoshi/ (email #15) |
| `satoshi` | User account on the Drupal site at bitcoin.org: "I created a satoshi account and it can't even edit the side bar stuff" | bitcoin.org content system run by Malmi | 2010-07-15 | 2010-07-15 | confirmed (by his own email) | https://mmalmi.github.io/satoshi/ (email #203) |
| SourceForge project `bitcoin` (group id 244765) | Project and file hosting, SVN, mailing list `bitcoin-list` | Releases, source, list | Registered 2008-11-09 18:58; list "Welcome" message 2008-12-10 17:00:23 | Satoshi's last list post 2010-12-13 16:12:09 | confirmed | https://web.archive.org/web/20090106201347/https://sourceforge.net/projects/bitcoin/ ; measured from `lugaxker/bitcoin-list-archive.txt` |
| `SatoshiNakamoto` (profile URL), internal screen name `0ye0gncqg772o` | P2P Foundation (Ning) profile | One discussion started and two replies in February 2009 | 2009-02-11 22:27 | 2009-02-18 20:50 (last 2009 post) | confirmed for 2009; **compromised** in 2014; the March 2014 post is disputed | https://web.archive.org/web/20110317060514/http://p2pfoundation.ning.com/profile/SatoshiNakamoto ; post dates measured from `sni/forum_posts.json` |
| Subscriber identity on three mailing lists: cryptography@metzdowd.com, bitcoin-list@lists.sourceforge.net, p2presearch (P2P Foundation) | Mailing list memberships | 18 + 16 + 5 posts | 2008-10-31 | 2010-12-13 | confirmed | https://satoshi.nakamotoinstitute.org/emails/ |
| Automatic IRC nicknames such as `u4rfwoe8g3w5Tai` | Not a personal handle. The v0.1 client generated the nickname from the node's IP and port and joined `#bitcoin` on freenode | Peer discovery channel; this nickname had operator status on 2009-01-10 | 2009-01-10 | 2009-01-10 | attributed (the operator node is taken to be Satoshi's by several analysts) | measured from `lugaxker/hal-debug.log` and `irc.cpp` in `lugaxker/bitcoin-0.1.0.tgz`; https://blog.lopp.net/hal-finney-was-not-satoshi-nakamoto/ |

What the P2P Foundation profile claims (it is self-declared and unverified):

- Shown as "35, Male" and "Japan" in a capture of 17 March 2011: https://web.archive.org/web/20110317060514/http://p2pfoundation.ning.com/profile/SatoshiNakamoto
- Shown as "37, Male" and "Japan" in a capture of 3 June 2012: https://web.archive.org/web/20120603230815/http://p2pfoundation.ning.com/profile/SatoshiNakamoto
- The age is computed by the site from a birth date. Age 35 on 17 March 2011 and 37 on 3 June 2012 put the entered birthday between 18 March and 3 June 1975 (my arithmetic). Wikipedia gives the date as 5 April 1975, citing a 2016 Guardian column: https://en.wikipedia.org/wiki/Satoshi_Nakamoto
- Website field: `http://www.bitcoin.org`. Same captures.
- Wikipedia notes that some read the date as a reference to the signing of Executive Order 6102, which prohibited the ownership of gold coins in the United States, and 1975 as the year it was repealed. That is interpretation. Same Wikipedia page.

No personal IRC nickname, no Bitcoin Wiki account and no account on any other forum is documented in the sources I opened. Satoshi wrote about IRC only as a bootstrap mechanism (for example 2010-03-16: "We only needed IRC because nobody had a static IP."; measured from `sni/forum_posts.json`, post URL recorded there as https://bitcointalk.org/index.php?topic=84.msg729#msg729).

## Domains and hosting

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| `bitcoin.org` | Domain | Project site, paper, downloads, PGP key, later the forum | Created 2008-08-18 13:19:55 UTC | Still registered (current registry record: registrar NameCheap, expiry 2034-08-18) | confirmed as Satoshi's project domain; control passed to others after he left | https://rdap.publicinterestregistry.org/rdap/domain/bitcoin.org ; https://web.archive.org/web/20090712063441/http://www.who.is/whois/bitcoin.org |

Registration details from the WHOIS record as it stood on 8 July 2009 (captured 12 July 2009): https://web.archive.org/web/20090712063441/http://www.who.is/whois/bitcoin.org

- Registrar: eNom, Inc. Creation date 2008-08-18 13:19:55. Last update 2008-11-07 19:48:25. Expiration 2013-08-18.
- Registrant: "ANONYMOUSSPEECH ANONYMOUSSPEECH", organisation "Anonymousspeech LLC", country JP (a business address in Tokyo), email at anonymousspeech.com.
- Administrative and technical contact: "DigiRock, Inc.", Osaka, JP, with an email at value-domain.com.
- Name servers: dns1 to dns5.name-services.com.
- Web server on that date: IP 82.197.131.24, located by the WHOIS site in Kiel, Germany.

So the **anonymousspeech.com connection** is direct: the same anonymity service that provided Satoshi's first two email addresses stood as the registrant of record for bitcoin.org. The "Japan" in the record is the proxy company's listed address, not information about Satoshi.

Later state of the record: by 13 April 2013 the registrant was a Finnish hosting company, Louhi Net Oy, registrar still eNom, last updated 18 May 2011, name servers dns1 to dns3.louhi.net. Source: https://web.archive.org/web/20130413140921/http://whois.domaintools.com/bitcoin.org . This fits Martti Malmi hosting the site from late 2009 (Satoshi, 2009-12-16: "Major thanks to Martti Malmi (sirius-m) for all his coding work and for hosting the new site and forum"; measured from `sni/forum_posts.json`).

Other domains and hosts:

| Identifier | Type | What is known | Status | Source |
|------------|------|---------------|--------|--------|
| `bitcoin.com` | Domain he wanted but did not get | "I tried to buy bitcoin.com before I started but there was no chance, it's owned by a professional domain speculator." (email to Malmi, August 2009) | confirmed statement; never his | https://mmalmi.github.io/satoshi/ |
| `netcoin.org` | Domain | Reported as registered one day before bitcoin.org through the same registrar by AnonymousSpeech; no content was ever published on it | attributed, not confirmed | claim by Or Weinberger, quoted at https://gwern.net/doc/bitcoin/2008-nakamoto |
| `e-cash.org` | Domain | Reported by an anonymous reader of gwern as registered 2008-07-20 and "likely" Satoshi's | attributed, weak | https://gwern.net/doc/bitcoin/2008-nakamoto |
| `upload.ae` | Third party file host | Hosted the August 2008 draft at `/file/6157/ecash-pdf.html` | confirmed use; not his site | measured from `lugaxker/adam-back-exhibit-ab1.pdf` |
| `mail.anonymousspeech.com`, 124.217.253.42, internal host name `server123` | The mail provider's outgoing server (Malaysian hosting range) | Appears in the headers of every raw vistomail email | confirmed as provider infrastructure, not personal | measured from `lugaxker/Satoshi_Nakamoto.zip`; https://rdap.apnic.net/ip/124.217.253.42 |

## Bitcoin keys and addresses that are certainly his

| Identifier | Type | Where used | First seen | Last seen | Status | Source |
|------------|------|------------|------------|-----------|--------|--------|
| Public key `04678afdb0fe5548271967f1a67130b7105cd6a828e03909a67962e0ea1f61deb649f6bc3f4cef38c4f35504e51ec112de5c384df7ba0b8d578a4c702b6bf11d5f` = address `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa` | Genesis block coinbase output (50 BTC) | Hard coded in the source | Block 0, timestamp 2009-01-03 18:15:05 | Never spent; the original 50 BTC cannot be spent | confirmed as chosen by Satoshi. Whether a private key exists is unknown | https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b ; https://en.bitcoin.it/wiki/Genesis_block ; address derived by me from the key |
| Public key `0411db93e1dcdb8a016b49840f8c53bc1eb68a382e97b1482ecad7b148a6909a5cb2e0eaddfb84ccf9744464f82e160bfa9b8b64f9d4c03f999b8643f656b412a3` = address `12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S` | Block 9 coinbase; sender key of the first person-to-person transaction | Mined 2009-01-09 03:54:39; spent in block 170 on 2009-01-12 03:30:25 (10 BTC to Hal Finney, 40 BTC change to itself, change spent again in block 181) | 2009-01-09 | 2009-01-12 for spends | confirmed (the recipient, Finney, said the sender was Satoshi) | https://blockstream.info/api/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16 ; https://bitcointalk.org/index.php?topic=155054.0 |
| Transaction `f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16` | First transaction between two people | Block 170 | 2009-01-12 03:30:25 | n/a | confirmed | same |
| Alert public key `04fc9702847840aaf195de8442ebecedf5b095cdbb9bc716bda9110971b28a49e0ead8564ff0db22209e0374782c093bb899692d524e9d6a6956e7c5ecbcd68284` | ECDSA key that validated network-wide alert messages (`CAlert::CheckSignature`) | In the client from version 0.3.10 or 0.3.11 (August 2010) | 2010-08 | Handed to Gavin Andresen 2011-04-26; system retired 2016 to 2017; private key disclosed 2018-07-03 | confirmed as created by Satoshi; **compromised by design** (shared, then published) | measured from `main.h` in `lugaxker/bitcoin-code-r202-trunk.zip`; https://en.bitcoin.it/wiki/Alert_system ; https://bitcoin.org/en/alert/2016-11-01-alert-retirement |

Notes:

- The Bitcoin Wiki says the alert system "was hastily implemented by Satoshi Nakamoto after the value overflow incident on August 15, 2010" and that "Satoshi never actually used this system". Known private key holders were "Satoshi Nakamoto, Gavin Andresen and theymos". https://en.bitcoin.it/wiki/Alert_system
- The bitcoin.org retirement notice records: final alert broadcast 19 January 2017; "July 3, 2018: The Alert key and Alert System vulnerabilities have been disclosed." https://bitcoin.org/en/alert/2016-11-01-alert-retirement
- Many other early coinbase keys are assigned to Satoshi by the mining pattern analysis below. Those are attributions. Only the three keys above are tied to him by his own code or by a counterparty's statement.
- Hal Finney's receiving key in block 170 is `04ae1a62fe09...6cd84c` (address form `1Q2TWHE3GMdB6BZKafqwxXtWAWgFt5Jvm3`). It is Finney's, listed here only to avoid confusion.

## Names given by others

| Identifier | Type | Meaning | Status | Source |
|------------|------|---------|--------|--------|
| `Patoshi` | Nickname for a miner, not for a person | Coined by Sergio Demian Lerner for the single dominant early miner visible in the ExtraNonce pattern: "We'll call this miner Patoshi." About 22,000 blocks and roughly 1.1 million BTC are attributed to it. Lerner keeps the name separate from "Satoshi" because the link is probable, not proven | attributed | https://bitslog.com/2019/04/16/the-return-of-the-deniers-and-the-revenge-of-patoshi/ |
| `the Patoshi pattern`, `P set` | Names for the block set | Same analysis | attributed | same |
| `the dominant miner` | Neutral term for the same entity | Used by BitMEX Research (their estimate: about 700,000 BTC, with weaker evidence after August 2009) | attributed | https://web.archive.org/web/20210104183750/https://blog.bitmex.com/satoshis-1-million-bitcoin/ |
| `satoshi` (lower case) | Unit name | The smallest unit of bitcoin, named after him by the community | n/a | https://en.bitcoin.it/wiki/Satoshi_Nakamoto (the page links "satoshi (unit)") |

## Accounts that were later compromised or impersonated

These entries describe events. No stolen material is used, quoted beyond what the affected sites themselves published, or linked.

### 1. P2P Foundation post of 7 March 2014 ("I am not Dorian Nakamoto.")

- What happened: within a day of a magazine article naming another man as the creator of Bitcoin, the dormant P2P Foundation account `SatoshiNakamoto` posted a one-line reply in its 2009 thread: "I am not Dorian Nakamoto." Dated 2014-03-07 01:17 UTC in the Nakamoto Institute data; listed as "replied Mar 7, 2014" on the account's discussion list.
- Status: **disputed**. It was the account's first activity in five years and it was unsigned. Six months later the same account was shown to be under someone else's control (next entry), so the March post cannot be verified either way. The BitcoinTalk administrator raised exactly this doubt on 8 September 2014.
- Sources: https://web.archive.org/web/20171008180743/http://p2pfoundation.ning.com/forum/topic/listForContributor?user=0ye0gncqg772o ; https://en.wikipedia.org/wiki/Satoshi_Nakamoto ; https://bitcointalk.org/index.php?topic=775174.0 ; date measured from `sni/forum_posts.json`

### 2. Takeover of `satoshin@gmx.com`, 8 September 2014

- What happened: on 8 September 2014 (9:06 PM forum time) the BitcoinTalk administrator theymos posted "satoshin@gmx.com is compromised", saying he had received an email from the address that was not spoofed and was "not exactly Satoshi's normal style" (a threat demanding coins). He advised: "Don't trust any email sent from satoshin@gmx.com unless it is signed by Satoshi."
- The same day the P2P Foundation account posted a new message in the 2009 thread, addressed "Dear Satoshi" and claiming his details were for sale. The P2P Foundation's own blog reported on 9 September 2014 that the email account "has been hacked" and that "the hacker has used the account to post a warning to Satoshi in our forum". The reprinted Wired report says the gmx address was also used to take over other accounts, including defacing the old SourceForge project page, and that the attacker asked for 25 bitcoins.
- How it was done is not established. Explanations discussed at the time: the unused mailbox expired and was re-registered, or the account was broken into. The attacker's statements about what he found were never verified.
- Status: `satoshin@gmx.com`, the P2P Foundation account and the SourceForge account must all be treated as **compromised** from 8 September 2014 at the latest. Nothing sent from them after April 2011 is verified.
- Sources: https://bitcointalk.org/index.php?topic=775174.0 ; https://blog.p2pfoundation.net/satoshi-nakamotos-account-hacked/ ; https://web.archive.org/web/20171008180743/http://p2pfoundation.ning.com/forum/topic/listForContributor?user=0ye0gncqg772o

### 3. Email from `satoshi@vistomail.com` to the bitcoin-dev list, 15 August 2015

- What happened: during the block size dispute, a message with the subject "Bitcoin XT Fork", From "Satoshi Nakamoto" at vistomail.com, reached the bitcoin-dev mailing list on 2015-08-15 at 17:43 UTC. It was unsigned.
- Reception: two days later a list member posted "That email was almost certainly not the real Satoshi", with a port scan of the vistomail.com server showing an old MailEnable mail service and other exposed services, and concluded "Most likely someone popped the box and is entertaining themselves." The one reply in that thread asked whether an insecure-looking server really justifies "any particular conclusion" and suggested the open ports could be a honey pot.
- Status: **disputed, generally treated as not authentic**. Either the provider's server or the mailbox was under someone else's control, or the mailbox had been re-registered. The address had not been used publicly since March 2009.
- Sources: thread index showing the message date, https://mirror.b10c.me/lists/bitcoindev/?q=s%3A%22Bitcoin+XT+Fork%22+f%3Avistomail ; analysis thread, https://mirror.b10c.me/lists/bitcoindev/CAL0tybf2q=Mw8tmJFGJ+Y7n2vTi83XrMMOi2K0Bysr2KNaQtLg@mail.gmail.com/t/

### 4. The alert key

- Not a hack. Satoshi gave the private key to Gavin Andresen on 26 April 2011 and suggested passing it to "at least one or two other people". Because holders could never be removed, the developers retired the system and published the key in 2018.
- Sources: https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today ; https://bitcoin.org/en/alert/2016-11-01-alert-retirement

### 5. Claims to be Satoshi

- Several people have claimed the identity. The only one tested in court is the claim of Craig Wright. In COPA v Wright ([2024] EWHC 1198 (Ch), judgment of 20 May 2024) the High Court of England and Wales declared that he is not the author of the white paper, not the person who operated as Satoshi Nakamoto in 2008 to 2011, not the creator of the system and not the author of the first software. Sources: https://www.judiciary.uk/judgments/copa-v-wright/ ; wording of the declarations as quoted at https://en.wikipedia.org/wiki/Satoshi_Nakamoto
- No claimant has produced a signature from the PGP key or from the block 9 key.

## Unverified

- The exact birth date on the P2P Foundation profile (5 April 1975). The archived profile pages I opened show only the age. The date comes from Wikipedia's citation of a newspaper column I could not open.
- A second vistomail message to bitcoin-dev in December 2015 (subject "Not this again.", denying a link to a named claimant). I saw it only in a search result summary and could not open the archive page.
- Reports of activity on the P2P Foundation account in 2018. Not checked.
- Whether `nakamoto2` and `s_nakamoto` were created by the same person. Both carry the public name "Satoshi Nakamoto" and the first added the second to the project, which strongly suggests it, but SourceForge has published nothing more. Why two accounts were needed is unknown.
- The exact client version that first contained the alert key (the Bitcoin Wiki says 0.3.10; I measured the key only in SVN r202 from December 2010).
- The netcoin.org and e-cash.org attributions. Both rest on registration timing seen in paid historical WHOIS data that I did not see.
- Whether the 2009 web server address 82.197.131.24 was hosting bought by Satoshi through AnonymousSpeech or something else. The WHOIS capture gives only the address and a location.
- Whether the bitcoin-list SourceForge message pages still exist at their original URLs (SourceForge refused my requests; I used the local archive copy).
