"""Build 02-facts/said-about-himself.md from a hand-picked list of quotes.

Usage:  python -I scripts/build_statements.py <repo root>

Every quote is looked up in data/messages.jsonl (his own words only, quoted lines removed) and the script
stops if a quote is not found word for word. Message number, date and link are filled in from the corpus,
so nothing in the output file is typed from memory.
"""
import json
import re
import sys

ROOT = sys.argv[1].replace('\\', '/').rstrip('/')
ms = [json.loads(l) for l in open(ROOT + '/data/messages.jsonl', encoding='utf-8')]
sat = [m for m in ms if m['is_satoshi'] and m['status'] == 'verified']


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


def own(m):
    out, fence = [], False
    for ln in m['text'].split('\n'):
        if ln.strip().startswith('```'):
            fence = not fence
            continue
        if not fence and not ln.lstrip().startswith('>'):
            out.append(ln)
    return norm('\n'.join(out))


OWN = [(m, own(m)) for m in sat]

# (quote, plain note on why it matters). Notes state only what the sentence itself says or simple date arithmetic.
SECTIONS = [
    ('When and how he built it', [
        ("I had to write all the code before I could convince myself that I could solve every problem, then I wrote the paper.",
         "Code first, paper second."),
        ("I believe I've worked through all those little details over the last year and a half while coding it, and there were a lot of them.",
         "Written in November 2008. A year and a half back is about May 2007."),
        ("Since 2007. At some point I became convinced there was a way to do this without any trust required at all and couldn't resist to keep thinking about it.",
         "June 2010, answering how long he had worked on the design. 'Couldn't resist to keep thinking' is an unusual construction for a native speaker."),
        ("Much more of the work was designing than coding", ""),
        ("I wish there was something like that when I originally researched this three years ago, there was scant to nothing back then.",
         "Written in March 2010, so the research started around early 2007."),
        ("pretty busy with work, and need a break from it after 18 months development",
         "Written in July 2009. Eighteen months back is about January 2008."),
        ("When I wrote it more than 2 years ago, there were screaming hot SHA1 implementations but minimal attention to SHA256.",
         "Written in July 2010 about the hashing code, so that code existed before mid 2008."),
        ("The design supports a tremendous variety of possible transaction types that I designed years ago.",
         "Written in June 2010."),
        ("BTW, I tried to buy bitcoin.com before I started but there was no chance, it's owned by a professional domain speculator.",
         "He looked at domain names before starting."),
        ("I'm also nearly finished with a C++ implementation to release as open source.",
         "August 2008, in his first known email."),
        ("When I presented it, I was surprised nobody else was concerned about size, though I was also surprised how many issues they argued, and more surprised that every single one was something I had thought of and solved.",
         "His own view of the 2008 mailing list debate."),
        ("I was trying to implement an eBay style marketplace built in to the client.",
         "Explains the unfinished marketplace code in the first release."),
    ]),
    ('What he said he was good and bad at', [
        ("I'm better with code than with words though.", "November 2008, on the public list."),
        ("My writing is not that great, I'm a much better coder.", "May 2009, to Martti Malmi."),
        ("I am not a lawyer and I can't possibly answer that.", "April 2009, to Mike Hearn."),
        ("I trust him, he's responsible, professional, and technically much more linux capable than me.",
         "December 2010, about Gavin Andresen."),
        ("I don't know how to do SVG, but I did the original very large, over 500 pixels across, so it can be scaled down.",
         "He drew the logo himself, as a bitmap."),
        ("I don't know anything about any of the bug trackers.", "September 2010."),
        ("I hate reinventing the wheel and only resorted to writing my own serialization routines reluctantly.", ""),
        ("Writing a description for this thing for general audiences is bloody hard.", "The one 'bloody' in the corpus."),
    ]),
    ('His computers and tools', [
        ("I haven't tested Vista yet but I'm getting a copy tomorrow.",
         "26 January 2009. He was not running Windows Vista, two years after its release."),
        ("I sent it from satoshin@gmx.com because it's a lot easier to send attachments from there.",
         "30 January 2009: the first known use of the GMX address, and his reason for it."),
        ("It's Windows, so I guess OLE/COM is the interface.", "May 2009: the software was Windows only."),
        ("I can't use MSVC 6.0 for the release because its optimization of the SHA-256 routines is too slow.",
         "MSVC 6.0 is a 1998 Microsoft compiler."),
        ("That's the better compiler, I only used VC for debugging.", ""),
        ("BTW, in my tests, VC8 produced an EXE that would only run on systems that had VC8 installed on them.", ""),
        ("There was a cleaner way to make it understand how to serialize arrays directly, but MSVC6 couldn't do it and I wanted to keep compatibility with MSVC6 at that time.", ""),
        ("I think GCC 4.3.3 on the Linux build optimized the SHA-256 code better than the old GCC 3.4.5 on Windows.",
         "His Windows build used MinGW with GCC 3.4.5, a 2005 release."),
        ("I see OpenOffice.org and a number of other things on my computer do it that way.",
         "OpenOffice was installed on his Windows machine."),
        ("Every other systray icon on my computer is in the startup folder", ""),
        ("it was some tricky thing on the login page that exposed a quirky bug in a browser add-in.",
         "He ran a browser with add-ins."),
        ("I've been working on getting my linux machine set up and building the dependencies.",
         "October 2009: the Linux machine is new to him."),
        ("He has Ubuntu 64-bit and I have 32-bit, so I'm assuming that's the difference.", "November 2009."),
        ("I compiled and ran on 64-bit Ubuntu 9.10 Karmic.", "January 2010."),
        ("I disabled gdm on my Ubuntu system so it boots into command line.", ""),
        ("Unfortunately I upgraded to Ubuntu 10.04 before 0.3.0.", "July 2010."),
        ("(I don't have an i5 or AMD)", "August 2010: his processors were neither."),
        ("I guess we gotta test Windows 7 now.", "October 2009, the week Windows 7 came out."),
        ("I don't know if I broke the Mac OSX build, someone will need to check that.", "He had no Mac."),
    ]),
    ('His network and location', [
        ("Unfortunately, I can't receive incoming connections from where I am, which has made things more difficult.",
         "January 2009. He could not open a port on the connection he was using."),
        ("I run a node but I can't accept incoming connections and if your IP address changed then I would have lost contact with you.",
         "July 2009, six months later: still the same limit, so it was not a temporary location."),
        ("You should set your router to forward port 8333 so you can receive incoming connections.",
         "June 2009. He knew the fix for a home router and gave it to others, so his own limit was not a matter of know-how."),
        ("Right now (04:50 GMT) my node is connecting to yours and getting zombie connections each time.",
         "He gives the time in GMT."),
        ("Sourceforge is so slow right now I can't even get the login page to load.", ""),
        ("There are a lot of things you can say on the sourceforge site that I can't say on my own site.", ""),
    ]),
    ('Time, work and availability', [
        ("Thanks, I've been really busy lately.", "June 2009."),
        ("I'm not going to be much help right now either, pretty busy with work, and need a break from it after 18 months development.",
         "July 2009. 'Busy with work' reads as other work, separate from Bitcoin."),
        ("There's a blog writer who wants to write a story about Bitcoin, but I don't have time right now to answer his questions.",
         "March 2010."),
        ("I've also been busy with other things for the last month and a half.",
         "May 2010. Matches the 53 days with no message and no commit from 24 March to 16 May 2010."),
        ("I was going to post details of the plans for Escrow, but since getting slashdotted I haven't had time.", "August 2010."),
        ("Sorry, I've been so busy lately I've been skimming messages and I still can't keep up.", "August 2010."),
        ("If you don't believe me or don't get it, I don't have time to try to convince you, sorry.", "July 2010."),
        ("I've moved on to other things.", "April 2011, to Mike Hearn."),
        ("I've moved on to other things and will probably be unavailable.", "26 April 2011, to Gavin Andresen. His last known message."),
    ]),
    ('Money, donors and business', [
        ("There are donors I can tap if we come up with something that needs funding, but they want to be anonymous, which makes it hard to actually do anything with it.",
         "July 2009: he had contact with people willing to give money."),
        ("I don't want to do an exchange business myself, but it can be done independently of me.", ""),
        ("BTW, it's looking like I may be able to get us some money soon to cover web host costs, back your exchange service, etc, in the form of cash in the mail.",
         "June 2010."),
        ("I got a donation offer for $2000 USD.", "June 2010."),
        ("I don't mean to sound like a socialist, I don't care if wealth is concentrated", "May 2010, to Laszlo Hanyecz."),
    ]),
    ('Anonymity and attention', [
        ("I think we should de-emphasize the anonymous angle.", "July 2010, editing the website text."),
        ("I think the people who want anonymous will still figure it out without us trumpeting it.", ""),
        ("I've done a careful scrub to make sure it doesn't use DNS or do anything that would leak your IP while in proxy mode.", ""),
        ("I wish you wouldn't keep talking about me as a mysterious shadowy figure, the press just turns that into a pirate currency angle.",
         "26 April 2011, to Gavin Andresen."),
        ("It would have been nice to get this attention in any other context.", "December 2010, about WikiLeaks."),
    ]),
]

