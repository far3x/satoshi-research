# Known details about the person behind "Satoshi Nakamoto"

Compiled 2026-12-05. Each bullet gives the fact, the evidence, a source, and a confidence tag:

- `[primary]`: Satoshi's own words or files, or a value I measured from a primary file in this session.
- `[analysis]`: a study or inference, by a named author or by me (marked "mine").
- `[claim]`: an assertion by someone else that I could not check against primary material.

"Measured" means computed in this session from local files. Short paths: `lugaxker/` = `raw/lugaxker-nakamoto-archive/src/`, `sni/` = `raw/nakamoto-institute/`. Post URLs given after "post:" are the addresses recorded in the Nakamoto Institute data files; the text was read from the local file, not from the live forum.

Nothing here identifies a person. Several lines of evidence contradict each other, and every one of them could have been arranged on purpose by someone careful about privacy.

## Language and spelling

- He wrote fluent, idiomatic English with very few errors. The New Yorker: "he dashed off about eighty thousand words... and made only a few typos". https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency `[claim]`. My count of his own words in the public corpus (quotes removed): about 51,200 in forum posts and 8,900 in list emails. Measured from `sni/forum_posts.json`, `sni/emails.json`. `[primary]`
- **British spellings occur throughout.** Measured occurrences in his own text (forum plus list emails): favour 1, colour 2, grey 2 and greyed 1, modernised 1, analysed 1, formalised 1, optimisation 11 and optimised 1, decentralised 2, synchronisation 2, neighbour(s) 5, defence 1, cheques 1, labelled 1, labelling 1, maths 1. Examples: "I favour the plan" (2010-08-12, post: https://bitcointalk.org/index.php?topic=691.msg8922#msg8922); "boring grey in colour" (2010-08-27, post: https://bitcointalk.org/index.php?topic=583.msg11405#msg11405); "Paper cheques can bounce" (2008-11-10, http://www.metzdowd.com/pipermail/cryptography/2008-November/014843.html). `[primary]`
- **American spellings occur too.** Same measurement: color 4, realize(d) 5, recognize 1, optimization(s) 2 and optimized 2 and optimize 1, decentralized 6, license(s) 5 (never "licence"), catalog 6, dialog 10, judgment 2, gotten 1. So the spelling is mixed, leaning British for -our and -ise words in running prose and American for software terms. `[primary]`
- British idiom: "Sorry to be a wet blanket. Writing a description for this thing for general audiences is bloody hard." (2010-07-05, post: https://bitcointalk.org/index.php?topic=234.msg1976#msg1976). "bloody" appears once in the corpus. `[primary]`
- "maths": "they rarely get down to cranking away at maths for very long" (2010-06-22, post: https://bitcointalk.org/index.php?topic=197.msg1656#msg1656). Once. `[primary]`
- Other small British forms in private mail: "a supplemental defence" (to Dustin Trammell, 13 January 2009; measured from `lugaxker/Satoshi_Nakamoto.zip`); "keep tweaking the colours" (to Martti Malmi, 4 December 2009; https://mmalmi.github.io/satoshi/). `[primary]`
- In the paper: "favour" once, but "characterized" and "realize". Measured from both PDFs. `[primary]`
- On the early bitcoin.org page: "synchronising the global view". Measured from `lugaxker/bitcoin-org-20090303.tgz`. `[primary]`
- In his coding guideline: "// Comment summarising what this section of code does". Measured from `coding.txt` in `lugaxker/bitcoin-code-r202-trunk.zip`. `[primary]`
- The New Yorker lists "favour", "colour", "grey", "modernised", "bloody hard", and says "An apartment was a 'flat,' math was 'maths'". https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency `[analysis]`. Check: in the public corpus "flat" occurs twice and both times means level ("does the CPU usage go flat", "as dead simple and flat as possible"), never an apartment. Measured. `[primary]`
- Wikipedia adds the words "lad" and "mate". https://en.wikipedia.org/wiki/Satoshi_Nakamoto `[claim]`. Check: neither word occurs in his posts or list emails in the local corpus. Measured. `[primary]`
- Wired: "both his forum posts and his comments in the bitcoin source code used such Brit spellings as optimise and colour". https://www.wired.com/2011/11/mf-bitcoin/ `[analysis]`. Caution on the code: most "colour" hits in the source are the wxWidgets API name `wxColour`, which any wxWidgets programmer must type. Measured from the r202 source. `[primary]`
- The New Yorker also notes: "In an initial post announcing bitcoin, he employed American-style spelling. But after that a British style appeared to flow naturally." Same URL. `[analysis]`
- **Double space after a full stop.** Measured: in his forum posts 1,552 sentence breaks have two or more spaces and 74 have one (95.4 percent double). In his list emails 233 against 11 (95.5 percent). In the paper's extracted text 85 against 17. The habit is consistent from 2008 to 2010 and across email and forum. `[primary]`. Wikipedia lists "double-spaced sentences" among the points that led to speculation about a British or Commonwealth origin: https://en.wikipedia.org/wiki/Satoshi_Nakamoto `[analysis]`. Double spacing is a typing habit taught in many countries, the United States included, so it does not point to a country.
- He wrote "e-mail" with a hyphen (18 times in forum and list text, "email" once) and "sourcecode" as one word (9 times). Measured. `[primary]`
- Dates written day first: "01 Nov 2008" on the early bitcoin.org page and "03/Jan/2009" in the genesis block. Measured from `lugaxker/bitcoin-org-20090303.tgz` and the v0.1 source. `[primary]`
- The genesis block quotes a UK newspaper: "The Times 03/Jan/2009 Chancellor on brink of second bailout for banks". Measured from the v0.1 source and https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b `[primary]`. The Chain Bulletin argues the wording matches the print front page and not the website title, which included the Chancellor's name. https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know `[analysis]`
- The paper is written in the first person plural ("We propose a solution to the double-spending problem"). His emails and posts about his own work use "I" ("I've been working on a new electronic cash system"). Measured from the paper and the 31 October 2008 announcement. `[primary]`

## Time-of-day and timezone evidence

Activity hours:

- **Stefan Thomas's analysis**, as reported by Wired: he "graphed the time stamps for each of Nakamoto's 500-plus bitcoin forum posts; the resulting chart showed a steep decline to almost no posts between the hours of 5 am and 11 am Greenwich Mean Time. Because this pattern held true even on Saturdays and Sundays, it suggested that the lull was occurring when Nakamoto was asleep, rather than at work. (The hours of 5 am to 11 am GMT are midnight to 6 am Eastern Standard Time.)" https://www.wired.com/2011/11/mf-bitcoin/ `[analysis]`. I did not find Thomas's original chart.
- **My reproduction**, measured from `sni/forum_posts.json` (539 BitcoinTalk posts, 2009-11-22 to 2010-12-12): 7 posts (1.3 percent) fall between 05:00 and 10:59 UTC. Per hour: 05:00 3, 06:00 3, 07:00 0, 08:00 0, 09:00 1, 10:00 0, 11:00 0, 12:00 3, 13:00 5. The quietest six-hour window is 06:00 to 11:59 UTC with 4 posts. Busiest hours are 17:00 and 18:00 UTC (65 posts each). Of 150 weekend posts, 3 fall in the 05:00 to 10:59 window. `[primary]`
- SVN commits by `s_nakamoto` (159, October 2009 to December 2010) show the same gap: 05:00 3, 06:00 1, 07:00 0, 08:00 0, 09:00 1, 10:00 to 12:59 none. Measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz`. `[primary]`
- Private emails to Martti Malmi (144) shift the gap slightly later: none between 08:00 and 13:59 UTC, 1 in the 07:00 hour, but 14 in the 05:00 hour and 7 in the 06:00 hour. Measured from `lugaxker/mmalmi-satoshi.html`. `[primary]`
- Read together: he was almost never active between about 07:00 and 12:00 UTC, on any day of the week. That is 07:00 to 12:00 in the UK in winter, 02:00 to 07:00 US Eastern, 23:00 to 04:00 US Pacific, 16:00 to 21:00 in Japan. `[analysis, mine]`
- Posting days: all seven days are used. BitcoinTalk posts by weekday: Mon 64, Tue 49, Wed 81, Thu 102, Fri 93, Sat 58, Sun 92. Measured. `[primary]`
- The Chain Bulletin (Doncho Karaivanov, 23 November 2020) plotted "742 activity instances from 206 days" (539 forum posts, 169 commits, 34 emails) and concluded the pattern fits GMT, US Eastern and US Pacific, ruled out Japan and Australia, then chose London on the strength of the Times headline. https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know `[analysis]`
- Jameson Lopp reached a different conclusion from his own compilation of timestamps: "Satoshi maintained a sleep schedule consistent with someone staying in the Pacific time zone." https://blog.lopp.net/was-satoshi-a-greedy-miner/ `[analysis]`
- The New Yorker: "his comments tended to appear after normal business hours ended in the United Kingdom". https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency `[analysis]`

Clock settings left in files and headers:

- **gmx emails carry UK-style offsets.** 144 emails to Malmi: `+0100` from 2 May to 24 October 2009, `+0000` from 26 October 2009 to 6 March 2010, `+0100` from 16 May to 4 October 2010, `+0000` from 1 December 2010 to 22 February 2011. The 2009 switch falls on the European clock-change weekend (25 October), a week before the US change. The five P2P research list emails of February 2009 are `+0000`. Measured from `lugaxker/mmalmi-satoshi.html` and `lugaxker/p2p-research-mailing-list-2009-February.txt.gz`. `[primary]`
- **The build computer was on UTC plus 0 in January 2009.** A directory time stored as local time in the release archive (23:15:06 on 10 January) is 54 seconds from the executable's UTC link time (23:16:00). Measured from `lugaxker/bitcoin-0.1.0.rar` and the executable inside `bitcoin-0.1.0.tgz`; reasoning in `04-artifacts/bitcoin-v0.1-release.md`. `[analysis, mine, unreviewed]`
- **The paper PDFs carry North American offsets.** `-07'00'` on 3 October 2008 and `-06'00'` on 24 March 2009. Measured from both PDFs. `[primary]`. The two values do not fit one US zone, since both dates are in daylight saving time. `[analysis, mine]`; gwern also notes the mismatch: https://gwern.net/doc/bitcoin/2008-nakamoto
- **vistomail emails carry `+0800`,** which is the mail provider's server in Malaysia and says nothing about him. Measured; see `04-artifacts/network-traces.md`. `[primary]`
- **A node in the Los Angeles area.** On 10 January 2009 the only other reachable Bitcoin node, which was also operator of the bootstrap IRC channel, was at 68.164.57.219, a Covad DSL address with the reverse name `h-68-164-57-219.lsanca54.dynamic.covad.net`. Measured from `lugaxker/hal-debug.log`. `[primary]` for the log content. That this node was Satoshi's own is the reading of https://whoissatoshi.wordpress.com/2016/02/20/satoshi-in-california/ and https://blog.lopp.net/hal-finney-was-not-satoshi-nakamoto/ `[analysis]`
- **These signals conflict.** UK-style clock on the build machine and mail client; US-style offsets in the PDFs; a California node; a UK newspaper; an activity gap that fits a late riser in the UK or an ordinary sleeper in North America. Possible reconciliations (more than one computer, remote machines, deliberate settings, travel) are all speculation. `[analysis, mine]`

## Software and tools

Operating systems:

- Windows was the development platform. The first release was "Windows only for now" (announcement, 2009-01-08, https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html). `[primary]`
- "I've been testing on XP SP2" (to Hal Finney, 10 January 2009; measured from `lugaxker/finneynakamotoemails.pdf`). `[primary]`
- The v0.1 readme lists "Windows NT/2000/XP (and probably Vista). Vista hasn't been tested yet." Measured from `lugaxker/bitcoin-0.1.0.tgz`. `[primary]`
- In October 2009 he tested on "XP and Vista" and wrote "I guess we gotta test Windows 7 now" (to Malmi, 21 October 2009; https://mmalmi.github.io/satoshi/). `[primary]`
- Linux came later: "I've been working on getting my linux machine set up and building the dependencies" (to Malmi, 29 October 2009; same URL). Then "I compiled and ran on 64-bit Ubuntu 9.10 Karmic" (2010-01-29, post: https://bitcointalk.org/index.php?topic=18.msg174#msg174), "I disabled gdm on my Ubuntu system so it boots into command line" (2010-02-23, post: https://bitcointalk.org/index.php?topic=60.msg434#msg434), "I built it on Ubuntu 10.04" (2010-06-25, post: https://bitcointalk.org/index.php?topic=199.msg1760#msg1760). `[primary]`
- He described himself as not a Linux expert: "Maybe someone with more Linux experience knows how to install the library it needs." (2010-06-25, same post). `[primary]`
- No Mac: "I don't know if I broke the Mac OSX build, someone will need to check that." (2010-07-26, post: https://bitcointalk.org/index.php?topic=576.msg5904#msg5904). The Mac version was contributed by Laszlo Hanyecz. `[primary]`

Compilers and libraries:

- "Compilers Supported: MinGW GCC (v3.4.5), Microsoft Visual C++ 6.0 SP6". Measured from `src/readme.txt` in v0.1. `[primary]`
- "I've never had a GCC compiler bug before"; "I can't use MSVC 6.0 for the release because its optimization of the SHA-256 routines is too slow"; MSVC 6.0 kept for debug builds because its runtime "shipped preinstalled on Windows". To Hal Finney, 10 January 2009; measured from `lugaxker/finneynakamotoemails.pdf`. `[primary]`
- "MinGW still only has good old stable 3.4.5... When I looked at the 3.4.5 compiled SHA disassembly, I couldn't see any room for improvement at all." (2010-06-27, post: https://bitcointalk.org/index.php?topic=199.msg1834#msg1834). He read compiler output at the assembly level. `[primary]`
- "I test compiled MinGW, VC and Ubuntu." (2010-07-26, post above). `[primary]`
- Libraries in v0.1: wxWidgets 2.8, OpenSSL 0.9.8h, Berkeley DB 4.7.25, Boost. Measured from the makefile, readme and strings in the binaries. `[primary]`
- Build helpers named in the readme: MSYS (for Berkeley DB), Perl (OpenSSL's `Configure`). Measured. `[primary]`
- GUI designer: wxFormBuilder ("C++ code generated with wxFormBuilder (version Apr 16 2008)"). Measured from `uibase.cpp`. `[primary]`
- Version control: none public until Malmi created the SourceForge SVN repository (r1 by `sirius-m`, 2009-08-30); Satoshi's first commit is r15 on 2009-10-21. Measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz`. `[primary]`
- Packaging: RAR archives in the WinRAR 3.x format, later an installer (`setup.nsi`, NSIS, present in r202). Measured. `[primary]`

Documents, keys, mail:

- The paper was written in OpenOffice.org 2.4 Writer and exported to PDF 1.4 with its built-in exporter, on US Letter paper, in Times New Roman with Century Schoolbook Bold headings, Arial, Courier New and OpenSymbol. Measured from both PDFs. `[primary]`. Times New Roman, Arial and Courier New are Microsoft fonts, consistent with writing it on Windows `[analysis, mine]`.
- PGP: GnuPG 1.4.7, Windows (MinGW) build. Measured from the key file's armor header. `[primary]`
- Email until early 2009: the web interface of the AnonymousSpeech service (headers show the provider's own mail software, "Chilkat" and "MailEnable"). Measured from `lugaxker/Satoshi_Nakamoto.zip`. `[primary]`
- Email from 2009: the gmx.com account, read with a program that downloads mail: "I just now downloaded my e-mail since the beginning of April" (to Malmi, 16 May 2010; https://mmalmi.github.io/satoshi/). The Message-IDs of his gmx emails embed the send time in hex, a desktop mail client pattern. Measured from `lugaxker/p2p-research-mailing-list-2009-February.txt.gz`. `[primary]` for both facts; which client it was is not established.
- Browser: "I worked out the sourceforge login problem, it was some tricky thing on the login page that exposed a quirky bug in a browser add-in." (to Malmi, 30 September 2009; https://mmalmi.github.io/satoshi/). So he used a browser with add-ins. Which one is not stated. `[primary]`
- Tor: he built proxy support for it ("Proxy support for use with TOR", v0.2 release notes, 2009-12-16, post: https://bitcointalk.org/index.php?topic=16.msg73#msg73) and wrote "I've done a careful scrub to make sure it doesn't use DNS or do anything that would leak your IP while in proxy mode" (2009-11-22, post: https://bitcointalk.org/index.php?topic=7.msg32#msg32). `[primary]`. The Bitcoin Wiki states that he "sends mail when connected via Tor": https://en.bitcoin.it/wiki/Satoshi_Nakamoto `[claim]`

Hardware:

- Lerner concludes the dominant early miner was "simply multi-threading in a high-end CPU" and not a farm of 50 computers. https://bitslog.com/2020/08/22/the-patoshi-mining-machine/ `[analysis]`
- Lopp estimates that miner at about 4.3 million hashes per second on average over the first five months of 2009 and relays Lerner's view that the computer "was probably a quad-core". https://blog.lopp.net/was-satoshi-a-greedy-miner/ `[analysis]`

## Skills and stated background

- Language: C++ from the start. "I'm also nearly finished with a C++ implementation to release as open source" (to Adam Back, 20 August 2008; measured from `lugaxker/adam-back-exhibit-ab1.pdf`). `[primary]`
- Windows programming depth: Win32 API, Winsock, threads and critical sections, `%appdata%` conventions, MSVC 6.0 runtime distribution details. Measured from `headers.h` in v0.1 and the Finney and Trammell emails. `[primary]`
- Coding style: Hungarian notation, Allman braces, 4-space indent, his own macros (`loop`, `foreach`, `CRITICAL_BLOCK`). Measured; see `04-artifacts/bitcoin-v0.1-release.md`. `[primary]`
- "I'm better with code than with words though." (2008-11-14, http://www.metzdowd.com/pipermail/cryptography/2008-November/014853.html). `[primary]`
- "I actually did this kind of backwards. I had to write all the code before I could convince myself that I could solve every problem, then I wrote the paper." (2008-11-09, http://www.metzdowd.com/pipermail/cryptography/2008-November/014832.html). `[primary]`
- Start of the work: "Since 2007. At some point I became convinced there was a way to do this without any trust required at all and couldn't resist to keep thinking about it. Much more of the work was designing than coding." (2010-06-18, post: https://bitcointalk.org/index.php?topic=195.msg1617#msg1617). `[primary]`
- "I believe I've worked through all those little details over the last year and a half while coding it" (2008-11-17, http://www.metzdowd.com/pipermail/cryptography/2008-November/014863.html). That puts the start of coding around May 2007. `[primary]`
- "need a break from it after 18 months development" (to Malmi, 21 July 2009; https://mmalmi.github.io/satoshi/). `[primary]`
- On the SHA-256 code: "When I wrote it more than 2 years ago" (2010-07-18, post: https://bitcointalk.org/index.php?topic=453.msg4068#msg4068), so before July 2008. `[primary]`
- "I wish there was something like that when I originally researched this three years ago, there was scant to nothing back then." (to Jon Matonis, 4 March 2010; measured from `lugaxker/email-to-jon-matonis.txt`). Again early 2007. `[primary]`
- Dated artifacts agree: an OpenSSL build linked 28 August 2008 and a test genesis block stamped 10 September 2008. Measured; see `04-artifacts/`. `[primary]`
- Knowledge of prior digital cash: he cites Hashcash, and knew Chaum's DigiCash, e-gold (including "dusting" spam), Usenet timestamping services and reusable proofs of work. Measured from the Trammell emails and the list emails. `[primary]`
- He did **not** know Wei Dai's b-money until Adam Back pointed it out: "Thanks, I wasn't aware of the b-money page, but my ideas start from exactly that point." (21 August 2008; measured from `lugaxker/adam-back-exhibit-ab1.pdf`). His draft citation guessed its year as "(2006?)"; it was 1998. `[primary]`
- Wei Dai then told him about Nick Szabo's bit gold, which the paper does not cite; the early bitcoin.org page links both. https://gwern.net/doc/bitcoin/2008-nakamoto ; measured from `lugaxker/bitcoin-org-20090303.tgz`. `[primary]`
- The Bitcoin Wiki: "He seems to be very familiar with the cryptography mailing list, but there are no non-Bitcoin posts from him on it." https://en.bitcoin.it/wiki/Satoshi_Nakamoto `[claim]`
- Economics: the New Yorker says he "covered topics ranging from the theories of the Austrian economist Ludwig von Mises to the history of commodity markets". https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency `[claim]`
- He debugged fast and from logs: "If you have any trouble with it, send me your debug.log file. I can often figure out what went wrong just from that." (to Trammell, 13 January 2009; measured from `lugaxker/Satoshi_Nakamoto.zip`). On 10 January 2009 he went from Finney's crash report (19:13 UTC) to a rebuilt executable (linked 23:16 UTC) in about four hours. Measured from `lugaxker/bitcoin-list-archive.txt` and the executable. `[primary]`

## Things he said about himself

- Profile claims: male, Japan, and an age that implies a birthday in spring 1975. https://web.archive.org/web/20110317060514/http://p2pfoundation.ning.com/profile/SatoshiNakamoto `[primary]` as a claim he entered; nobody treats it as true. Wired: "It seemed doubtful that Nakamoto was even Japanese." https://www.wired.com/2011/11/mf-bitcoin/
- He had a job or other occupation: "I'm not going to be much help right now either, pretty busy with work" (to Malmi, 21 July 2009; https://mmalmi.github.io/satoshi/). `[primary]`
- He disappeared for six weeks in spring 2010: "I've also been busy with other things for the last month and a half. I just now downloaded my e-mail since the beginning of April." (to Malmi, 16 May 2010; same URL). The public corpus has no post or list email from him in April 2010. Measured. `[primary]`
- He knew donors: "There are donors I can tap if we come up with something that needs funding, but they want to be anonymous" (21 July 2009); "I got a donation offer for $2000 USD... he wants to remain anonymous, so please keep the envelope's origin private" (23 June 2010). Malmi later confirmed receiving $3600. Same URL. `[primary]`
- He wanted bitcoin.com first: "I tried to buy bitcoin.com before I started but there was no chance" (to Malmi, 24 August 2009; same URL). `[primary]`
- On his politics, lightly: "It's very attractive to the libertarian viewpoint if we can explain it properly." (2008-11-14, URL above). And to Laszlo Hanyecz: "I don't mean to sound like a socialist, I don't care if wealth is concentrated, but for now, we get more growth by giving that money to 100% of the people than giving it to 20%." (measured from `lugaxker/email-to-laszlo-hanyecz.txt`, a copy of a public post by the journalist Nathaniel Popper). `[primary]`
- On his own testing: "I'm kind of surprised there was a crash, I've tested heavily"; "I'm really dismayed to have this botch up the release after all that stress testing." (to Finney, 10 January 2009; measured from `lugaxker/finneynakamotoemails.pdf`). `[primary]`
- "I've moved on to other things. It's in good hands with Gavin and everyone." (to Mike Hearn, 23 April 2011; https://plan99.net/~mike/satoshi-emails/thread5.html). `[primary]`
- "I wish you wouldn't keep talking about me as a mysterious shadowy figure, the press just turns that into a pirate currency angle." (to Gavin Andresen, 26 April 2011; https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today). `[primary]`
- How others who dealt with him saw him: Hal Finney, 2013: "I thought I was dealing with a young man of Japanese ancestry who was very smart and sincere." https://bitcointalk.org/index.php?topic=155054.0 `[claim]`

## Things he refused or avoided

- Personal detail of any kind. The New Yorker: "he never revealed a personal detail". https://www.newyorker.com/magazine/2011/10/10/the-crypto-currency `[claim]`. My own reading of the corpus found work habits and tools, nothing about family, place, age or employer beyond the lines quoted above.
- Identity infrastructure was anonymous from day one: anonymous mail service, proxy domain registration, a throwaway file host for the draft. See `identifiers.md`. `[primary]`
- Signing anything with his PGP key. See `04-artifacts/pgp-key.md`. `[primary]`
- Leaving real file times in releases: file timestamps in the release archives were replaced with artificial ones. Measured; see `04-artifacts/bitcoin-v0.1-release.md`. `[primary]`
- Voice or video contact, or meeting anyone: no meeting or call is recorded in any source I opened. `[analysis, mine]`
- Investment language: "I'm uncomfortable with explicitly saying 'consider it an investment'. That's a dangerous thing to say and you should delete that bullet point." (to Malmi, 11 June 2009; https://mmalmi.github.io/satoshi/). `[primary]`
- Advertising anonymity: he removed the word "anonymous" from the bitcoin.org homepage (to Malmi, 6 July 2010; same URL). `[primary]`
- Legal exposure for helpers: he advised Malmi against translating the site into his own language because "the standard answer about legalities is that it's only intended for people in other countries" (11 February 2010; same URL). `[primary]`
- Running an exchange: "I don't want to do an exchange business myself, but it can be done independently of me." (to Malmi, August 2009; same URL). `[primary]`
- Handling donated money himself: he had cash sent by post to Malmi and asked him to "act as the project's treasurer" (22 June 2010; same URL). `[primary]`
- WikiLeaks: "No, don't 'bring it on'. The project needs to grow gradually so the software can be strengthened along the way. I make this appeal to WikiLeaks not to try to use Bitcoin." (2010-12-05, post: https://bitcointalk.org/index.php?topic=1735.msg26999#msg26999). Then: "It would have been nice to get this attention in any other context. WikiLeaks has kicked the hornet's nest, and the swarm is headed towards us." (2010-12-11, post: https://bitcointalk.org/index.php?topic=2216.msg29280#msg29280). `[primary]`
- A GPU mining race: "We should have a gentleman's agreement to postpone the GPU arms race as long as we can for the good of the network." (2009-12-12, post: https://bitcointalk.org/index.php?topic=12.msg54#msg54). `[primary]`
- Calling the software finished: he argued against labelling a release 1.0 ("I don't want to put my money in something that's 1.0", 2010-06-27, post: https://bitcointalk.org/index.php?topic=217.msg1827#msg1827). `[primary]`
- Publicity about himself: the "mysterious shadowy figure" line above. `[primary]`
- Replying after April 2011: Gavin Andresen calls the 26 April 2011 exchange "my last email exchange with Satoshi"; his reply told Satoshi he had agreed to speak at an event for US intelligence agencies. No answer is recorded. https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today `[primary]` for the exchange; that the talk caused the silence is speculation.

## Money and coins

What is certain:

- The genesis block reward (50 BTC) cannot be spent. https://en.bitcoin.it/wiki/Genesis_block ; unspent as of today per https://blockstream.info/api/tx/4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b/outspends `[primary]`
- He mined block 9 and spent it: 10 BTC to Hal Finney in block 170 on 12 January 2009, 40 BTC change. https://blockstream.info/api/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16 ; Finney's account at https://bitcointalk.org/index.php?topic=155054.0 `[primary]`
- He gave coins to early testers: "If you give me your IP, I'll send you some coins." (to Trammell, 13 January 2009); Trammell then refers to "that first transfer of 25.00". Measured from `lugaxker/Satoshi_Nakamoto.zip`. `[primary]`
- He said the easy early mining was deliberate: "I made the proof-of-work difficulty ridiculously easy to start with" (release announcement, URL above). `[primary]`
- He never stated how many coins he held. Nothing in the corpus gives a number. Measured (no such statement found). `[primary]`

What is estimated (the "Patoshi" research):

- **Sergio Demian Lerner, 2013.** Tracking the ExtraNonce field in early coinbases, he found one entity mining "right from block 1, and with the same performance as the genesis block". He analysed blocks 0 to 36,288: "from the 1814400 BTC awarded, 1148800 BTC has never been spent (63%)", and estimated "at eyesight that Satoshi fortune is around 1M Bitcoins". He noted the miner restarted "approximately every 100 hours". https://bitslog.com/2013/04/17/the-well-deserved-fortune-of-satoshi-nakamoto/ `[analysis]`
- **Lerner, 2019.** "about 22k blocks in total"; "close to 1.1M coins"; "99.9% of all Patoshi blocks are unspent. While only 10% of all non-Patoshi blocks are unspent"; Patoshi blocks "account for 43% of all the blocks in the first 50k"; no timestamp inversions between Patoshi blocks, which he reads as "a single PC clock"; the last byte of the nonce in every Patoshi block lies in the ranges 0 to 9 or 19 to 58; longest mining pause 10 days. Estimated tagging error 0.1 percent. https://bitslog.com/2019/04/16/the-return-of-the-deniers-and-the-revenge-of-patoshi/ `[analysis]`
- **Lerner, 2020.** Patoshi block timestamps start about 5 minutes after the previous block ("312" seconds), as if the miner paused or shifted its clock after each block it found. https://bitslog.com/2020/06/22/a-new-mystery-in-patoshi-timestamps/ `[analysis]`
- **BitMEX Research, 20 August 2018.** Repeated the work and concluded "although the evidence is far less robust than many assume, there is reasonable evidence that a single dominant miner in 2009 could have generated around 700,000 bitcoin". They agree with Lerner up to August 2009 and find the pattern weaker after. https://web.archive.org/web/20210104183750/https://blog.bitmex.com/satoshis-1-million-bitcoin/ `[analysis]`
- **Whale Alert, 20 July 2020.** "1,125,150 bitcoin mined up to block 54,316"; "an estimated 22,503 out of the first 54,316 blocks"; "For 50 of these blocks the coinbase transactions... have been spent"; blocks they say were mined and spent by Satoshi: 9, 286, 688, 877, 1760, 2459, 2485, 3479, 5326, 9443, 9925, 10645, 14450, 15625, 15817, 19093, 23014, 28593 and 29097. https://web.archive.org/web/20211223042454/https://whale-alert.medium.com/the-satoshi-fortune-e49cf73f9a9b `[analysis]`
- **Jameson Lopp, 16 September 2022.** "Fewer than 20 of the 22,000+ blocks (0.09%) were spent"; the miner held "over half of the network hashrate up until October 2009" and "only became a minority hashrate miner after voluntarily decreasing their hashrate multiple times"; average about 4.3 Mhps in early 2009; two mining instances ran at once during blocks 1400 to 1916. He argues that "Satoshi planned to decrease their hashrate all along". https://blog.lopp.net/was-satoshi-a-greedy-miner/ `[analysis]`
- All of these are attributions to a mining pattern. Lerner's own caveat: "I can't assure with 100% certainty that the all the black dots are owned by Satoshi". None of the keys has signed anything.

Other money facts:

- Project money went through Malmi: a $3,600 cash donation from an anonymous donor arrived in July 2010 and Satoshi asked for "a simple accounting" of expenses. https://mmalmi.github.io/satoshi/ `[primary]`
- The genesis address has since received 57.73910941 BTC in small payments from the public; none has moved. https://blockstream.info/api/address/1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa `[primary]`
- Wikipedia summarises: "As of 2021, Nakamoto is estimated to own between 750,000 and 1,100,000 bitcoin." https://en.wikipedia.org/wiki/Satoshi_Nakamoto `[claim]`

## Departure

- Last forum post: 2010-12-12 18:22:33 UTC, announcing version 0.3.19 ("There's more work to do on DoS, but I'm doing a quick build of what I have so far in case it's needed"). Post: https://bitcointalk.org/index.php?topic=2228.msg29479#msg29479 ; measured from `sni/forum_posts.json`. `[primary]`
- Last seen logged in to the forum: "Last Active: December 13, 2010, 04:45:41 PM". https://bitcointalk.org/index.php?action=profile;u=3 `[primary]`
- Last mailing list email: 2010-12-13 16:12:09 UTC, "Bitcoin 0.3.19 is released". Measured from `lugaxker/bitcoin-list-archive.txt`. `[primary]`
- Last code commit: SVN r202, 2010-12-15 22:43:51 UTC, log message "get external ip from irc". Measured from `lugaxker/sourceforge-bitcoin-code-revisions.tgz`. `[primary]`
- Last email in Malmi's published archive: 22 February 2011. Malmi notes his archive is incomplete after early 2011. https://mmalmi.github.io/satoshi/ `[primary]`
- To Mike Hearn, 23 April 2011, when asked whether he planned to rejoin the community: "I've moved on to other things. It's in good hands with Gavin and everyone." https://plan99.net/~mike/satoshi-emails/thread5.html `[primary]`
- Last known message: to Gavin Andresen, 26 April 2011, subject "alert key": "I've moved on to other things and will probably be unavailable. Here's the CAlert key and broadcast code in case you need it. You should probably give it to at least one or two other people." https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today `[primary]`
- The handover was gradual: his forum activity fell from 146 posts in July 2010 to 22 to 38 a month in the autumn. Measured (posts and list emails per month: 2010-07 146, 2010-08 129, 2010-09 38, 2010-10 29, 2010-11 22, 2010-12 24). `[primary]`
- The Bitcoin Wiki: "His involvement in the Bitcoin project had tapered and by late 2010 it has ended." https://en.bitcoin.it/wiki/Satoshi_Nakamoto `[claim]`
- Nothing after 26 April 2011 is verified. See `timeline.md` and `identifiers.md`.

## Unverified

- Stefan Thomas's original chart or post. I have only Wired's description.
- The Times print front page versus website headline difference. Reported by the Chain Bulletin; I did not see the page images.
- The P2P Foundation birth date of 5 April 1975 (see `identifiers.md`).
- Which mail program, browser, text editor or IDE he used. No source names them.
- Whether "busy with work" meant paid employment.
- The date of the email to Laszlo Hanyecz. The local copy carries no date; the archive that supplied it labels it 2010-05-17, which I could not confirm.
- Lopp's and Lerner's hash rate and CPU estimates; I did not re-run chain analysis.
- The Wikipedia holdings range and its sources.
- Whether the forum's "575 posts" counter and the 539 posts in the Nakamoto Institute collection differ because of deleted or moved posts. Not investigated.
