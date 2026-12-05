# 04-artifacts: index

Technical artifacts left by Satoshi Nakamoto, one file each. Compiled 2026-12-05. Every value is either followed by a URL that was opened during compilation or marked "measured" from a local primary file under `raw/`. Items that could not be checked are listed at the bottom of each file under "Unverified".

| File | What it covers |
|------|----------------|
| [whitepaper.md](whitepaper.md) | The three known versions of the paper (August 2008 private draft, October 2008, March 2009), with self-measured PDF metadata, hashes, fonts and a diff of the two surviving files. |
| [genesis-block.md](genesis-block.md) | Block 0: hash, timestamp, the embedded Times headline, the unspendable 50 BTC, the gap before block 1, block 9 and the first transaction, and the earlier test genesis block in the November 2008 source. |
| [bitcoin-v0.1-release.md](bitcoin-v0.1-release.md) | The January 2009 release: announcement, release notes, file hashes and provenance, archive and executable internals, build environment, coding habits, the unfinished marketplace and poker code. |
| [pgp-key.md](pgp-key.md) | The PGP public key: IDs, fingerprints, creation time, algorithms, where it was published, and the finding that no signed message is known. |
| [onchain-transfers-with-bohm.md](onchain-transfers-with-bohm.md) | The February 2009 test transfers with Nicholas Bohm, matched between his emails and the block chain: three blocks and two addresses that were certainly his, two unspent leftovers, and a test of the Patoshi list against them. |
| [network-traces.md](network-traces.md) | Email header evidence (server zone, mail software, UTC offsets), the January 2009 debug log and the Los Angeles area IP address attributed to Satoshi's node, with a reliability rating for each trace. |

Related files in `02-facts/`: `identifiers.md` (every name, account, address and key), `known-details.md` (documented facts about the person, by topic), `timeline.md` (dated events).

## Local primary files used

Read-only sources under `raw/lugaxker-nakamoto-archive/src/` and `raw/nakamoto-institute/` (provided by the archive coordinator), plus three small sets I downloaded myself into `raw/artifacts/`:

| Path | Origin | SHA-256 |
|------|--------|---------|
| `raw/artifacts/whitepaper/bitcoin.org-bitcoin.pdf` | https://bitcoin.org/bitcoin.pdf | `b1674191a88ec5cdd733e4240a81803105dc412d6c6708d53ab94fc248f4f553` |
| `raw/artifacts/pgp/satoshinakamoto.asc` | https://bitcoin.org/satoshinakamoto.asc | `f918c6368fe1ba8ceaa9d15c73fb601c68eb3fc542979d04eb34fd5f3b0502e3` |
| `raw/artifacts/mail/metzdowd-cryptography-2008-October.txt.gz` | https://www.metzdowd.com/pipermail/cryptography/2008-October.txt.gz | `ab267d8c443f322da659c3e7136c25132dd3b3cc67a2b04e80c1470a1217f80e` |
| `raw/artifacts/mail/metzdowd-cryptography-2008-November.txt.gz` | https://www.metzdowd.com/pipermail/cryptography/2008-November.txt.gz | `58a34a35ff92193e52d742c16071af4f4e851220049253b7486730f32ffd6aa5` |
| `raw/artifacts/mail/metzdowd-cryptography-2009-January.txt.gz` | https://www.metzdowd.com/pipermail/cryptography/2009-January.txt.gz | `b3df12be0b0df86050a894ed08e40a20fd9be2f2a101334ce633dbefd98ca310` |

These five downloads are byte-identical to the corresponding files in `raw/lugaxker-nakamoto-archive/src/`, which confirms those local copies against the live origin as of today.

Note on the lugaxker copies: the binary files there match the SHA-256 values in that archive's README. Several text and HTML files (`bitcoin-list-archive.txt`, `mmalmi-satoshi.html`, `nakamoto-dai-emails.txt`, `thread1.html` to `thread5.html`, the three `email-to-*.txt` files) do not match the README hashes, most likely because line endings were converted when the files were copied to this machine. Their content read normally; for the Malmi emails I also compared the header data against the live page and got identical results.

## Method notes

- PDF metadata: PyMuPDF plus a raw byte search for the Info dictionary.
- PGP: GnuPG 2.4.8 `--show-keys` and `--list-packets` in a temporary keyring.
- RAR: my own parser for RAR 3.x block headers (names, sizes, CRC-32, times). The archives were not unpacked from RAR; file contents were read from the matching `.tgz`.
- Executables: PE header fields only. Nothing was run.
- Chain data: Blockstream explorer API, read today at block height 978,896.
- Counting scripts (hours, spellings, offsets) were run over the Nakamoto Institute JSON files and the Malmi page; they are throwaway scripts kept outside the archive.
