# Measured from the corpus

Numbers computed by `scripts/measure.py` from `data/messages.jsonl` (801 verified messages by Satoshi) and `data/commits.csv` (159 commits by `s_nakamoto`). These are measurements, not conclusions. Quoted text from other people is excluded from every language count.

## 1. Volume by month

| Month | Messages | Code commits |
|---|---|---|
| 2008-08 | 3 | 0 |
| 2008-09 | 0 | 0 |
| 2008-10 | 1 | 0 |
| 2008-11 | 15 | 0 |
| 2008-12 | 1 | 0 |
| 2009-01 | 48 | 0 |
| 2009-02 | 17 | 0 |
| 2009-03 | 1 | 0 |
| 2009-04 | 9 | 0 |
| 2009-05 | 7 | 0 |
| 2009-06 | 3 | 0 |
| 2009-07 | 4 | 0 |
| 2009-08 | 3 | 0 |
| 2009-09 | 1 | 0 |
| 2009-10 | 12 | 6 |
| 2009-11 | 53 | 12 |
| 2009-12 | 25 | 10 |
| 2010-01 | 11 | 2 |
| 2010-02 | 68 | 18 |
| 2010-03 | 19 | 2 |
| 2010-04 | 0 | 0 |
| 2010-05 | 18 | 4 |
| 2010-06 | 49 | 16 |
| 2010-07 | 162 | 25 |
| 2010-08 | 136 | 24 |
| 2010-09 | 38 | 13 |
| 2010-10 | 31 | 9 |
| 2010-11 | 22 | 11 |
| 2010-12 | 33 | 7 |
| 2011-01 | 5 | 0 |
| 2011-02 | 1 | 0 |
| 2011-03 | 2 | 0 |
| 2011-04 | 3 | 0 |

Months with no message and no commit at all: 2008-09, 2010-04.

## 2. Longest silences (no message and no commit)

