# Artifact: network traces and email header evidence

Compiled 2026-12-05. "Measured" means read in this session from the named local file. This file documents technical traces of a pseudonym. It does not link any trace to a named person, and none of the published analyses cited here does so reliably.

## Reliability at a glance

| Trace | What it is | Reliability as a fact | Reliability as evidence about Satoshi |
|-------|------------|-----------------------|---------------------------------------|
| `+0800` Date headers on all vistomail emails | Clock of the mail provider's server | High (measured: 18 list messages, 10 raw Trammell files, 2 Finney emails) | None for location. It is the server's zone (Malaysia), not the sender's |
| Mail server IP `124.217.253.42` | AnonymousSpeech outgoing mail host | High (measured in raw headers) | None. Shared provider infrastructure |
| `X-Mailer: Chilkat Software Inc`, `CHILKAT-MID-...@server123` | The provider's webmail software | High (measured) | Low. Shows he used the provider's web interface, not a mail program |
| `+0000` / `+0100` Date headers on gmx emails, switching on UK and EU clock-change dates | Zone setting of the sending computer or mail account | High (measured, 144 + 5 messages) | Medium. A deliberate setting is possible, but it is consistent over 21 months |
| Message-IDs `<8 hex digits.7 digits@gmx.com>` whose hex part equals the send time | Format produced by the sending mail program | High (measured) | Low to medium. Suggests a desktop mail client rather than webmail |
| PDF creation dates with `-07'00'` and `-06'00'` | Zone setting of the computer that exported the paper | High (measured) | Low to medium. Conflicts with the email and build evidence |
| RAR directory times versus executable link time, January 2009 | Zone setting of the build computer | Medium (measured inputs, my comparison, unreviewed) | Medium. Agrees with the gmx headers |
| IP `68.164.57.219` in Hal Finney's debug log, 10 January 2009 | Address of the only other reachable node, which was also IRC channel operator | High that the log says this | Medium that the node was Satoshi's. Low for anything beyond "a DSL line in the Los Angeles area on that day" |
| Tor-routed IRC user `x93428606` in the same log | A third channel member connected through Tor | High that the log says this | Low. Attribution to Satoshi is a guess |
| Hour-of-day activity pattern | When messages and commits were made | High (measured) | Medium for sleep hours; weak for location (fits UK night owl, US East, US West) |

## 1. Email, vistomail / anonymousspeech period (August 2008 to March 2009)

### Public mailing list archives

