# Artifact: Satoshi Nakamoto's PGP public key

Compiled 2026-12-05. Key details were measured with GnuPG 2.4.8 (`gpg --show-keys` and `gpg --list-packets`, in a throwaway keyring) from three copies of the key file that turned out to be byte-identical:

- `raw/artifacts/pgp/satoshinakamoto.asc`, downloaded by me today from https://bitcoin.org/satoshinakamoto.asc
- `raw/lugaxker-nakamoto-archive/src/Satoshi_Nakamoto.asc`
- `raw/nakamoto-institute/satoshinakamoto.asc`

All three: 1,714 bytes, SHA-256 `f918c6368fe1ba8ceaa9d15c73fb601c68eb3fc542979d04eb34fd5f3b0502e3`.

## Key details (measured)

| Field | Value |
|-------|-------|
| User ID | `Satoshi Nakamoto <satoshin@gmx.com>` (the only user ID) |
| Primary key | DSA, 1024 bit, OpenPGP version 4 |
| Primary key ID (long) | `18C09E865EC948A1` (short: `5EC948A1`) |
| Primary fingerprint | `DE4E FCA3 E1AB 9E41 CE96  CECB 18C0 9E86 5EC9 48A1` |
| Primary key usage | sign and certify (key flags 0x03) |
| Subkey | ElGamal, 2048 bit, encrypt only (key flags 0x0C) |
| Subkey ID (long) | `CF1857E6D6AAA69F` |
| Subkey fingerprint | `EA4E 9C90 7F72 21B0 B37D  0940 CF18 57E6 D6AA A69F` |
| Created (key, subkey and both self-signatures) | Unix time 1225390759 = 2008-10-30 18:19:19 UTC |
| Expiry | none |
| Self-signature | class 0x13, DSA with SHA-1 |
| Preferred ciphers | 9 8 7 3 2 = AES-256, AES-192, AES-128, CAST5, 3DES |
| Preferred hashes | 2 8 3 = SHA-1, SHA-256, RIPEMD-160 |
| Preferred compression | 2 3 1 = ZLIB, BZIP2, ZIP |
| Features | 0x01 (modification detection) |
| Key server preferences | 0x80 (no-modify) |
| Other signatures on the key | none. No third party certifications, no revocation, no extra user IDs in the file |
| Armor header | `Version: GnuPG v1.4.7 (MingW32)` |

What the measured values tell us:

- The key was generated on 30 October 2008 at 18:19:19 UTC, about 24 hours before the paper was announced on the cryptography list (31 October 2008 18:10:00 UTC; see `02-facts/timeline.md`).
- The armor header shows it was exported with the Windows (MinGW) build of GnuPG 1.4.7. This fits the other Windows evidence (see `bitcoin-v0.1-release.md`).
- The user ID carries the gmx.com address, although at that time every public message came from the vistomail.com address. So the gmx account existed by 30 October 2008. The first public email from the gmx address that I can date is 11 February 2009 (see `02-facts/identifiers.md`).
- DSA-1024 with an ElGamal-2048 subkey and the preference lists above are what GnuPG 1.4.x produced by default at the time. I am stating that from general knowledge of GnuPG, not from a source opened today; see Unverified.

## Where it was published

- On bitcoin.org from the start. The front page of bitcoin.org as captured on 3 March 2009 ends with "Satoshi Nakamoto" and a link labelled "PGP key" pointing to `http://bitcoin.org/Satoshi_Nakamoto.asc`. Source: measured from `raw/lugaxker-nakamoto-archive/src/bitcoin-org-20090303.tgz`.
- Satoshi pointed to it once on the forum, on 25 July 2010 (22:06:57), in a thread titled "md5?": "For future reference, here's my public key. It's the same one that's been there since the bitcoin.org site first went up in 2008. Grab it now in case you need it later." with the link `http://www.bitcoin.org/Satoshi_Nakamoto.asc`. Source: https://bitcointalk.org/index.php?topic=458.msg5772
- Still served today at https://bitcoin.org/satoshinakamoto.asc (downloaded, hash above).
- The Bitcoin Wiki links a copy at `http://bitcointalk.org/Satoshi_Nakamoto.asc`: https://en.bitcoin.it/wiki/Satoshi_Nakamoto

## Every known use

**Signatures: none known.**

- I searched every message attributed to Satoshi in the local corpus for a PGP block ("BEGIN PGP SIGNED MESSAGE" or "BEGIN PGP SIGNATURE"): 543 forum posts and 39 mailing list emails (`raw/nakamoto-institute/forum_posts.json`, `emails.json`), the 144 emails to Martti Malmi (`mmalmi-satoshi.html`), the Mike Hearn threads (`thread1.html` to `thread5.html`) and the 10 raw emails to Dustin Trammell (`Satoshi_Nakamoto.zip`). Result: zero. Measured.
- The Bitcoin Wiki describes it as "his (never used) PGP key": https://en.bitcoin.it/wiki/Satoshi_Nakamoto
- The BitcoinTalk administrator wrote in September 2014 that he had received emails from the gmx address in 2010 and that Satoshi had never signed them, and advised: "Don't trust any email sent from satoshin@gmx.com unless it is signed by Satoshi." Source: https://bitcointalk.org/index.php?topic=775174.0
- Software releases were not signed with it either. The 0.1 archives carry no signature file (measured from the RAR listing), and I found no detached signature by this key for any release.

**Encryption to the key:** unknown. Anyone could encrypt mail to the ElGamal subkey; no such exchange has been published.

**As an identity test:** because nothing was ever signed, the key has only been used negatively. Messages that appeared after 2011 under Satoshi's accounts (see `02-facts/identifiers.md`, compromised accounts) carried no signature from this key, which is the main reason they are treated as unverified.

**Not to be confused with:** other keys carrying the name "Satoshi Nakamoto" that surfaced later. Wikipedia's reference list cites a December 2015 Motherboard article titled "Satoshi's PGP Keys Are Probably Backdated and Point to a Hoax" about keys tied to a later claimant. Source for the existence of that article: https://en.wikipedia.org/wiki/Satoshi_Nakamoto . Only the key with fingerprint `DE4E FCA3 ... 5EC9 48A1` was published by Satoshi.

## Related but separate: the alert key

Satoshi also controlled an ECDSA key used to sign network alerts. It is not a PGP key. Details are in `02-facts/identifiers.md`. In his last known email (26 April 2011) he handed that key to Gavin Andresen: "Here's the CAlert key and broadcast code in case you need it." Source: https://web.archive.org/web/20250122021749/http://gavinandresen.ninja/eleven-years-ago-today

## Unverified

- Whether the private key still exists or who holds it.
- Whether the key was ever uploaded to public key servers in 2008 to 2011 (I did not query key servers).
- That the algorithm choices and preference lists are GnuPG 1.4.7 defaults. Likely, but not checked against GnuPG 1.4.7 documentation in this session.
- Whether any private recipient holds a signed or encrypted message from Satoshi that has not been published.
- The content of the Motherboard article (not opened; only its citation on Wikipedia was seen).