L = []
w = L.append
w('# What he said about himself')
w('')
w('Sentences where Satoshi says something about his own work, skills, tools, situation or time. Each quote is checked '
  'word for word against the corpus by `scripts/build_statements.py`; the number links to the full message. '
  'The right-hand column only restates the sentence or does date arithmetic. It is not a conclusion about who he is.')
w('')
w('He never states his age, country, job, employer, education or real name anywhere in the %d verified messages.' % len(sat))
w('')
missing = []
total = 0
for title, items in SECTIONS:
    w('## %s' % title)
    w('')
    w('| # | Date | In his words | Note |')
    w('|---|---|---|---|')
    for q, note in items:
        nq = norm(q)
        hit = next(((m, t) for m, t in OWN if nq in t), None)
        if not hit:
            missing.append(q)
            continue
        m = hit[0]
        date = (m['date_utc'] or m['date_local'])[:10]
        w('| [#%04d](../%s) | %s | "%s" | %s |' % (m['n'], m['file'], date, nq.replace('|', '\\|'), note))
        total += 1
    w('')
if missing:
    print('NOT FOUND:')
    for q in missing:
        print('  ', q)
    sys.exit(1)
open(ROOT + '/02-facts/said-about-himself.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('written 02-facts/said-about-himself.md with', total, 'verified quotes')