Measured from the three monthly archives of the cryptography list (`raw/lugaxker-nakamoto-archive/src/cryptography-mailing-list-2008-October.txt.gz`, `-2008-November.txt.gz`, `-2009-January.txt.gz`; I also downloaded the same three files today from https://www.metzdowd.com/pipermail/cryptography/ and the SHA-256 values are identical):

- 18 messages from `satoshi at vistomail.com (Satoshi Nakamoto)`: 1 in October 2008, 14 in November 2008, 3 in January 2009.
- All 18 have a `Date:` header ending in `+0800`.
- All 18 have a `Message-ID` of the form `<CHILKAT-MID-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx@server123>`.
- The public archive keeps only From, Date, Subject, In-Reply-To, References and Message-ID. No Received lines, no X-headers.
- First: `Date: Sat, 01 Nov 2008 02:10:00 +0800` (2008-10-31 18:10:00 UTC), "Bitcoin P2P e-cash paper". Last: `Date: Sun, 25 Jan 2009 23:47:10 +0800`.

### Raw emails with full headers (Dustin Trammell)

Dustin Trammell published his January 2009 correspondence as raw mbox files. Measured from `raw/lugaxker-nakamoto-archive/src/Satoshi_Nakamoto.zip` (10 files from Satoshi, 12 to 25 January 2009):

```
Received: from anonymousspeech.com (HELO mail.anonymousspeech.com)
 (124.217.253.42) by [recipient's mail host] with SMTP; 12 Jan 2009 18:52:45 -0000
Received: from server123 ([124.217.253.42]) by anonymousspeech.com with
 MailEnable ESMTP; Tue, 13 Jan 2009 02:42:42 +0800
MIME-Version: 1.0
Date: Tue, 13 Jan 2009 02:33:28 +0800
X-Mailer: Chilkat Software Inc (http://www.chilkatsoft.com)
X-Priority: 3 (Normal)
Content-Type: text/plain
From: "Satoshi Nakamoto" <satoshi@vistomail.com>
Reply-To: satoshi@vistomail.com
Message-ID: <CHILKAT-MID-8f43d6cf-f570-d943-f12d-ae24bbcf04c3@server123>
```

- Every one of the 10 has the same structure: handed from a host calling itself `server123` to `anonymousspeech.com` running MailEnable, then out from `mail.anonymousspeech.com` at `124.217.253.42`.
- There is **no header carrying the sender's own IP address** (no X-Originating-IP, no earlier Received line). The trail starts at the provider's server.
- `X-Mailer: Chilkat Software Inc` and the `CHILKAT-MID` Message-ID come from a mail component library used by the provider's web application. The sender did not choose them.
- The vistomail.com address was sent through anonymousspeech.com servers, which shows the two names were the same service.

The two emails to Hal Finney published as images by CoinDesk in 2020 show the same headers (same IP, MailEnable, Chilkat, `+0800`). Measured from the transcriptions `WQEY5CWEN5ASLKLCSGSL5ZNXLQ.txt` and `66FEUFUEIVC3LOIOA6ESVKGGKM.txt` in the same folder; these are OCR text of images and contain small OCR errors. Article: https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/

### Where the `+0800` comes from

- `124.217.253.42` sits in the range 124.217.224.0 to 124.217.255.255, network name `SHINJIRU-MY`, country `MY`, registered to Shinjiru Technology Sdn Bhd, a Malaysian hosting company (range registered 2008-09-04). Source: https://rdap.apnic.net/ip/124.217.253.42 (queried today; this is the current registry record).
- Malaysia is on UTC plus 8. The `+0800` in every vistomail Date header is therefore the clock zone of the provider's server. It says nothing about where the sender was.
- CoinDesk noted that in these emails "Satoshi's time zone appears to be eight hours ahead of Greenwich Mean Time" and treated it as a puzzle. The server location answers it. [the registry lookup and the conclusion are mine]

### Date header versus actual sending time

In the vistomail emails the `Date:` header is earlier than the time the provider's own server accepted the message. Measured from the Trammell and Finney headers:

| Email (Date header, +0800) | MailEnable Received (+0800) | Gap |
|----------------------------|-----------------------------|-----|
| Fri 09 Jan 2009 13:21:04 (to Finney) | 13:32:28 | 11 min 24 s |
| Sat 10 Jan 2009 00:43:01 (to Finney) | 00:46:09 | 3 min 08 s |
| Tue 13 Jan 2009 02:33:28 | 02:42:42 | 9 min 14 s |
| Tue 13 Jan 2009 15:39:31 | 15:55:13 | 15 min 42 s |
| Fri 16 Jan 2009 03:10:44 | 03:15:14 | 4 min 30 s |
| Fri 16 Jan 2009 03:42:00 | 03:46:30 | 4 min 30 s |
| Sat 17 Jan 2009 00:03:14 | 02:35:17 | 2 h 32 min 03 s |
| Sat 17 Jan 2009 02:41:48 | 02:42:14 | 26 s |
| Mon 19 Jan 2009 00:54:32 | 01:00:59 | 6 min 27 s |
| Tue 20 Jan 2009 00:44:05 | 01:02:22 | 18 min 17 s |
| Sun 25 Jan 2009 23:47:10 | Mon 26 Jan 00:03:11 | 16 min 01 s |

- The pattern fits a web form that stamps the date when the compose page is opened and sends when the user presses send. That reading is mine; the gaps are measured.
- Consequence: the public list archive times for the 18 vistomail messages are compose-start times. The message of 16 January 2009 shows 16:03:14 UTC in the archive but left the provider at 18:35:17 UTC. Timestamp studies that use the list archive are off by minutes to hours for this period.

### The "received before it was sent" puzzle

CoinDesk reported that "Finney's email server had received both emails before Satoshi's email server". Measured from the same transcriptions: Finney's server stamped the first email at 20:54:53 -0800 (04:54:53 UTC) while the provider stamped it at 13:32:28 +0800 (05:32:28 UTC); for the second, 16:08:35 UTC versus 16:46:09 UTC. The difference is 37 min 35 s and 37 min 34 s. A constant difference means one of the two server clocks was wrong by about 37.5 minutes. Against Trammell's mail host a few days later the provider's clock agrees to within 4 to 15 seconds in 8 of 9 emails (the ninth, on 12 January, arrived 10 minutes later), so the slow clock was most likely the one on Finney's server. [analysis, mine]

### Earliest emails (August 2008)

- To Adam Back, from `satoshi@anonymousspeech.com`: Wed 20 Aug 2008 6:30:39 PM (UTC+01:00) and Thu 21 Aug 2008 6:59:49 PM (UTC+01:00), that is 17:30:39 and 17:59:49 UTC. The `(UTC+01:00)` label is how the court exhibit renders the recipient's mailbox; it is not Satoshi's zone. Third email, from `satoshi@vistomail.com`: Sat 10 Jan 2009 6:46:45 PM (UTC). Source: measured from `raw/lugaxker-nakamoto-archive/src/adam-back-exhibit-ab1.pdf`.
- To Wei Dai, from `"Satoshi Nakamoto" <satoshi@anonymousspeech.com>`: "Friday, August 22, 2008 4:38 PM" and "Saturday, January 10, 2009 11:17 AM", shown in the recipient's mail program with no zone. Source: `nakamoto-dai-emails.txt`; https://gwern.net/doc/bitcoin/2008-nakamoto
- No raw headers have been published for these.

## 2. Email, gmx.com period (February 2009 to April 2011)

### P2P research list, February 2009

Measured from `raw/lugaxker-nakamoto-archive/src/p2p-research-mailing-list-2009-February.txt.gz` (5 messages from `satoshin at gmx.com`):

- `Date: Wed, 11 Feb 2009 22:30:54 +0000`, `Message-ID: <4993519E.8080300@gmx.com>`
- `Date: Thu, 12 Feb 2009 19:01:24 +0000`, `Message-ID: <49947204.1090202@gmx.com>`
- `Date: Fri, 13 Feb 2009 18:45:41 +0000`, `Message-ID: <4995BFD5.5080007@gmx.com>`
- The first 8 hex digits of each Message-ID are the Unix time of the Date header: 0x4993519E = 1234391454 = 2009-02-11 22:30:54 UTC, and likewise for the other two (measured). The mail program therefore built the Message-ID from its own clock at send time. This is a different system from the vistomail webmail.

### Emails to Martti Malmi, May 2009 to February 2011

Martti Malmi published his correspondence in 2024, saying he did so for a UK trial where he was a witness (my parser found 260 emails on the page). Source: https://mmalmi.github.io/satoshi/ ; local copy `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html`. The published page shows only Date, From, Subject and To.

Measured from that file: 144 emails from `Satoshi Nakamoto <satoshin@gmx.com>`, first `Sat, 02 May 2009 18:06:58 +0100`, last `Tue, 22 Feb 2011 19:49:19 +0000`.

| Period (first and last email in the run) | Offset in Date header | Emails |
|------------------------------------------|-----------------------|--------|
| 2009-05-02 to 2009-10-24 00:55 | `+0100` | 18 |
| 2009-10-26 17:50 to 2010-03-06 | `+0000` | 87 |
| 2010-05-16 to 2010-10-04 | `+0100` | 28 |
| 2010-12-01 to 2011-02-22 | `+0000` | 11 |

- The switch from `+0100` to `+0000` falls between 24 October 2009 00:55 and 26 October 2009 17:50. Clocks in the UK and the EU went back on Sunday 25 October 2009; in the United States they went back a week later, on 1 November 2009. The headers follow the European date. [dates of the clock changes are general knowledge, not from a source opened today]
- So for 21 months the sending computer (or the account's zone setting) behaved like one set to UK time: UTC plus 0 in winter, plus 1 in summer. Ireland and Portugal use the same rule.
- This can be set by hand. It is still the most consistent zone signal in the record, and it agrees with the January 2009 build-machine comparison in `bitcoin-v0.1-release.md`.
- Hours (UTC) of these 144 emails: none between 08:00 and 13:59, one between 07:00 and 07:59, then activity from 14:00 through to 06:59. The busiest hours are 17:00 (15 emails), 05:00 (14) and 20:00 (14). Measured.

### Other gmx-period emails

- Mike Hearn's threads are Gmail printouts showing times in the recipient's zone (for example "Sat, Apr 23, 2011 at 3:40 PM"), with no headers. Source: https://plan99.net/~mike/satoshi-emails/thread5.html
- Gavin Andresen's copy of the last email shows "26 Apr 2011, 10:29" and, in his quoted reply, "On Tue, Apr 26, 2011 at 4:29 AM". Source: https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today
- The SourceForge bitcoin-list archive shows only sender and a UTC time per message. Measured from `bitcoin-list-archive.txt`.
- No raw gmx-period email with Received lines has been published, so no sending IP from this period is public.

## 3. The January 2009 debug log from Hal Finney's node

Source file: `raw/lugaxker-nakamoto-archive/src/hal-debug.log` (27,660 bytes, 527 lines, SHA-256 `ab02bbfe5bffdd0eab9c58fd21af246d56dee5e511ca876790c3132f9c19bb3a`). Finney attached it to his public bug report "Crash in bitcoin 0.1.0" on the bitcoin-list on 2009-01-10 at 19:13:18 UTC (measured from `bitcoin-list-archive.txt`). It is his own program's log, posted by him.

What the log contains (measured):

- Three program start-ups (`Bitcoin CMyApp::OnInit()` at lines 23, 320, 435). Data directory `C:\Documents and Settings\hal\Application Data\Bitcoin`. Local address 192.168.1.137; external address found as 207.71.226.132 (Finney's own, reverse name `226-132.adsl2.netlojix.net`).
- The client joins `#bitcoin` on freenode (server `lem.freenode.net`) and lists three members:
  - `uCeSAaG6R9Qidrs`: Finney's own node.
  - `x93428606`: host shown as `gateway/tor/x-bacc5813d7825a9a`, that is, connected to IRC through Tor.
  - `@u4rfwoe8g3w5Tai`: host `h-68-164-57-219.lsanca54.dynamic.covad.net`. The `@` marks the channel operator. The client decodes the nickname to `CAddress(68.164.57.219:8333)`.
- The operator then drops off IRC (`QUIT :Read error: 131 (Connection reset by peer)`), but Finney's node connects to `68.164.57.219:8333` directly and downloads the block chain from it. It is the only peer address in the log (9 mentions), and it is the peer on all three start-ups.
- The peer's version message carries the time bytes `80 f0 68 49` = 1231614080 = 2009-01-10 19:01:20 UTC; Finney's node logs the peer's clock as 4 seconds behind its own.
- The peer reports seeing Finney's connection as coming from `192.168.0.1:1531` (`version addrMe = 192.168.0.1:1531`). In the v0.1 code this field is the remote address as the sender sees it (`net.h` line 493). A private address there suggests the peer sat behind a router with the LAN address 192.168.0.1 that rewrote the source of forwarded connections. [reading mine]

How the nicknames work (measured from `irc.cpp` in the v0.1 source): a node with a routable address uses "u" plus the Base58Check encoding of its IP and port; a node without a routable address uses "x" plus a random number. So `u4rfwoe8g3w5Tai` is simply the encoded form of 68.164.57.219:8333, and `x93428606` is a node that did not know a public address for itself.

Published analyses:

- "Satoshi in California" (blog "Who is Satoshi Nakamoto?", 20 February 2016) first drew attention to the log. It notes the reverse name under `lsanca54.dynamic.covad.net`, gives a geolocation of Van Nuys, California for the Covad range, states "This is not a TOR exit node", and concludes Satoshi used this address on 2009-01-10. The same post also assigns the Tor user to Satoshi. Source: https://whoissatoshi.wordpress.com/2016/02/20/satoshi-in-california/ [analysis]
- Jameson Lopp (21 October 2023) repeats the reading: the operator "is the only other node", the address "doesn't appear to be a tor exit node", and "Satoshi's IP belonged to a different ISP than Hal's, though also in California". He uses it to argue that Finney and Satoshi were different people. Source: https://blog.lopp.net/hal-finney-was-not-satoshi-nakamoto/ [analysis]
- An interview write-up of Alex Waltz's line-by-line study describes "three nodes" at the time Finney joined: Finney's, a Tor-prefixed one and the operator's clearnet node, "almost certainly Satoshi running two setups". Source: https://www.tftc.io/first-bitcoin-miner-debug-log-hal-finney-alex-waltz [analysis]

How reliable is the attribution:

- Strong: on 10 January 2009, two days after release, the node at 68.164.57.219 held the whole chain, was reachable on port 8333, and held operator status in the bootstrap channel (on IRC the first user to join an empty channel becomes operator). The person most likely to fit all three is the author. Satoshi's own emails that day show he was watching Finney's node connect.
- Weak points: operator status only proves "first to join the channel since it was last empty". The address is a dynamic DSL address, which the provider reassigns. A relay, VPN endpoint, rented machine or another early tester cannot be excluded from the log alone. Geolocation of a dynamic range to one suburb is unreliable; "Los Angeles area" (`lsanca`) is as far as the reverse name goes.
- It conflicts with the UK-style clock settings in sections 2 and 4 unless the node and the author's desk were in different places, or the clock settings were deliberate.
- The 2016 blog also reports that someone unrelated posted on a web forum from the same address in October 2008. That illustrates the reassignment problem. I do not repeat the name; a dynamic address does not identify a person.

## 4. Other clock traces

- Whitepaper PDFs: `-07'00'` on 2008-10-03 and `-06'00'` on 2009-03-24. See `whitepaper.md`.
- Build machine, 10 January 2009: local time equal to UTC within a minute, from RAR directory times against the executable link time. See `bitcoin-v0.1-release.md`.
- SourceForge SVN: 159 commits by `s_nakamoto`, from r15 (2009-10-21 01:08:05 UTC) to r202 (2010-12-15 22:43:51 UTC). The server records UTC only (`+0000` on all 239 revisions), so there is no zone information, only hours: 2 commits between 06:00 and 12:59 UTC, none between 10:00 and 12:59. Measured from `sourceforge-bitcoin-code-revisions.tgz`.
- BitcoinTalk: 539 posts; hours given in `02-facts/known-details.md`. No IP data is public.

## 5. What is not public

- No IP address of Satoshi from any forum, SourceForge or email provider log has been published by those operators.
- The September 2014 takeover of the gmx account produced claims about an IP leak. Those claims come from the attacker, were never verified, and the underlying material is stolen. It is deliberately not used or linked here. The event itself is described in `02-facts/identifiers.md`.

## Unverified

- That Dustin Trammell himself published the mbox files. The lugaxker README gives their origin as his own website; I did not open that URL and worked from the local zip (SHA-256 `00d6d54372c34454c54c2d20aba498d82376b6b3750e7d17ca105487476aa2cc`, matching the README).
- That "Chilkat" plus "MailEnable" means webmail rather than some other submission path. Likely, not proven.
- That the `<hex time.7 digits@domain>` Message-ID format identifies Mozilla Thunderbird or a related client. I believe this is the Thunderbird scheme of that period but did not open a source for it today, and no User-Agent header is public.
- Whether the gmx Date offset came from the computer's clock or from an account setting.
- The 2016 geolocation "Van Nuys" and the "not a Tor exit node" check: reported by the blog and by Lopp, not re-checked by me. I did not query historical Tor exit lists or historical registry data for 68.164.57.219.
- The location of the AnonymousSpeech server in 2008 and 2009. The registry record I read is today's; the range registration date (2008-09-04) and the `+0800` clock make Malaysia likely for that period too.
- Whether the Tor-connected IRC user was Satoshi.
- The transcribed Finney email headers come from OCR of images; individual characters may be wrong (one IP is rendered with a stray digit).