| Days | From | To |
|---|---|---|
| 71 | 2008-08-22 (message #0003) | 2008-10-31 (message #0004) |
| 53 | 2010-03-24 (message #0301) | 2010-05-16 (message #0302) |
| 42 | 2011-03-09 (message #0798) | 2011-04-20 (message #0799) |
| 35 | 2009-07-21 (message #0109) | 2009-08-24 (message #0110) |
| 34 | 2009-06-14 (message #0105) | 2009-07-19 (message #0106) |
| 32 | 2009-03-04 (message #0086) | 2009-04-06 (message #0087) |
| 32 | 2009-08-29 (message #0112) | 2009-09-30 (message #0113) |
| 29 | 2008-12-10 (message #0020) | 2009-01-08 (message #0021) |
| 28 | 2011-01-25 (message #0795) | 2011-02-22 (message #0796) |
| 21 | 2008-11-19 (message #0019) | 2008-12-10 (message #0020) |

## 3. Hour of day (UTC)

Only timestamps that are exact are used: forum posts (server time), emails with a full Date header, SourceForge list emails, and commits. The 58 emails whose published copy shows only the recipient's clock are left out.

| Hour (UTC) | Messages | Share | Commits | Bar |
|---|---|---|---|---|
| 00:00 | 38 | 5.1% | 12 | ########################## |
| 01:00 | 32 | 4.3% | 10 | ###################### |
| 02:00 | 23 | 3.1% | 9 | ################ |
| 03:00 | 16 | 2.2% | 2 | ########### |
| 04:00 | 16 | 2.2% | 5 | ########### |
| 05:00 | 18 | 2.4% | 3 | ############ |
| 06:00 | 12 | 1.6% | 1 | ######## |
| 07:00 | 2 | 0.3% | 0 | # |
| 08:00 | 1 | 0.1% | 0 | # |
| 09:00 | 1 | 0.1% | 1 | # |
| 10:00 | 0 | 0.0% | 0 |  |
| 11:00 | 1 | 0.1% | 0 | # |
| 12:00 | 3 | 0.4% | 0 | ## |
| 13:00 | 5 | 0.7% | 2 | ### |
| 14:00 | 16 | 2.2% | 2 | ########### |
| 15:00 | 29 | 3.9% | 7 | #################### |
| 16:00 | 63 | 8.5% | 18 | ########################################### |
| 17:00 | 85 | 11.4% | 11 | ########################################################## |
| 18:00 | 88 | 11.8% | 13 | ############################################################ |
| 19:00 | 60 | 8.1% | 13 | ######################################### |
| 20:00 | 60 | 8.1% | 8 | ######################################### |
| 21:00 | 64 | 8.6% | 14 | ############################################ |
| 22:00 | 61 | 8.2% | 15 | ########################################## |
| 23:00 | 49 | 6.6% | 13 | ################################# |

Total: 743 messages and 159 commits with exact times. The six quietest hours for messages are 07, 08, 09, 10, 11, 12 UTC (8 messages, 1.1% of the total).

Quietest continuous six-hour window, messages and commits together: 07:00 to 13:00 UTC with 9 of 902 events (1.0%).

That window in local time: US Pacific (UTC-8) 23:00 to 05:00; US Eastern (UTC-5) 02:00 to 08:00; UK (UTC+0) 07:00 to 13:00; Central Europe (UTC+1) 08:00 to 14:00; Japan (UTC+9) 16:00 to 22:00; Sydney (UTC+10) 17:00 to 23:00.

Daylight saving shifts local clocks by an hour for part of the year, so treat the local conversions as plus or minus one hour.

### Winter against summer

If he lived somewhere with daylight saving time, his day should start one hour earlier in UTC during summer. Winter here means dates when both the US and Europe were on standard time, summer when both were on daylight time; the weeks in between are left out.

| Hour (UTC) | Winter events | Winter share | Summer events | Summer share |
|---|---|---|---|---|
| 00:00 | 19 | 6.0% | 30 | 5.5% |
| 01:00 | 17 | 5.4% | 22 | 4.0% |
| 02:00 | 11 | 3.5% | 19 | 3.5% |
| 03:00 | 7 | 2.2% | 11 | 2.0% |
| 04:00 | 10 | 3.2% | 7 | 1.3% |
| 05:00 | 14 | 4.4% | 2 | 0.4% |
| 06:00 | 9 | 2.8% | 2 | 0.4% |
| 07:00 | 2 | 0.6% | 0 | 0.0% |
| 08:00 | 0 | 0.0% | 1 | 0.2% |
| 09:00 | 2 | 0.6% | 0 | 0.0% |
| 10:00 | 0 | 0.0% | 0 | 0.0% |
| 11:00 | 1 | 0.3% | 0 | 0.0% |
| 12:00 | 0 | 0.0% | 3 | 0.5% |
| 13:00 | 2 | 0.6% | 5 | 0.9% |
| 14:00 | 2 | 0.6% | 16 | 2.9% |
| 15:00 | 10 | 3.2% | 23 | 4.2% |
| 16:00 | 29 | 9.1% | 50 | 9.2% |
| 17:00 | 26 | 8.2% | 66 | 12.1% |
| 18:00 | 37 | 11.7% | 58 | 10.6% |
| 19:00 | 30 | 9.5% | 41 | 7.5% |
| 20:00 | 21 | 6.6% | 42 | 7.7% |
| 21:00 | 17 | 5.4% | 61 | 11.2% |
| 22:00 | 28 | 8.8% | 48 | 8.8% |
| 23:00 | 23 | 7.3% | 39 | 7.1% |

- **Winter** (317 events): quietest six hours 07:00 to 13:00 UTC (5 events). First hour after it with at least 4% of the activity: 16:00 UTC.
- **Summer** (546 events): quietest six hours 06:00 to 12:00 UTC (3 events). First hour after it with at least 4% of the activity: 15:00 UTC.

Events here are messages and commits with exact times.

## 4. Day of week (UTC date)

| Day | Messages | Share |
|---|---|---|
| Monday | 98 | 13.2% |
| Tuesday | 71 | 9.6% |
| Wednesday | 113 | 15.2% |
| Thursday | 136 | 18.3% |
| Friday | 127 | 17.1% |
| Saturday | 72 | 9.7% |
| Sunday | 126 | 17.0% |

## 5. Addresses and the clock offset in his emails

| Address | Messages | First | Last | Clock offsets seen in the Date header |
|---|---|---|---|---|
| `satoshi@anonymousspeech.com` | 3 | 2008-08-20 | 2008-08-22 | not recorded |
| `satoshi@vistomail.com` | 63 | 2008-10-31 | 2009-03-04 | `+0800` x30 |
| `satoshin@gmx.com` | 189 | 2009-01-30 | 2011-04-26 | `+0000` x103, `+0100` x46 |
| `satoshi@vi...` | 1 | 2009-02-22 | 2009-02-22 | not recorded |

Addresses truncated by the SourceForge archive (`satoshi@vi...`) are the vistomail address. The Adam Back exhibit shows the offset of Adam Back's own mail program, so it is not counted here.

**vistomail / anonymousspeech:** every header is `+0800`. The Received lines in the Trammell and Finney copies show the message being created on the provider's own server (`server123`, mailer "Chilkat Software Inc"), so `+0800` is the provider's server clock, not his computer.

**GMX:** 149 emails carry a Date header written by his own mail program. The offset is `+0000` or `+0100` and nothing else. Switch points:

| Offset | First email with it | Last email with it | Emails |
|---|---|---|---|
| `+0000` | 2009-02-11 (#0077) | 2009-02-13 (#0082) | 5 |
| `+0100` | 2009-05-02 (#0096) | 2009-10-23 (#0118) | 18 |
| `+0000` | 2009-10-26 (#0120) | 2010-03-06 (#0293) | 87 |
| `+0100` | 2010-05-16 (#0302) | 2010-10-04 (#0719) | 28 |
| `+0000` | 2010-12-01 (#0758) | 2011-02-22 (#0796) | 11 |

For comparison, clocks in the UK, Ireland and Portugal were on `+0100` from 29 March to 25 October 2009 and from 28 March to 31 October 2010. US daylight time ran 8 March to 1 November 2009 and 14 March to 7 November 2010.

Checked against the UK calendar: 149 of 149 emails have the offset the UK calendar predicts, 0 do not.

Emails sent in the weeks when UK and US clocks disagree (these tell the two calendars apart):

- #0120, 2009-10-26 17:50 UTC, offset `+0000`
- #0121, 2009-10-27 04:45 UTC, offset `+0000`
- #0122, 2009-10-29 02:05 UTC, offset `+0000`
- #0123, 2009-10-29 06:38 UTC, offset `+0000`
- #0124, 2009-10-30 01:05 UTC, offset `+0000`
- #0125, 2009-10-31 20:09 UTC, offset `+0000`

**Message-IDs on GMX emails** (public list copies only): `4993519E.8080300@gmx.com` (#0077), `49947204.1090202@gmx.com` (#0078), `4994DB78.5080602@gmx.com` (#0079), `4995BC19.80801@gmx.com` (#0081), `4995BFD5.5080007@gmx.com` (#0082). The first block is the send time as a hexadecimal Unix timestamp, the pattern Mozilla mail programs (Thunderbird, SeaMonkey) generate. This is a format match, not proof of the program.

## 6. Spelling: British against American forms

| British form | Count | American form | Count |
|---|---|---|---|
| colour | 4 | color | 4 |
| favour | 4 | favor | 0 |
| neighbour | 5 | neighbor | 0 |
| labour | 1 | labor | 0 |
| optimis | 14 | optimiz | 14 |
| realis | 1 | realiz | 6 |
| organis | 0 | organiz | 1 |
| recognis | 0 | recogniz | 1 |
| formalis | 1 | formaliz | 0 |
| minimis | 0 | minimiz | 23 |
| maximis | 0 | maximiz | 2 |
| initialis | 0 | initializ | 3 |
| serialis | 1 | serializ | 9 |
| synchronis | 2 | synchroniz | 0 |
| analys | 2 | analyz | 0 |
| cancell | 2 | cancel | 5 |
| labell | 7 | label | 25 |
| centre | 0 | center | 1 |
| defence | 2 | defense | 0 |
| licence | 0 | license | 9 |
| cheque | 2 | check | 103 |
| grey | 3 | gray | 0 |
| programme | 0 | program | 44 |
| maths | 2 | math | 0 |
| whilst | 0 | while | 70 |
| amongst | 0 | among | 1 |
| learnt | 0 | learned | 1 |
| got | 45 | gotten | 4 |
| catalogue | 0 | catalog | 6 |
| dialogue | 0 | dialog | 20 |
| judgement | 0 | judgment | 3 |
| sceptic | 1 | skeptic | 0 |

Stems are matched at the start of a word ("optimis" counts optimise, optimised, optimisation). "got / gotten", "while / whilst" and "check / cheque" are shown for reference only since the first form is normal in both dialects.

**Words and phrases with a regional or personal flavour:**

| Word | Count | Example (message) |
|---|---|---|
| bloody | 1 | "...scription for this thing for general audiences is bloody hard. There's nothing to relate it to...." (#0375) |
| rubbish | 1 | "...ing for themes is futile, there are thousands of rubbish themes. It turns out the solution is to look at..." (#0148) |
| cell phone | 1 | "...ke you describe, where it's similar to using your cell phone without really having to think about the per minu..." (#0094) |
| euros | 3 | "...s become small. For example, if 0.001 is worth 1 Euro, then it might be easier to change where the deci..." (#0088) |
| cents | 20 | "...s: let the output value from any transaction be 1 cent less than the input value. Either the client sof..." (#0012) |
| gotta | 2 | "...rd. I still have more testing to do. I guess we gotta test Windows 7 now. mmalmi@cc.hut.fi wrote:..." (#0117) |
| neat | 3 | "...Neat chart. Difficulty just increased by 4 times, so ..." (#0440) |
| clever | 2 | "...the real world value of things. If there was some clever way, or if we wanted to trust someone to actively..." (#0084) |
| sweet | 2 | "... Sweet, I was looking for a group like that on Usenet at..." (#0042) |
| hmm | 1 | "...re of a mystery. The code is completely 32-bit. Hmm, I think the 8 extra registers added by x86-64 mu..." (#0354) |

## 7. Spaces after a sentence

| Channel | Sentence ends followed by two spaces | by one space | Share with two |
|---|---|---|---|
| Emails from vistomail | 330 | 9 | 97.3% |
| Other emails | 14 | 7 | 66.7% |
| Emails from GMX | 925 | 31 | 96.8% |
| P2P Foundation posts | 0 | 32 | 0.0% |
| BitcoinTalk posts | 1346 | 22 | 98.4% |
| **All** | 2615 | 101 | 96.3% |

Only sentence ends inside a line are counted (lowercase letter, punctuation, spaces, capital letter). Two rows say nothing about his typing: the P2P Foundation site collapses repeated spaces, and "Other emails" are copies retyped or pasted by the recipients (Adam Back exhibit, Wei Dai, Jon Matonis, Laszlo Hanyecz, Gavin Andresen).

## 8. How he signed

| Where | Sign-off | Messages |
|---|---|---|
| email | (no name at the end) | 216 |
| email | Satoshi | 31 |
| email | Satoshi Nakamoto | 12 |
| forum | (no name at the end) | 541 |
| forum | Satoshi Nakamoto | 1 |

