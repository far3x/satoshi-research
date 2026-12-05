# Artifact: the Bitcoin v0.1 release (January 2009)

Compiled 2026-12-05. "Measured" means read in this session from the local primary files named below. I parsed the RAR block headers and the Windows executable headers with my own script; I did not run any of the binaries.

Local files used:

| File | Size | SHA-256 (measured) |
|------|------|--------------------|
| `raw/lugaxker-nakamoto-archive/src/bitcoin-0.1.0.rar` | 2,132,686 | `8b17eb9a5707f2519defda4cdf8d14fa1b8dee630e11e6ef85ff9f5547555b56` |
| `raw/lugaxker-nakamoto-archive/src/bitcoin-0.1.0.tgz` | 2,935,983 | `ce9da46516e3042741224a7f9061e3181a5a4d17abba72b6e82922af3753d756` |
| `raw/lugaxker-nakamoto-archive/src/bitcoin-0.1.3.rar` | 2,127,418 | `3d73b1a80ce775e0cec7f9476644a6bf9b361e99567fd143807ad1d1c81b1756` |
| `raw/lugaxker-nakamoto-archive/src/bitcoin-nov08.tgz` (pre-release source, 3 files) | 21,509 | `4920c1e66d617b7caa3c964d549c76c016cc0b3e6689b485ce130f07334cb8a9` |

## Release date and announcement

- Announced on the cryptography mailing list with the subject "Bitcoin v0.1 released". Date header: `Fri, 09 Jan 2009 03:27:40 +0800`, which is 2009-01-08 19:27:40 UTC (the list archive shows it as Thu Jan 8 14:27:40 2009, US Eastern). From `satoshi@vistomail.com`. Source: measured from `cryptography-mailing-list-2009-January.txt.gz` (identical to https://www.metzdowd.com/pipermail/cryptography/2009-January.txt.gz); message page https://www.metzdowd.com/pipermail/cryptography/2009-January/014994.html
- Download link given: `http://downloads.sourceforge.net/bitcoin/bitcoin-0.1.0.rar`. Same source.
- A private note to Hal Finney the same night (Date header `Fri, 09 Jan 2009 13:21:04 +0800` = 05:21:04 UTC on 9 January) says: "the Bitcoin v0.1 release with EXE and full sourcecode is up on Sourceforge". Source: measured from `raw/lugaxker-nakamoto-archive/src/WQEY5CWEN5ASLKLCSGSL5ZNXLQ.txt` (text of an email image published by CoinDesk); article: https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/

## What the release notes say

From the announcement email (measured from the list archive):

- "Windows only for now. Open source C++ code is included."
- Install steps: unpack, "Run BITCOIN.EXE", "It automatically connects to other nodes".
- Port 8333 must be open to accept incoming connections.
- "The software is still alpha and experimental. There's no guarantee the system's state won't have to be restarted at some point if it becomes necessary".
- "I made the proof-of-work difficulty ridiculously easy to start with, so for a little while in the beginning a typical PC will be able to generate coins in just a few hours."
- "Generated coins must wait 120 blocks to mature before they can be spent."
- Two ways to pay: to an IP address (direct connection, with a comment) or to a Bitcoin address.
- "Total circulation will be 21,000,000 coins", halving every 4 years, with the schedule 10,500,000 / 5,250,000 / 2,625,000 / 1,312,500.

From `readme.txt` in the package (measured):

- Title line: "BitCoin v0.01 ALPHA" (capital C, and "0.01" rather than "0.1").
- "Copyright (c) 2009 Satoshi Nakamoto", MIT/X11 licence.
- "Operating Systems: Windows NT/2000/XP (and probably Vista). Vista hasn't been tested yet. All the libraries used are cross-platform, so there's nothing preventing future Linux and Mac builds."
- Mining is switched on with Options, Generate Coins, and "runs at idle priority".

## File names, hashes and provenance

- Hashes published in the BitcoinTalk thread where the archive resurfaced match my measurements. SHA-256, SHA-1 and MD5 for both files are in the first post. SHA-1: `ec9ed4ccbc990eceb922ff0c4d71d1ad466990dd` (rar), `35f83eaa334e0e447ceea77a7cc955a4ccdd1a1d` (tgz). MD5: `91e2dfa2af043eabbb38964cbf368500` (rar), `dca1095f053a0c2dc90b19c92bd1ec00` (tgz). Source: https://bitcointalk.org/index.php?topic=68121.0 ; the same SHA-1 values are listed at https://satoshi.nakamotoinstitute.org/code/
- Provenance: in March 2012 Hal Finney (forum user "Hal") wrote "I recently found the 0.1 source code on one of my computers", and the thread starter then reported "Hal sent me two archives of version 0.1.0 (a rar, and a tgz, both of the same source tree)". Source: https://bitcointalk.org/index.php?topic=68121.0
- No hashes were published by Satoshi at release time as far as I found. The hashes above were computed by third parties in 2012.
- The tgz was made on a Unix account named `hal`: every tar entry has `uname=hal`, `gname=hal`, uid 500, gid 500 (measured). The file contents are identical to the rar: all 48 file CRC-32 values match (measured).

### The surviving "0.1.0" archive is the 0.1.1 build

Three measured facts point the same way:

1. Satoshi's email to Hal Finney of Sat 10 Jan 2009 (6:55 PM in the published copy) says: "The attached file: bitcoin-0.1.1.rar (filesize 2,132,686) is the version where I deleted the mapAddresses.count line". The local `bitcoin-0.1.0.rar` is exactly 2,132,686 bytes. Source: measured from `raw/lugaxker-nakamoto-archive/src/finneynakamotoemails.pdf` (the Wall Street Journal's PDF of emails supplied by Finney).
2. Inside the archive, `bitcoin.exe`, `src\irc.cpp` and `src\serialize.h` carry the date 2009-01-10, two days after the public release, while all other files carry 2009-01-07.
3. The Windows header of `bitcoin.exe` records a link time of 2009-01-10 23:16:00 UTC (see below).

