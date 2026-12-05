# Leads and open questions

Working notes. Two lists: what is still missing from the record, and details in the record that look worth a closer
look. Nothing here is a conclusion. Each item says where the evidence is so it can be checked.

[Back to the root](../README.md)

## A. Gaps: messages that exist or existed but are not in this archive

| # | Gap | What we know | How to close it |
|---|---|---|---|
| A1 | 36 BitcoinTalk posts | His profile shows 575 posts. The forum's own list shows 539, and all 539 are in the archive (`raw/bitcointalk/`, checked 2026-12-05) | Ask the forum admin (theymos) what the 36 are: deleted posts, a hidden board, or a counter that includes imported posts |
| A2 | The first forum | Before 22 November 2009 the project forum was at `bitcoin.sourceforge.net/boards`. In #0140 he writes "The old forum can still be reached here ... I'll repost some selected threads here". No post from that forum is in any archive we hold. Wayback Machine index checked 2026-12-05: the only captures of `/boards` are error pages from July 2010 onward (`raw/wayback-sourceforge/wayback-index-2026-12-05.txt`) | Ask Martti Malmi, who ran that site, or early users, whether a database dump or saved pages survive |
| A3 | SourceForge wiki edits | He worked on the project wiki and FAQ in 2009 (many emails with Martti Malmi are about it). The Wayback Machine holds four captures from 2009: the home page (11 May), the wiki front page (21 June and 7 December) and the FAQ (13 December), saved in `raw/wayback-sourceforge/`. The home page text is Malmi's wording: in #0352 Satoshi tells him "you worded it so carefully" | The page history (who wrote which line) is not in the captures. Compare the FAQ text with the answers Satoshi sent Malmi on 3 May 2009 to see which sentences are his |
| A4 | Laszlo Hanyecz emails | Hanyecz says he exchanged hundreds of emails. One excerpt is public | Only Hanyecz can publish them |
| A5 | Gavin Andresen emails | Only the last one (26 April 2011) is public in full. They worked together for months, so there were more | Check whether any were filed as exhibits in Kleiman v Wright or COPA v Wright (not checked yet) |
| A6 | Martti Malmi, 2011 | His archive covers only his old university address. He says mail to his later address was not kept | None unless he finds a backup |
| A7 | Jon Matonis | He says everything except the last email was purged | None |
| A8 | Mike Hearn timestamps | The five threads are Gmail print views. Times are on the exporter's clock with no timezone | Ask Hearn for the raw headers, or find one message with a known UTC time to calibrate |
| A9 | Other early correspondents | Nicholas Bohm, NewLibertyStandard, Jeff Garzik, theymos and others dealt with him by email or private message. Nothing published in full that we have found | See [`../03-people/README.md`](../03-people/README.md) for who has published what |
| A10 | The pre-release source email of November 2008 | Hal Finney's reply of 19 November 2008 has the subject "Re: Bitcoin source files attached" and copies Ray Dillinger (`bear@sonic.net`) and James A. Donald (`jamesd@echeque.com`), so Satoshi's original went to all three. The original email is not public; the code is (`raw/lugaxker-nakamoto-archive/src/bitcoin-nov08.tgz`) | Dillinger or Donald could publish their copy with headers |
| A11 | The August 2008 draft | His first emails link a draft at `upload.ae/file/6157/ecash-pdf.html` titled "Electronic Cash Without a Trusted Third Party". We hold the 3 October 2008 draft, not this one | Ask Adam Back or Wei Dai whether they kept the file |
| A12 | BitcoinTalk private messages | The forum had private messaging and he invited people to "PM or e-mail me" (#0192). No private message has been published that we have found | Recipients would have to publish them |

## B. Details in the record worth a closer look

Each one is a measured or quoted fact. The "why it matters" column is a question, not an answer.

| # | Detail | Evidence | Why it may matter |
|---|---|---|---|
| B1 | His computer clock followed the UK calendar | All 149 GMX emails with a Date header show `+0000` in winter and `+0100` in summer, switching on the UK dates. Six emails from 26 to 31 October 2009 already show `+0000`, when US clocks had not changed yet. See section 5 of [`measured-from-corpus.md`](../02-facts/measured-from-corpus.md) | Either he was in that timezone, or he set his clock to it on purpose. It does not match his sleeping hours (B2) |
| B2 | He was almost never active 07:00 to 13:00 UTC | 8 of 900 exactly-timed messages and commits fall in that window (0.9%) | That is night in the Americas, daytime in Europe, evening in Japan |
| B3 | His quiet hours move with the seasons | Winter: quiet 07:00 to 13:00 UTC, activity picks up at 16:00. Summer: quiet 06:00 to 12:00, picks up at 15:00 | A one-hour shift is what daylight saving time does. Japan has none. Needs a proper test, the sample is small |
| B4 | He could not accept incoming connections | #0035, 12 January 2009, to Hal Finney: "I can't receive incoming connections from where I am, which has made things more difficult" | He was on a network where he could not open a port: an office, a campus, a shared connection, or an anonymising service |
| B5 | He gave the time in GMT | #0120, 12 November 2009: "Right now (04:50 GMT)" | A habit, or a deliberate neutral reference |
| B6 | Mixed spelling | British: favour, neighbour, grey, maths, defence, cheque, analyse, synchronise. American: color, minimize, program, license, dialog, judgment. Section 6 of the measurements | Mixed usage is common for people who learned one variety and work in the other, and for Canadians, Australians and others |
| B7 | Two spaces after a sentence | 96% of sentence ends across forum posts and emails | Common among people who learned to type on typewriters or in older typing classes. Useful as a filter on other writing samples |
| B8 | Old Windows toolchain | He names MSVC 6.0 (1998) and GCC 3.4.5 via MinGW (2005). See "His computers and tools" in [`said-about-himself.md`](../02-facts/said-about-himself.md) | Suggests a long-time Windows C++ programmer who kept tools he knew |
| B9 | New to Linux in late 2009 | "I've been working on getting my linux machine set up" (October 2009); "much more linux capable than me" (December 2010) | Narrows the technical profile |
| B10 | The timeline he gave | Research "three years ago" (written March 2010); "18 months development" (July 2009); hashing code "more than 2 years ago" (July 2010) | Points to research in 2007 and coding from about early 2008 |
| B11 | Other work | "pretty busy with work" (July 2009); "busy with other things for the last month and a half" (May 2010), matching 53 days of total silence from 24 March 2010 | He had something else that took his time in blocks of weeks |
| B12 | Low days of the week | Saturday and Tuesday have about half the messages of Thursday; Sunday is one of the busiest days | A weekly routine. Worth checking whether it changes over time |
| B13 | Access to anonymous donors | "There are donors I can tap ... but they want to be anonymous" (July 2009); a "$2000 USD" cash donation arranged by post (June 2010) | He had contacts willing to send money, and he routed it through Martti Malmi rather than receive it |
| B14 | Two mail setups | Until March 2009: `vistomail.com` / `anonymousspeech.com`, written in the provider's web interface (server clock `+0800`, mailer "Chilkat"). From February 2009: `gmx.com` from a mail program on his own machine | The switch is when his own clock starts to show up in headers |
| B15 | The same day, three announcements | 10 January 2009: to Adam Back at 18:46 UTC, to Wei Dai at "11:17 AM" on Dai's clock, on the list two days earlier | If Dai's clock was US Pacific the two private emails are 31 minutes apart |
| B16 | Two SourceForge accounts | #0081, 7 May 2009: "It thinks I'm a different S_nakamoto from the one that has admin access" | He registered the name twice |
| B18 | The two 2015 emails took different routes | Raw headers in [`../01-messages/disputed/after-april-2011.md`](../01-messages/disputed/after-april-2011.md): the August 2015 email passed through vistomail's own server; the December 2015 email ("I am not Craig Wright") came from a residential cable address posing as vistomail, with no Date or Message-ID of its own | The December one is a forged sender. The August one means someone could send as that address from inside vistomail in 2015, which is not the same as being him: the account could have lapsed, been registered again, or been taken over |
| B17 | He never names a place | In 777 verified messages there is no country, city, employer, school or age. "Japan" and "time zone" never appear in his own words | The absence is itself a measure of how careful he was |

## C. How to take this further

1. Close the gaps in list A that can be closed with archive searches (A2, A3, A5, A12).
2. Turn B1 to B3 into a proper timing study: per-period hour profiles, with the weeks where US and European clocks differ analysed separately.
3. Build a feature sheet of his writing habits from the corpus (spacing, spelling choices, hyphenation, favourite words, sign-offs) so any other text can be compared on the same features.
4. Read the 144 Malmi emails and 16 Hearn emails closely. They are the least studied and the most personal.
5. Any comparison with a named person must use that person's public writing, state the method, and be written up as similarity, not identity.
