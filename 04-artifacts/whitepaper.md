# Artifact: the Bitcoin paper (all known versions)

Compiled 2026-12-05. "Measured" means I read the value from the named local file in this session, with PyMuPDF and a raw byte search of the PDF. Nothing here is quoted from a secondary description unless a URL follows it.

## Summary table

| # | Version | Title | Contact line in paper | Public copy exists? | Where hosted |
|---|---------|-------|-----------------------|---------------------|--------------|
| 1 | Pre-release draft, August 2008 | "Electronic Cash Without a Trusted Third Party" | signed satoshi@anonymousspeech.com in the cover emails | No. Only the title and abstract survive, quoted in the cover emails | Was at `http://www.upload.ae/file/6157/ecash-pdf.html` (dead file host, not archived) |
| 2 | October 2008 version | "Bitcoin: A Peer-to-Peer Electronic Cash System" | satoshi@vistomail.com, www.bitcoin.org | Yes | https://gwern.net/doc/bitcoin/2008-10-03-nakamoto-bitcoindraft.pdf (rehost, path as given on the gwern page). Local copy: `raw/lugaxker-nakamoto-archive/src/bitcoin-20081003.pdf` |
| 3 | March 2009 version (current) | "Bitcoin: A Peer-to-Peer Electronic Cash System" | satoshin@gmx.com, www.bitcoin.org | Yes | https://bitcoin.org/bitcoin.pdf and https://cdn.nakamotoinstitute.org/docs/bitcoin.pdf. Local copies: `raw/lugaxker-nakamoto-archive/src/bitcoin.pdf` and my own download `raw/artifacts/whitepaper/bitcoin.org-bitcoin.pdf` |

## 1. Pre-release draft (August 2008)

- Satoshi sent a download link for a "pre-release draft" to Adam Back on Wed 20 Aug 2008 (18:30:39 UTC+01:00 in the exhibit, which is 17:30:39 UTC) and to Wei Dai on Fri 22 Aug 2008. Both emails give the same link, `http://www.upload.ae/file/6157/ecash-pdf.html`, the same title "Electronic Cash Without a Trusted Third Party" and the same abstract. Source: measured from `raw/lugaxker-nakamoto-archive/src/adam-back-exhibit-ab1.pdf` (court exhibit from COPA v Wright) and `raw/lugaxker-nakamoto-archive/src/nakamoto-dai-emails.txt`; Wei Dai emails also at https://gwern.net/doc/bitcoin/2008-nakamoto
- The name "Bitcoin" does not appear in the title or abstract of this draft. Source: same files.
- The file name was probably `ecash.pdf`: the link ends in `ecash-pdf.html`, which is the pattern that file host generated from the uploaded file name. This is gwern's inference, not a measured fact. Source: https://gwern.net/doc/bitcoin/2008-nakamoto
- The file itself is not known to survive. gwern reports that the file host page and PDF are not in the Internet Archive and that searches found no mirror. Source: https://gwern.net/doc/bitcoin/2008-nakamoto
- Wording differences that can be measured from the quoted abstract: the August abstract says "Digital signatures **offer** part of the solution"; the October PDF says "Digital signatures **provide** part of the solution". The rest of the August abstract matches the October PDF abstract. Source: measured by comparing `nakamoto-dai-emails.txt` with `bitcoin-20081003.pdf`.
- In the August email to Wei Dai the b-money citation was still "(2006?)". In the October PDF the reference list has the corrected year 1998. Source: `nakamoto-dai-emails.txt`; https://gwern.net/doc/bitcoin/2008-nakamoto

## 2. October 2008 version

File: `raw/lugaxker-nakamoto-archive/src/bitcoin-20081003.pdf`