So the original bytes of the 8 January `bitcoin-0.1.0.rar` are not what is in circulation; what survives is the bug-fix build Satoshi sent to Finney two days later, under the 0.1.0 name. The readme inside still says v0.01.

## Archive internals (measured from the RAR headers)

- Format: RAR, solid archive, header flags 0x0008, no comment, no recovery record, headers not encrypted. Every file entry: host OS Win32, "version needed to extract" 2.9, method 0x35 (best compression). This is the profile of WinRAR 3.x on Windows.
- 48 files plus 3 directory entries; 9,291,155 bytes unpacked.
- Contents: `bitcoin.exe` (6,440,960 bytes), `libeay32.dll` (1,306,630), `mingwm10.dll` (11,673), `license.txt`, `readme.txt`, and `src\` with the C++ source, `makefile` (MinGW), `makefile.vc` (Visual C++), `uiproject.fbp` (wxFormBuilder project), an empty `src\obj\` directory and icons and bitmaps under `src\rc\`.
- **File times were deliberately normalised.** Every file is stamped either `2009-01-07 01:00:00` or `2009-01-10 01:01:00`, with zero seconds and no sub-second part. In `bitcoin-0.1.3.rar` the files changed for 0.1.2 are stamped `2009-01-11 01:02:00` and the files changed for 0.1.3 are stamped `2009-01-12 01:03:00`. The time of day encodes the version (01:00 for 0.1.0, 01:01 for 0.1.1, 01:02, 01:03) and only the date is real. This removes the true modification times of the files.
- **The three directory entries were not normalised** and keep real clock times with sub-second precision: `src\obj` 2009-01-07 15:36:26.47, `src\rc` 2009-01-07 15:37:32.67, `src` 2009-01-10 23:15:06.70. RAR stores these as local time of the packing computer with no zone. The same three values appear unchanged in the 0.1.3 archive.

## The executable (measured from PE headers, not executed)

| File | PE link timestamp (UTC) | Linker version field | Notes |
|------|-------------------------|----------------------|-------|
| `bitcoin.exe` | 2009-01-10 23:16:00 | 2.56 | 32-bit x86, GUI subsystem, symbols stripped, imports `libeay32.dll`, `mingwm10.dll`, `msvcrt.dll`, `WS2_32.DLL` and standard Windows DLLs. Contains the string "Berkeley DB 4.7.25: (May 15, 2008)" |
| `libeay32.dll` | 2008-08-28 01:23:15 | 2.56 | Contains "OpenSSL 0.9.8h 28 May 2008". Has a symbol table (12,959 symbols). Built with the same linker generation as bitcoin.exe, consistent with the readme's instructions for building OpenSSL with MinGW |
| `mingwm10.dll` | 2007-08-03 23:08:17 | 2.56 | The stock MinGW threading runtime |

- Linker version 2.56 is the value GNU binutils `ld` writes, so the release build came from the MinGW toolchain, as the readme says. (Reading of the field is mine; the readme statement is primary.)
- `libeay32.dll` gives an early dated trace: a custom OpenSSL build linked on 28 August 2008 at 01:23:15 UTC, ten days after bitcoin.org was registered.

### Clock comparison (my analysis, measured inputs)

The `src` directory entry reads 23:15:06 local time on 10 January 2009. The executable in the same archive was linked at 23:16:00 UTC on 10 January 2009. The two stamps are 54 seconds apart. If they belong to the same working session, the packing computer's local time was equal to UTC, to within a minute (that is, its Windows time zone was set to UTC plus 0, for example UK winter time).

A cross-check that does not depend on that assumption: the archive was attached to an email shown as sent Sat 10 Jan 2009 at 6:55 PM in Finney's mailbox. The other emails in the same PDF fix that mailbox's display zone as US Pacific (Satoshi's first reply is shown at 11:52 AM, and Finney's bug report reached the SourceForge list at 19:13:18 UTC; 11:52 AM Eastern would be before the report). 6:55 PM Pacific is 02:55 UTC on 11 January. A directory stamp of 23:15:06 local on 10 January therefore requires the packing computer's zone to be no further west than about UTC minus 3h40m. A computer set to any mainland US zone (minus 5 to minus 8) would have produced a stamp later than the time the email was sent.

Limits: this shows how one computer's clock was set in January 2009. Clocks and zones can be set to anything. The PE timestamp falling on an exact minute is unexplained (a 1 in 60 coincidence, or a tool rounding it). The tgz made by Finney shows his own extraction time as 2009-01-11 02:34:07 UTC, 21 minutes before the email time above, so at least one of those two clocks was off by that much. Finney's mail server clock ran about 37.5 minutes slow that week (measured from mail headers, see `network-traces.md`); if the tgz was made on that machine the corrected time is about 03:12 UTC, after the email, and the conflict disappears. Either way the argument above only needs hour-level accuracy. I did not find this comparison in the published analyses I opened, so treat it as unreviewed.

## Build environment clues

From `src/readme.txt` (measured):

- "Compilers Supported: MinGW GCC (v3.4.5), Microsoft Visual C++ 6.0 SP6".
- Dependencies with default paths at the drive root: `\wxWidgets`, `\OpenSSL`, `\DB`, `\Boost`.
- OpenSSL v0.9.8h, built with `ms\mingw32.bat` after patching to a "no-everything" configuration ("Bitcoin does not use any encryption"), using `perl Configure mingw ...`.
- Berkeley DB built with "MinGW with MSYS".
- "You may need Boost version 1.35 to build with MSVC 6.0. I couldn't get version 1.37 to compile with MSVC 6.0."

From the makefile and sources (measured):

- `makefile` links `wxmsw28` libraries (wxWidgets 2.8), `db_cxx`, `eay32`; flags `-mthreads -O0 -w`. Optimisation is off (`-O0`), matching Satoshi's 10 January email: "I'm attaching a dbg exe you can try that deletes the line of code and turns off optimization."
- `headers.h` defines `_WIN32_WINNT 0x0400` and includes `windows.h`, `winsock2.h`, `mswsock.h`, `io.h`, `process.h`. The code is Windows-only at this stage.
- `uibase.cpp` header: "C++ code generated with wxFormBuilder (version Apr 16 2008)".
- All source files use CRLF line endings, 4-space indentation, no tab characters (`main.cpp`: 0 lines with tabs).

From Satoshi's emails to Finney, 10 January 2009 (measured from `finneynakamotoemails.pdf`):

- "I've been testing on XP SP2".
- "I hate to blame the compiler, and I've never had a GCC compiler bug before, but this feels like one."
- "MSVC 6.0's runtime (MSVC60.DLL) is the last version that shipped preinstalled on Windows, which is why the continued interest in that ancient version of the compiler."
- "I can't use MSVC 6.0 for the release because its optimization of the SHA-256 routines is too slow."
- "Normally I would keep the symbols in, but they increased the size of the EXE from 6.5MB to 50MB so I just couldn't justify not stripping them."

## Source code habits (measured from the v0.1 source)

- **Hungarian notation**: `nBits`, `nTime`, `fGenerateBitcoins`, `strAppDir`, `pszTimestamp`, `vtx`, `mapBlockIndex`, `pindexBest`, `hashPrevBlock`, `bnProofOfWorkLimit`. Satoshi later wrote the rule down in `coding.txt` (added in SVN revision 189 by `s_nakamoto`, 2010-11-23 19:16:36 UTC): "Variable names begin with the type in lowercase, like nSomeVariable", with a table (n integer, d double, f flag, hash uint256, p pointer, psz pointer to null terminated string, str string, v vector, map, set, bn CBigNum). Source: measured from `raw/lugaxker-nakamoto-archive/src/bitcoin-code-r202-trunk.zip` and `sourceforge-bitcoin-code-revisions.tgz`.
- **Block style**: `coding.txt` asks for "ANSI/Allman block style", "4 space indenting, no tabs", "No extra spaces inside parenthesis", "No space after function names, one space after if, for and while". The v0.1 code already follows this.
- **Comment markers**: ordinary comments use `//`; notes to self use four or five slashes, for example `//// debug print, delete this later`, `//// issue here: it doesn't know the version`, `///// this has to go away now that posNext is gone`. Count of `//// ` lines: main.cpp 10, ui.cpp 7, market.cpp 4, db.cpp 3, net.cpp 2, main.h 1.
- **Custom macros**: `loop` (for an endless loop), `CRITICAL_BLOCK(...)`, `foreach` via Boost.
- **Spelling in code and docs**: `coding.txt` has "// Comment summarising what this section of code does" (British s form). In the r202 source "optimise" and "grey" appear once each, alongside "optimization", "organize", "behavior" and "labeled". The many "colour" hits come from the wxWidgets API name `wxColour` and say nothing about the author.
- **Unfinished marketplace**: `market.cpp` and `market.h` define `CUser`, `CReview` and `CProduct` classes for a peer-to-peer marketplace with reviews; `net.cpp` handles product broadcasts and subscriptions (`mapProducts`). Nothing in the user interface exposes it.
- **Unfinished poker client**: `uibase.cpp` contains `CPokerLobbyDialogBase` and `CPokerDialogBase` window classes (a lobby with a "New Table" button, a table window with mouse handlers); the wxFormBuilder project file mentions poker 4 times. There is no game logic.
- **IRC bootstrap**: `irc.cpp` connects to `chat.freenode.net`, joins `#bitcoin`, and announces itself with a nickname made of "u" plus the Base58Check of its IP address and port. If the node has no routable address it uses "x" plus a random number.
- **Pay to IP address**: implemented in v0.1 and described in the release notes.

