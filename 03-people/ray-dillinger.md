# Ray Dillinger (Bear, Cryddit)

- **Who:** American programmer and cryptography mailing list member who signs as "Bear" and posts on the Bitcoin forum as "Cryddit". He reviewed part of the pre-release Bitcoin code in November 2008.
- **Contact with Satoshi:** Cryptography mailing list (public) and private email. First contact: Dillinger posted on 6 November 2008 and Satoshi answered him on 8 November 2008. Further public replies from Satoshi on 15 November 2008 (two). Private, off-list discussion and a code review followed in November 2008; the source archive he received is dated 16 November 2008. Last dated contact: November 2008. Dillinger says he stepped aside a few weeks later, around the January 2009 launch. Public messages: 3 from Dillinger, 3 replies from Satoshi. Private messages: number unknown, one published.
- **Published correspondence:**
  - Public thread: https://satoshi.nakamotoinstitute.org/emails/cryptography/threads/1/
  - Pre-release source files (main.h, main.cpp, node.h, node.cpp), posted by Dillinger himself on the Bitcoin forum on 23 December 2013: https://bitcointalk.org/index.php?topic=382374.0 . In the same thread another user posted the text of Satoshi's covering email, stating that "Cryddit forwarded the email and original file attached".
  - Authenticity: not tested in court as far as I could confirm. The 19 November 2008 email from Hal Finney published by CoinDesk in 2020 is copied to Dillinger, which independently supports that he was on the source files thread (https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle/, header read from local copy of the image).
- **Last message received from Satoshi:** Last public reply, 15 November 2008 (18:02 UTC), which begins "Right, it's ECC digital signatures. A new key pair is used for every transaction." (https://satoshi.nakamotoinstitute.org/emails/cryptography/threads/1/). The one private email published, undated in the forum copy and sent with the November 2008 source files, reads: "Rather than you guys trying to guess and fill in the blanks and reinvent the wheel, here's the core source files attached (bitcoin_src1.rar) so you can see how I'm implementing it. main.h and main.cpp are the bitcoin system node.h and node.cpp are the peer network communications infrastructure Satoshi" (https://bitcointalk.org/index.php?topic=382374.0, line breaks removed).

## What they said about Satoshi

| Date | Quote (verbatim, in quotation marks) | Source URL |
|---|---|---|
| 2008-11-06 | "I think the real issue with this system is the market for bitcoins." | https://satoshi.nakamotoinstitute.org/emails/cryptography/threads/1/ |
| 2013-12-23 | "I was on the Metzdowd cryptography list at that time. Satoshi posted asking for professional crypto geeks to review his project. Hal Finney and I were two of those who answered, and he sent the archive to several of us." | https://bitcointalk.org/index.php?topic=382374.0 |
| 2013-12-23 | "The source itself refers to several header files that weren't in the source archive I received. This is the stuff, I guess, that Satoshi felt that he needed pros to review." | https://bitcointalk.org/index.php?topic=382374.0 |
| 2015-02-07 | "I'm the guy who went over the blockchain stuff in Satoshi's first cut of the bitcoin code. Satoshi didn't have a 1MB limit in it. The limit was originally Hal Finney's idea. Both Satoshi and I objected that it wouldn't scale at 1MB. Hal was concerned about a potential DoS attack though, and after discussion, Satoshi agreed. The 1MB limit was there by the time Bitcoin launched. But all 3 of us agreed that 1MB had to be temporary because it would never scale." | https://bitcointalk.org/index.php?topic=946236.msg10388435 |
| 2017-09-20 | "In November of 2008, I did a code review and security audit for the block chain portion of the Bitcoin source code. The late Hal Finney did code review and audit for the scripting language, and we both looked at the accounting code. Satoshi Nakamoto, the pseudonymous architect and author of the code, alternated between answering questions and asking them." | https://www.linkedin.com/pulse/id-known-what-we-were-starting-ray-dillinger |
| 2017-09-20 | "And the Trustless nature of Bitcoin was the main thing that convinced me Satoshi wasn't scamming. He built a highway with no toll bridge." | https://www.linkedin.com/pulse/id-known-what-we-were-starting-ray-dillinger |
| 2017-09-20 | "He wasn't trying to line his own pockets at the expense of others. In fact I don't think I've ever encountered someone so completely uninterested in personal wealth." | https://www.linkedin.com/pulse/id-known-what-we-were-starting-ray-dillinger |
| 2017-09-20 | "I'm glad to have had the chance to work with him and Hal on what became a very significant project." | https://www.linkedin.com/pulse/id-known-what-we-were-starting-ray-dillinger |
| 2018-10-01 (interview by Tim Swanson) | "Anyway, Satoshi and I talked offlist about the problems, and possible solutions, and use of proof chains for digital cash, and my old protocol, and several previous types of digital cash, and finally he sent me the proof chain code for review." | https://www.ofnumbers.com/2018/10/01/interview-with-ray-dillinger/ |
| 2018-10-01 (interview by Tim Swanson) | "It was when we started talking about floating-point types in accounting code that I learned Hal was involved in the effort." | https://www.ofnumbers.com/2018/10/01/interview-with-ray-dillinger/ |

## Details about Satoshi that come only from this person

- Satoshi split the pre-release review. Dillinger says he had the block chain code, Finney had the scripting language, and both looked at the accounting code (LinkedIn essay, 2017, https://www.linkedin.com/pulse/id-known-what-we-were-starting-ray-dillinger).
- Dillinger's two critiques at the time were the risk of an early takeover while the network was small, and scale and bandwidth. He writes: "Satoshi hashed like crazy at the beginning, and that didn't happen." (same URL)
- The genesis block in the November 2008 code has a different hash from the one in the released software, and there was no script.cpp in the archive he received (Dillinger, 23 December 2013, https://bitcointalk.org/index.php?topic=382374.0).
- Dillinger says he first replied on the list before reading the paper, to see how Satoshi would respond, because he assumed a scam: "I made my first couple of replies without even having read it yet" (2018 interview, https://www.ofnumbers.com/2018/10/01/interview-with-ray-dillinger/).
- He says he did not understand at first that every transaction was meant to go to every node "until Satoshi explicitly told me yes, that really was what he meant." (same URL)
- He describes Satoshi bringing Finney into a three-way discussion about numeric types in the accounting code and about how divisible a bitcoin should be (same URL).

## Notes

- The LinkedIn essay "If I'd Known What We Were Starting" is dated 20 September 2017 on the page, not 2018.
- Disputed: the 2015 statement that the 1 MB limit "was there by the time Bitcoin launched". UNVERIFIED (from memory / secondary): the public code history shows the 1 MB block size limit being added in 2010, which conflicts with this recollection. I did not open a primary source for the code history in this session.
- Unverified recollection: in the 2018 interview Dillinger describes the accounting code as using floating-point types. This is his memory ten years on. I did not check it against the November 2008 source.
- Dillinger has not published the private email thread itself, only the source files and (through another forum user) one covering note.
- No email address or private detail of Dillinger is reproduced here.