| Property | Value (all measured from the file) |
|----------|------------------------------------|
| Size | 183,697 bytes |
| SHA-256 | `427c63b364c6db914cf23072a09ffd53ee078397b7c6ab2d604e12865a982faa` |
| SHA-1 | `22718d4694e51a78a70899cda24ec321869f9a43` |
| PDF version | 1.4 |
| /CreationDate | `D:20081003134958-07'00'` = 3 October 2008, 13:49:58 local, UTC offset minus 7 hours (20:49:58 UTC) |
| /ModDate | absent |
| /Creator | `Writer` |
| /Producer | `OpenOffice.org 2.4` |
| /Title, /Author, /Subject, /Keywords | all absent |
| XMP metadata packet | none |
| Trailer /ID | `BBD1C86BA0031ECDEFBD1FEDE45329B2` (both halves identical) |
| Incremental saves | none (one `%%EOF`) |
| Pages | 8 |
| Page size | 612 x 792 pt (US Letter, not A4) |
| Embedded fonts (TrueType subsets) | CenturySchoolbook-Bold, TimesNewRomanPSMT, TimesNewRomanPS-BoldMT, TimesNewRomanPS-ItalicMT, ArialMT, CourierNewPSMT, OpenSymbol |
| First lines of page 1 | "Bitcoin: A Peer-to-Peer Electronic Cash System / Satoshi Nakamoto / satoshi@vistomail.com / www.bitcoin.org" |

Provenance of this file:

- On 25 January 2015 a cryptography list member posted the SHA-256 of an old copy he held: `427c63b364c6db914cf23072a09ffd53ee078397b7c6ab2d604e12865a982faa bitcoin.pdf`. That hash equals the hash I measured. Source: https://www.metzdowd.com/pipermail/cryptography/2015-January/024453.html
- gwern describes how that hash led to a matching file and rehosts it. Source: https://gwern.net/doc/bitcoin/2008-nakamoto
- The abstract in this PDF is word for word the abstract Satoshi pasted into his announcement email of 31 October 2008 ("without the burdens of going through a financial institution", "a trusted party", "As long as honest nodes control the most CPU power on the network", "Messages are broadcasted"). So this file is consistent with being the paper that was at `http://www.bitcoin.org/bitcoin.pdf` on announcement day. Source: measured by comparing the PDF with `raw/lugaxker-nakamoto-archive/src/cryptography-mailing-list-2008-October.txt.gz` (same file as https://www.metzdowd.com/pipermail/cryptography/2008-October.txt.gz, SHA-256 `ab267d8c...` on both); announcement page https://www.metzdowd.com/pipermail/cryptography/2008-October/014810.html

## 3. March 2009 version (the one on bitcoin.org today)

File: `raw/lugaxker-nakamoto-archive/src/bitcoin.pdf`. I also downloaded https://bitcoin.org/bitcoin.pdf myself today into `raw/artifacts/whitepaper/bitcoin.org-bitcoin.pdf`; the two files have the same SHA-256.

| Property | Value (all measured from the file) |
|----------|------------------------------------|
| Size | 184,292 bytes |
| SHA-256 | `b1674191a88ec5cdd733e4240a81803105dc412d6c6708d53ab94fc248f4f553` |
| SHA-1 | `8de2fdb04edce612738eb51e14ecc426381f8ed8` |
| PDF version | 1.4 |
| /CreationDate | `D:20090324113315-06'00'` = 24 March 2009, 11:33:15 local, UTC offset minus 6 hours (17:33:15 UTC) |
| /ModDate | absent |
| /Creator | `Writer` |
| /Producer | `OpenOffice.org 2.4` |
| /Title, /Author, /Subject, /Keywords | all absent |
| XMP metadata packet | none |
| Trailer /ID | `CA1B0A44BD542453BEF918FFCD46DC04` (both halves identical) |
| Pages | 9 |
| Page size | 612 x 792 pt (US Letter) |
| Embedded fonts | same seven subsets as the October file |
| First lines of page 1 | "Bitcoin: A Peer-to-Peer Electronic Cash System / Satoshi Nakamoto / satoshin@gmx.com / www.bitcoin.org" |

## What changed between October 2008 and March 2009

Measured with a word-level diff of the extracted text of the two PDFs (30 change blocks, similarity ratio 0.94; most blocks are figures and page numbers moving because the document grew from 8 to 9 pages). The real text changes:

1. Email address: `satoshi@vistomail.com` became `satoshin@gmx.com`.
2. Abstract: "without **the burdens of** going through a financial institution" lost the words "the burdens of".
3. Abstract: "a trusted party" became "a trusted **third** party".
4. Abstract: "As long as honest nodes control the most CPU power on the network, they can generate the longest chain and outpace any attackers" became "As long as a majority of CPU power is controlled by nodes that are not cooperating to attack the network, they'll generate the longest chain and outpace attackers".
5. "broadcasted" became "broadcast" (twice).
6. Section 6 (Incentive) gained the text beginning "The incentive can also be funded with transaction fees. If the output value of a transaction is less than its input value, the difference is a transaction fee that...".
7. Section 8: "themselves and are only vulnerable to reversal," became "themselves,"; "reported" became "alerted".

## Timezone note on the two creation dates

- The two PDFs record different UTC offsets: minus 7 hours on 3 October 2008 and minus 6 hours on 24 March 2009. Both dates fall inside United States daylight saving time (2008 DST ended 2 November; 2009 DST began 8 March), so no single US zone gives minus 7 on the first date and minus 6 on the second. Minus 7 in early October matches US Pacific daylight time or a no-DST Mountain zone. Minus 6 in late March matches US Mountain daylight time or a no-DST Central zone. Measured values; the interpretation is mine. gwern notes the same difference ("interestingly, the timezone differs: -7 vs -6"): https://gwern.net/doc/bitcoin/2008-nakamoto
- OpenOffice writes the offset of the computer that exported the PDF. It says what that computer's clock setting was. It does not prove where the author was, and it conflicts with other clock evidence (see `network-traces.md` and `02-facts/known-details.md`). The Chain Bulletin article lists possible explanations (virtual machines, deliberate clock settings, someone else producing the PDF): https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know

## Other measured details of the text

- Spelling in both PDFs: "favour" appears once (British form); "characterized" and "realize" appear once each (z forms). "colour", "behaviour", "analyse" do not appear. Measured.
- Sentence spacing: in the extracted text of each PDF, 85 sentence breaks have two or more spaces after the full stop and 17 have one. Line wrapping in PDF text extraction hides some breaks, so read this as "mostly double spaced". Measured.
- Reference list: 8 references in both versions. Measured.

## An observation about an intermediate text

The copy of the bitcoin.org front page captured by the Internet Archive on 3 March 2009 already shows the revised abstract wording (items 2 to 5 above), three weeks before the creation date of the current PDF. Either an intermediate PDF existed between October 2008 and 24 March 2009, or the web page text was revised first. Source: measured from `raw/lugaxker-nakamoto-archive/src/bitcoin-org-20090303.tgz` (index.html inside it); the archive README gives its origin as https://web.archive.org/web/20090303195936/http://bitcoin.org/ which I did not open myself.

## Unverified

- A separate "November 2008" PDF said to have been uploaded to SourceForge is mentioned in coverage of the COPA v Wright case (seen only in search result summaries). I did not open a primary source for it and have no file.
- The exact file name `ecash.pdf` for the August draft is an inference from the link.
- Whether the October 3 file is byte-identical to what was served at bitcoin.org on 31 October 2008. The text matches the announcement email; the bytes cannot be checked because no 2008 capture of the PDF exists (gwern says the earliest Internet Archive capture of the PDF is the later version).
- I did not download the gwern rehost separately; the local file's hash matches the hash posted on the cryptography list in 2015, which is the stronger check.
- Font foundry and exact font versions were not examined beyond the subset names.