## The November 2008 pre-release (for comparison)

Measured from `bitcoin-nov08.tgz` (three files: `main.cpp`, `main.h`, `node.cpp`):

- Header: "Copyright (c) 2008 Satoshi Nakamoto" with the MIT licence text inline.
- `COIN = 1000000`, `CENT = 10000` (six decimal places).
- A different genesis block with timestamp 2008-09-10 18:02:08 UTC (see `genesis-block.md`).
- Hal Finney's email of Wed 19 Nov 2008 07:20:46 -0800 has the subject "Re: Bitcoin source files attached" and is copied to two other cryptography list members, which dates the private circulation of this code. Source: measured from `raw/lugaxker-nakamoto-archive/src/QEI3NJOWY5FXJOOR7CEMNT7O3U.txt`.
- On 17 November 2008 Satoshi told the list: "I sent you the main files. (available by request at the moment, full release soon)". Source: measured from `raw/nakamoto-institute/emails.json` (item dated 2008-11-17T17:24:43Z, list URL http://www.metzdowd.com/pipermail/cryptography/2008-November/014863.html).

## Follow-up releases in the first week

Dates are SourceForge list times in UTC, measured from `raw/lugaxker-nakamoto-archive/src/bitcoin-list-archive.txt`:

- 2009-01-10 19:13:18: Hal Finney reports "Crash in bitcoin 0.1.0" on Windows XP SP3 and attaches `debug.log`.
- 2009-01-11 22:32:18: "Bitcoin v0.1.2 now available".
- 2009-01-12 20:20:47: "Bitcoin v0.1 Alpha release notes".
- 2009-01-12 22:48:23: "Bitcoin v0.1.3".
- 2009-02-04 19:46:04: "Bitcoin v0.1.5 released".

## Unverified

- The byte-exact 8 January 2009 `bitcoin-0.1.0.rar` as first uploaded to SourceForge. I have not seen it; see the section above.
- The link timestamp of the 0.1.3 executable. The 0.1.3 archive is a solid RAR and no extractor was available in this session, so I read only its headers.
- Which program set the normalised file times, and why. The pattern is measured; the motive (hiding work hours, or simply tidy versioning) is not documented anywhere I found.
- The editor or IDE Satoshi used. Nothing in the files identifies it. `makefile.vc` and the MSVC 6.0 remarks show he also built with Visual C++ 6.0, but that does not prove he edited in it.
- The origin URLs listed in the lugaxker README for these files (zorinaq.com, we.lovebitco.in) were not opened by me; I relied on the hash match with the BitcoinTalk thread and the Nakamoto Institute page.
