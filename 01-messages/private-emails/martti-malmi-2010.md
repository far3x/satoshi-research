# Private emails with Martti Malmi (sirius), 2010

63 messages by Satoshi (#0191 to #0765) plus 52 messages from the other side, kept as context. [Back to the message index](../index.md) · [All sources](../../00-sources/README.md)

Numbers are the position of each message in the full chronological list. Text is unedited; double spaces after periods are kept in the file (your viewer may collapse them).

---
<a id="c-malmi-139"></a>
### Context: Martti Malmi · 2010-01-05 01:55 UTC · Bitcoin Exchange

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 05 Jan 2010 03:55:14 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-139>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 139)`

```text
I have a prototype of the bitcoinexchange.com service up now (auth:  
bitcoin/bit). It's running on the Python-powered Django web  
application framework, which is a pleasure to work with, compared to  
php.

I'll have to do some studying for a few days now, after which I can  
return to work with the exchange service. Among other things I'll fix  
the pricing so that the price of Bitcoins grows towards infinity when  
my supply of them gets closer to zero. That way I can find the market  
rate and stay at the point where supply meets demand. I'm not yet  
completely sure what the parameters of the hyperbolic pricing curve  
should be, so that's something to think about.
```

---
<a id="c-malmi-140"></a>
### Context: Martti Malmi · 2010-02-03 09:27 UTC · Bitcoin API

- **From:** mmalmi@cc.hut.fi
- **To:** satoshin@gmx.com
- **Date as recorded:** `Wed, 03 Feb 2010 11:27:17 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-140>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 140)`

```text
Have you decided upon the inter-process calling method of the Bitcoin  
API yet? An easy solution would be the socket interface provided by  
wxWidgets: http://docs.wxwidgets.org/trunk/overview_ipc.html. The  
Bitcoin program running a wxServer could be then accessed by calling  
the bitcoin executable from the command line or by coding your own  
wxClient app.

Another option would be to just use the plain BSD sockets.

Can you send me a 64-bit Linux binary of Bitcoin if you have one? I  
tried compiling on the VPS, but it ran out of memory. Tried the 32-bit  
version (with ia32-libs) also, but it didn't find the shared libraries.
```

---
<a id="m0197"></a>
### #0197 · 2010-02-04 02:20 UTC · Exchange ideas

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 04 Feb 2010 02:20:10 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-141>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 141)`

```text
You could always exchange for Liberty Reserve.  It's an online currency 
similar to e-Bullion, Pecunix or Webmoney that allows exchanges no 
questions asked and with privacy.

LR and the others are hard to buy but easy to cash out.  Hard to buy 
because exchangers are very cautious about getting ripped off by 
reversed payments, so they require more details and holding time. 
Cashing out is very easy.  LR is non-reversible, so there are oodles of 
exchanges eager to turn LR into any kind of payment.

Bitcoin is the reverse, in that it's easy to get Bitcoins just by 
generating them.  It would be easy for customers to go 
bitcoin->LR->cash, bitcoin->LR->gold, bitcoin->LR->paypal or maybe they 
just want to save the money, then just bitcoin->LR.

There's also the idea BTC2PSC had to sell paysafecards for bitcoins. 
Either online delivery by sending the card number by e-mail, or delivery 
of the unopened physical card in the mails.  There are many variations 
of these cards.  In some countries, they're called Gift Cards, and can 
be used wherever credit cards are accepted.  I think they're used more 
by people who don't have the credit history to get a real credit card, 
so they buy gift cards themselves to pay for things that require a 
credit card.
```

---
<a id="m0196"></a>
### #0196 · 2010-02-04 01:32 UTC · Exchange options

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 04 Feb 2010 01:32:50 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-142>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 142)`

```text
Don't rush ahead and get yourself rejected from all the payment options 
before you've had time to see if there's a better approach.  I suggest 
you wait before contacting any more payment processors.  You may get 
ideas from things other users come up with and try.

Just some random incomplete ideas: There may be a way to position it as 
an intermediate credit for micropayments for some virtual good or 
something.  Or maybe if the payments are only in one direction.  If you 
only buy bitcoins, then you're only sending money out not taking 
people's money, that would still be useful to peg the currency.  That 
might be payment for computer time.

Credit card is only one way.  Don't even talk about the idea of 
returning money to customer's credit cards.  Credit card companies hate 
that.

In any case, any payment processor is going to expect you to be selling 
something real.

Do you have electronic transfer or paper cheque in your country? (even 
if only within Europe)
```

---
<a id="m0191"></a>
### #0191 · 2010-02-03 20:25 UTC · Re: Bitcoin API

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 03 Feb 2010 20:25:53 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-143>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 143)`

```text
Is there any way to find out what the missing shared libraries are?  It 
would help to know.

It probably needs the gtk libraries, in which case you'll have the same 
problem with the 64-bit version.  I would like to have a single 
executable that can also run on a UI-less system, but I'm not sure how 
on linux to link to things but still be able to run and not use them if 
the library is not present.  Maybe we should statically link the GTK. 
Licensewise, it's LGPL, but since it's only used on unix, that would be 
OK.  (we can't link LGPL stuff on windows because we provide the OpenSSL 
DLL, but on linux OpenSSL comes with the OS)

My 64-bit (debug stripped) executable is attached.  It includes untested 
changes that are not in SVN yet: UI changes and the wallet fSpent flag 
resync stuff.

I've been researching options for interprocess calling.  I want 
something that will be easy for a variety of server side languages to 
call, particularly PHP.  Cross-platform to windows is a plus.

I'm not sure if I want it to be something that can be accessed across 
the network.  That would introduce security issues.  If it can only be 
accessed on the local system, then local security authentication covers 
it, and it is incapable of being hacked remotely.

At surface level, not looking into any details yet, the current front 
runners are:
D-Bus:
    local system only
    used by qt, gnome and skype
    bindings: c, python, java, c++,
          php listed as "in progress"
          .net listed as unmaintained
          not sure how ready it is on windows
XML-RPC:
    widely used, built in libraries on PHP
    it's more for web clients to talk to server, transport is http, so 
its a security question

Is it possible to open a socket that can only be accessed locally?

mmalmi@cc.hut.fi wrote:
> Have you decided upon the inter-process calling method of the Bitcoin 
> API yet? An easy solution would be the socket interface provided by 
> wxWidgets: http://docs.wxwidgets.org/trunk/overview_ipc.html. The 
> Bitcoin program running a wxServer could be then accessed by calling the 
> bitcoin executable from the command line or by coding your own wxClient 
> app.
> 
> Another option would be to just use the plain BSD sockets.
> 
> Can you send me a 64-bit Linux binary of Bitcoin if you have one? I 
> tried compiling on the VPS, but it ran out of memory. Tried the 32-bit 
> version (with ia32-libs) also, but it didn't find the shared libraries.
> 
```

---
<a id="c-malmi-144"></a>
### Context: Martti Malmi · 2010-02-04 17:47 UTC · Re: Bitcoin API

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Thu, 04 Feb 2010 19:47:36 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-144>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 144)`

```text
> Is there any way to find out what the missing shared libraries are?  It
> would help to know.

This is what "ldd bitcoin" says:

         linux-gate.so.1 =>  (0xf778c000)
         libcrypto.so.0.9.8 => /usr/lib32/i686/cmov/libcrypto.so.0.9.8  
(0xf762a000)
         libgtk-x11-2.0.so.0 => not found
         libgthread-2.0.so.0 => not found
         libSM.so.6 => /usr/lib32/libSM.so.6 (0xf7621000)
         libstdc++.so.6 => /usr/lib32/libstdc++.so.6 (0xf7533000)
         libm.so.6 => /lib32/libm.so.6 (0xf750f000)
         libgcc_s.so.1 => /usr/lib32/libgcc_s.so.1 (0xf7502000)
         libc.so.6 => /lib32/libc.so.6 (0xf73b0000)
         libdl.so.2 => /lib32/libdl.so.2 (0xf73ac000)
         libgdk-x11-2.0.so.0 => not found
         libXinerama.so.1 => /usr/lib32/libXinerama.so.1 (0xf73a8000)
         libgdk_pixbuf-2.0.so.0 => not found
         libX11.so.6 => /usr/lib32/libX11.so.6 (0xf72b9000)
         libpango-1.0.so.0 => not found
         libgobject-2.0.so.0 => not found
         libglib-2.0.so.0 => not found
         libpthread.so.0 => /lib32/libpthread.so.0 (0xf72a1000)
         libpng12.so.0 => /usr/lib32/libpng12.so.0 (0xf727e000)
         libz.so.1 => /usr/lib32/libz.so.1 (0xf7269000)
         libICE.so.6 => /usr/lib32/libICE.so.6 (0xf7251000)
         /lib/ld-linux.so.2 (0xf778d000)
         libXext.so.6 => /usr/lib32/libXext.so.6 (0xf7243000)
         libxcb-xlib.so.0 => /usr/lib32/libxcb-xlib.so.0 (0xf7241000)
         libxcb.so.1 => /usr/lib32/libxcb.so.1 (0xf7229000)
         libXau.so.6 => /usr/lib32/libXau.so.6 (0xf7226000)
         libXdmcp.so.6 => /usr/lib32/libXdmcp.so.6 (0xf7220000)

Notfounds seem to be gtk-libraries indeed. I have those files in my  
/usr/lib folder, but maybe they're ignored because they're 64bit, or  
maybe only /usr/lib32 is searched. I haven't tested on other 64bit  
machines.

> My 64-bit (debug stripped) executable is attached.  It includes
> untested changes that are not in SVN yet: UI changes and the wallet
> fSpent flag resync stuff.

The package doesn't open, it says "not in gzip format".

> Is it possible to open a socket that can only be accessed locally?

Yes, you can use IPC sockets ("Unix domain sockets") which are local  
only. That's done in the wx-api by using a filename in place of a port  
number. I committed an example of how the wxServer-Client  
communication is used, you can revert if you want to. Now there's the  
-blockamount command line option which asks the running instance for  
the block chain length.

I think this command line method could already be used from PHP, but  
it might be lighter if php itself could call the socket server  
directly. The wx's IPC overview mentions wxSocketEvent, wxSocketBase,  
wxSocketClient and wxSocketServer as being "Classes for the low-level  
TCP/IP API", which might be easier to use from php than what I used  
now (wxServer, wxClient, wxConnection). I'll look more into it.
```

---
<a id="m0198"></a>
### #0198 · 2010-02-04 18:50 UTC · Re: Bitcoin API

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Thu, 04 Feb 2010 18:50:35 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-145>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 145)`

```text
I must have accidentally typed j instead of z.  It's bz2 format.  Rename 
to .tar.bz2 or just do tar -jxvf

> The package doesn't open, it says "not in gzip format".
> 
```

---
<a id="m0199"></a>
### #0199 · 2010-02-04 19:33 UTC · UTF-8 to ANSI hack in CAboutDialog

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 04 Feb 2010 19:33:26 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-146>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 146)`

```text
What was the reason for this change?

#if !wxUSE_UNICODE
...
     if (str.Find('Â') != wxNOT_FOUND)
         str.Remove(str.Find('Â'), 1);
to:
     if (str.Find('ï¿½') != wxNOT_FOUND)
         str.Remove(str.Find('ï¿½'), 1);

wxFormBuilder turns the (c) symbol into UTF-8 automatically.  On 
wxWidgets-2.8.9 ansi, it shows as a copyright symbol with an extra trash 
character, which this hack fixes up for the non-unicode (ansi) case.
```

---
<a id="m0200"></a>
### #0200 · 2010-02-04 19:59 UTC · Re: Bitcoin API

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Thu, 04 Feb 2010 19:59:48 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-147>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 147)`

```text
Good, then no need to consider d-bus.  Is there something like IPC 
sockets on Windows?  I guess we could look how wx does it, or maybe the 
XML-RPC library will already know what to do.  Windows has named pipes, 
maybe that's the best analogue.

I don't think I want to invent my own RPC protocol, I want to use an 
existing standard.  PHP, Java, Python or anything will be able to talk 
to the server directly the same way the command line commands do.

I'm going to start reading on XML-RPC.  It's coming up in searches as 
the most widely used protocol and widely supported.  PHP includes it in 
its standard libraries.

>> Is it possible to open a socket that can only be accessed locally?
> 
> Yes, you can use IPC sockets ("Unix domain sockets") which are local 
> only. That's done in the wx-api by using a filename in place of a port 
> number. I committed an example of how the wxServer-Client communication 
> is used, you can revert if you want to. Now there's the -blockamount 
> command line option which asks the running instance for the block chain 
> length.
> 
> I think this command line method could already be used from PHP, but it 
> might be lighter if php itself could call the socket server directly. 
> The wx's IPC overview mentions wxSocketEvent, wxSocketBase, 
> wxSocketClient and wxSocketServer as being "Classes for the low-level 
> TCP/IP API", which might be easier to use from php than what I used now 
> (wxServer, wxClient, wxConnection). I'll look more into it.
> 
> 
> 
```

---
<a id="m0201"></a>
### #0201 · 2010-02-05 04:08 UTC · Re: Bitcoin API research status

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Fri, 05 Feb 2010 04:08:54 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-148>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 148)`

```text
I noticed this in the docs for wxSocketServer::Accept(bool wait = true):
"If wait is true and there are no pending connections to be accepted, it 
will wait for the next incoming connection to arrive.  **Warning: This 
will block the GUI."

wxWidgets is pathologically single-threaded.  Not only single-threaded, 
but must-be-the-GUI-thread-ed.  Even for something as non-UI as 
wxStandardPaths I got nailed.  All this is fine for UI code, since this 
is the same constraint placed by Windows anyway, but for UI-less server 
daemon code, wx calls are uncertain.

Status of my research currently:

For PHP, Python, etc to access the server, we need to use regular 
sockets.  I think we can make it local-only by binding to localhost 
only, so it can only be accessed through the loopback.  They say it's 
also watertight to simply check the IP of connections received and 
disconnect anything not 127.0.0.1.  May as well do both.

XML-RPC is a bit fat.  There are 4 libraries for C++ but they're all big 
and hard to build, dependencies, license issues.  Some posters complain 
all the C++ and PHP XML-RPC libraries are buggy.

JSON-RPC is a simpler more elegant standard.  It's simple enough I could 
use a generic JSON parser.

PHP, Python and Java all have good implementations of JSON-RPC.

I'm currently leaning towards JSON-RPC.
```

---
<a id="c-malmi-149"></a>
### Context: Martti Malmi · 2010-02-05 07:16 UTC · Re: UTF-8 to ANSI hack in CAboutDialog

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 05 Feb 2010 09:16:23 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-149>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 149)`

```text
I didn't change it knowingly, must have been some encoding problem.

> What was the reason for this change?
>
> #if !wxUSE_UNICODE
> ...
>     if (str.Find('Â') != wxNOT_FOUND)
>         str.Remove(str.Find('Â'), 1);
> to:
>     if (str.Find('ï¿½') != wxNOT_FOUND)
>         str.Remove(str.Find('ï¿½'), 1);
>
> wxFormBuilder turns the (c) symbol into UTF-8 automatically.  On
> wxWidgets-2.8.9 ansi, it shows as a copyright symbol with an extra
> trash character, which this hack fixes up for the non-unicode (ansi)
> case.
```

---
<a id="c-malmi-150"></a>
### Context: Martti Malmi · 2010-02-05 07:56 UTC · Re: Exchange options

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 05 Feb 2010 09:56:16 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-150>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 150)`

```text
Liberty Reserve sounds good. I could first make a service that only  
accepts LR, and add more options later. The weakness is that buying LR  
is an extra step of inconvenience when the customer just wants to get  
Bitcoins. But maybe I don't have too much choice here.

> Do you have electronic transfer or paper cheque in your country? (even
> if only within Europe)

Yes, electronic bank transfer is available. During 2010 most European  
countries will become a part of SEPA (Single Euro Payments Area),  
which means that all payments within Europe are to be considered  
domestic. Banks will have to apply the same fees and standards to all  
domestic transfers, so they'll probably all be free of charge and  
complete in one bank day. For international transfers there's the  
SWIFT/IBAN system, which usually costs some extra.

A longer term project for my exchange service would be to see what  
kinds of integration options the banks have to offer. Bank transfers  
would reach nearly as many customers as credit cards do.
```

---
<a id="m0202"></a>
### #0202 · 2010-02-05 18:29 UTC · Re: Exchange options

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 05 Feb 2010 18:29:12 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-151>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 151)`

```text
Maybe the current difficulty of buying LR is already the limit of how 
easy it can get in that direction.

Every conventional payment method has refutability as their way to cope 
with their lack of passwords and crypto.  The system is wide open to 
copying plaintext credit card numbers and account numbers, and they deal 
with it by reversing the transaction after the fact.  The system works 
for physical goods that have to be delivered somewhere, and services 
which can't be resold.  It's a problem when it interfaces with precious 
metals and currency conversion.

The first step of being easy in one direction, bitcoin->LR or anything 
of established value, goes a long way.  Even those who don't use the 
conversion still benefit from knowing that they could.  Trading bitcoin 
becomes an easier way to trade the ability to claim LR, similar to how 
paper money was once the right to claim gold.  Nobody has to ever 
actually claim the LR to get the benefit of having the option that they 
could if they wanted to.

A lot of times you just need a minuscule amount of online currency.  The 
hassle of buying the other online currencies is too much for buying a 
small amount.  The ease of getting a small amount of bitcoin may help 
bootstrap an ecosystem of sellers of micropayment sized online goods 
selling to that market.  If the sellers can get LR for bitcoins, they're 
happy, and that may be subsidized at first by investors who want to buy 
bc in large lots.

The main thing holding online currencies back is the lack of an easy way 
to get a small amount of currency.  Bitcoin opens that up.  It'll be the 
only online currency that's both easy to cash out and easy to get a 
small amount.  It'll just be the usual harder difficulty to buy a large 
amount.

mmalmi@cc.hut.fi wrote:
> Liberty Reserve sounds good. I could first make a service that only 
> accepts LR, and add more options later. The weakness is that buying LR 
> is an extra step of inconvenience when the customer just wants to get 
> Bitcoins. But maybe I don't have too much choice here.
> 
>> Do you have electronic transfer or paper cheque in your country? (even
>> if only within Europe)
> 
> Yes, electronic bank transfer is available. During 2010 most European 
> countries will become a part of SEPA (Single Euro Payments Area), which 
> means that all payments within Europe are to be considered domestic. 
> Banks will have to apply the same fees and standards to all domestic 
> transfers, so they'll probably all be free of charge and complete in one 
> bank day. For international transfers there's the SWIFT/IBAN system, 
> which usually costs some extra.
> 
> A longer term project for my exchange service would be to see what kinds 
> of integration options the banks have to offer. Bank transfers would 
> reach nearly as many customers as credit cards do.
> 
```

---
<a id="m0203"></a>
### #0203 · 2010-02-05 18:39 UTC · Re: UTF-8 to ANSI hack in CAboutDialog

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 05 Feb 2010 18:39:18 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-152>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 152)`

```text
Right, I'll change it to this so it doesn't get broken again:
     if (str.Find('\xC2') != wxNOT_FOUND)
         str.Remove(str.Find('\xC2'), 1);

mmalmi@cc.hut.fi wrote:
> I didn't change it knowingly, must have been some encoding problem.
> 
>> What was the reason for this change?
>>
>> #if !wxUSE_UNICODE
>> ...
>>     if (str.Find('Â') != wxNOT_FOUND)
>>         str.Remove(str.Find('Â'), 1);
>> to:
>>     if (str.Find('ï¿½') != wxNOT_FOUND)
>>         str.Remove(str.Find('ï¿½'), 1);
>>
>> wxFormBuilder turns the (c) symbol into UTF-8 automatically.  On
>> wxWidgets-2.8.9 ansi, it shows as a copyright symbol with an extra
>> trash character, which this hack fixes up for the non-unicode (ansi)
>> case.
> 
> 
> 
```

---
<a id="m0208"></a>
### #0208 · 2010-02-07 06:12 UTC · JSON-RPC status

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Sun, 07 Feb 2010 06:12:04 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-153>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 153)`

```text
The JSON-RPC implementation is going well.  I'm using boost::asio for 
sockets.  JSON-RPC can be plain socket or HTTP, but it seems most other 
implementations are HTTP, so I made my own simple HTTP headers.  For 
JSON parsing I'm using JSON Spirit, which makes full use of STL and has 
been really nice to use.  It's header-only so it's no added build work, 
and small enough to just add it to our source tree.  MIT license.  This 
should all be working in a few more days.

The forum sure is taking off.  I didn't expect to have so much activity 
so fast.
```

---
<a id="c-malmi-154"></a>
### Context: Martti Malmi · 2010-02-07 10:45 UTC · Re: JSON-RPC status

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 07 Feb 2010 12:45:53 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-154>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 154)`

```text
That's great! I'll start familiarizing myself with Liberty Reserve and  
its api.

> The JSON-RPC implementation is going well.  I'm using boost::asio for
> sockets.  JSON-RPC can be plain socket or HTTP, but it seems most other
> implementations are HTTP, so I made my own simple HTTP headers.  For
> JSON parsing I'm using JSON Spirit, which makes full use of STL and has
> been really nice to use.  It's header-only so it's no added build work,
> and small enough to just add it to our source tree.  MIT license.  This
> should all be working in a few more days.
>
> The forum sure is taking off.  I didn't expect to have so much activity
> so fast.
```

---
<a id="m0211"></a>
### #0211 · 2010-02-08 15:28 UTC · Translation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Mon, 08 Feb 2010 15:28:52 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-155>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 155)`

```text
Does Drupal have any special multi-language support, or do you just 
create copies of pages by hand?

BlueSky offered to do translation on the forum.  If you create a 
www.bitcoin.org/zh/ copy of the site and give him an account with just 
the ability to create new pages and edit text, he'll probably translate 
the site into Chinese for you and maybe maintain it.
```

---
<a id="c-malmi-156"></a>
### Context: Martti Malmi · 2010-02-09 15:42 UTC · Re: Translation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 09 Feb 2010 17:42:06 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-156>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 156)`

```text
Drupal supports multiple languages. I didn't yet figure out how to  
make it automatically show the translation at bitcoin.org/zh-hans  
though.

> Does Drupal have any special multi-language support, or do you just
> create copies of pages by hand?
>
> BlueSky offered to do translation on the forum.  If you create a
> www.bitcoin.org/zh/ copy of the site and give him an account with just
> the ability to create new pages and edit text, he'll probably translate
> the site into Chinese for you and maybe maintain it.
```

---
<a id="c-malmi-157"></a>
### Context: Martti Malmi · 2010-02-11 18:50 UTC · Re: Translation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Thu, 11 Feb 2010 20:50:12 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-157>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 157)`

```text
I got the translations working correctly, now it should automatically  
detect the language from the browser settings. Choosing manually is of  
course also possible. I asked the translators to send me their  
translations as pm or e-mail. I guess I'll make a Finnish translation  
myself at some point. Multiple translations add to the site's  
credibility.

Drupal is asking to do a security update. Do we have other customized  
files we need to backup than those located in the "sites" directory?
```

---
<a id="m0214"></a>
### #0214 · 2010-02-11 22:58 UTC · Re: Translation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Thu, 11 Feb 2010 22:58:29 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-158>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 158)`

```text
I didn't make any changes to Drupal code.  The only thing other than 
installing themes was the .htaccess file (which really is needed, it 
didn't work in the global config file).

It was only SMF where I made some PHP changes.

You might find it preferable not to translate it into your own language. 
  Often the standard answer about legalities is that it's only intended 
for people in other countries.  Translating it into your home language 
weakens that argument.

mmalmi@cc.hut.fi wrote:
> I got the translations working correctly, now it should automatically 
> detect the language from the browser settings. Choosing manually is of 
> course also possible. I asked the translators to send me their 
> translations as pm or e-mail. I guess I'll make a Finnish translation 
> myself at some point. Multiple translations add to the site's credibility.
> 
> Drupal is asking to do a security update. Do we have other customized 
> files we need to backup than those located in the "sites" directory?
> 
```

---
<a id="c-malmi-159"></a>
### Context: Martti Malmi · 2010-02-12 10:06 UTC · Re: Translation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 12 Feb 2010 12:06:43 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-159>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 159)`

```text
I'm not too worried about that, since I'm not doing anything illegal,  
even with my exchange service. If I were, it wouldn't help me that I'm  
only offering the service for foreigners. Things may of course be  
different under other jurisdictions, but that's how it is in my  
country. The law monopoly here is less uncivilized than many others.

> You might find it preferable not to translate it into your own
> language.  Often the standard answer about legalities is that it's only
> intended for people in other countries.  Translating it into your home
> language weakens that argument.
```

---
<a id="m0219"></a>
### #0219 · 2010-02-13 01:08 UTC · Re: JSON-RPC status

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sat, 13 Feb 2010 01:08:42 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-160>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 160)`

```text
I uploaded my JSON-RPC and command line implementation to SVN.  I'm 
waiting to post on the forum when I've had more time to think about the 
commands.  At least some method names are going to change.

To enable the RPC server, add the switch -server.  It's not on by default.

Client commands are without any switches, as such:
bitcoin getblockcount
bitcoin getdifficulty
bitcoin getnewaddress somelabel
bitcoin sendtoaddress 1DvqsbZ... 1.00
bitcoin getallpayments 0
bitcoin stop

Applications would normally use JSON-RPC directly, not command line.

I haven't tested my JSON-RPC server with anything else yet.  If you do, 
please tell me how it goes.  You're using Python, right?

Getting the Linux version to run without the GTK installed will be a 
separate task.

mmalmi@cc.hut.fi wrote:
> That's great! I'll start familiarizing myself with Liberty Reserve and 
> its api.
> 
>> The JSON-RPC implementation is going well.  I'm using boost::asio for
>> sockets.  JSON-RPC can be plain socket or HTTP, but it seems most other
>> implementations are HTTP, so I made my own simple HTTP headers.  For
>> JSON parsing I'm using JSON Spirit, which makes full use of STL and has
>> been really nice to use.  It's header-only so it's no added build work,
>> and small enough to just add it to our source tree.  MIT license.  This
>> should all be working in a few more days.
>>
>> The forum sure is taking off.  I didn't expect to have so much activity
>> so fast.
> 
> 
> 
```

---
<a id="c-malmi-161"></a>
### Context: Martti Malmi · 2010-02-14 17:55 UTC · Re: JSON-RPC status

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 14 Feb 2010 19:55:51 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-161>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 161)`

```text
> I haven't tested my JSON-RPC server with anything else yet.  If you do,
> please tell me how it goes.  You're using Python, right?
>
> Getting the Linux version to run without the GTK installed will be a
> separate task.

Yes, using Python. I didn't test the JSON-RPC yet as I don't have  
Bitcoin running on the vps yet. It doesn't work without a window  
manager even if GTK libraries are installed. I asked about it at  
wxWidgets forum (http://wxforum.shadonet.com/viewtopic.php?t=26954)  
but they didn't have much clue. Maybe we'll just need to make two  
different binaries.
```

---
<a id="c-malmi-162"></a>
### Context: Martti Malmi · 2010-02-14 17:59 UTC · Re: Exchange options

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 14 Feb 2010 19:59:12 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-162>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 162)`

```text
I'm moving in the direction of making transactions automated only when  
the customer buys coins with SMS payment provided by ZayPay. Pecunix  
is the only reliable and practical enough e-currency that I'd store my  
reserves in, but the exchange fees are quite high (about 5%).

When I'm buying coins, my recommended payment method would be IBAN  
transfer. I could also say "contact us if you want to buy/sell with  
any other payment option" and handle each order separately. I could  
manually accept single orders with even PayPal, as long as I don't  
store my money there and the customer pays the fees.
```

---
<a id="m0223"></a>
### #0223 · 2010-02-14 21:48 UTC · Re: JSON-RPC status

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sun, 14 Feb 2010 21:48:31 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-163>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 163)`

```text
mmalmi@cc.hut.fi wrote:
>> I haven't tested my JSON-RPC server with anything else yet.  If you do,
>> please tell me how it goes.  You're using Python, right?
>>
>> Getting the Linux version to run without the GTK installed will be a
>> separate task.
> 
> Yes, using Python. I didn't test the JSON-RPC yet as I don't have 
> Bitcoin running on the vps yet. It doesn't work without a window manager 
> even if GTK libraries are installed. I asked about it at wxWidgets forum 
> (http://wxforum.shadonet.com/viewtopic.php?t=26954) but they didn't have 
> much clue. Maybe we'll just need to make two different binaries.

I will probably relent and do that.  I can move init and shutdown into 
init.cpp or start.cpp or something, link only wxbase and not link ui.o 
and uibase.o.

wxWidgets is mostly Windows people, they wouldn't know much about GTK.

Don't you have an Ubuntu laptop you can test and compile on so you don't 
have to toy with the vps?
```

---
<a id="c-malmi-164"></a>
### Context: Martti Malmi · 2010-02-15 13:00 UTC · Re: JSON-RPC status

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 15 Feb 2010 15:00:34 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-164>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 164)`

```text
> Don't you have an Ubuntu laptop you can test and compile on so you
> don't have to toy with the vps?

Yes. Tested with Python's JSON-RPC, and seems to work fine! Really  
easy to use.
```

---
<a id="m0225"></a>
### #0225 · 2010-02-15 18:11 UTC · Re: JSON-RPC status

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Mon, 15 Feb 2010 18:11:53 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-165>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 165)`

```text
mmalmi@cc.hut.fi wrote:
>> Don't you have an Ubuntu laptop you can test and compile on so you
>> don't have to toy with the vps?
> 
> Yes. Tested with Python's JSON-RPC, and seems to work fine! Really easy 
> to use.

Hurray, I got it on the first go.

Could you send me the Python code you used?  So if I do some testing 
later I don't have to figure it out myself.
```

---
<a id="c-malmi-166"></a>
### Context: Martti Malmi · 2010-02-15 18:33 UTC · Re: JSON-RPC status

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 15 Feb 2010 20:33:23 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-166>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 166)`

```text
> mmalmi@cc.hut.fi wrote:
>>> Don't you have an Ubuntu laptop you can test and compile on so you
>>> don't have to toy with the vps?
>>
>> Yes. Tested with Python's JSON-RPC, and seems to work fine! Really   
>> easy to use.
>
> Hurray, I got it on the first go.
>
> Could you send me the Python code you used?  So if I do some testing
> later I don't have to figure it out myself.

Just downloaded the python-json-rpc  
(http://json-rpc.org/wiki/python-json-rpc) from their svn and tested  
by talking to the Python interpreter directly. Like this:

pythons = ServiceProxy("http://localhost:8332")
s.getblockcount()
```

---
<a id="c-malmi-167"></a>
### Context: Martti Malmi · 2010-02-17 17:32 UTC · Non-GUI option

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 17 Feb 2010 19:32:04 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-167>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 167)`

```text
Just a few clues I've found about running the same binary without a GUI:

1) GTK supports running a program without display:  
http://library.gnome.org/devel/gtk/2.12/gtk-General.html#gtk-init-check. This  
doesn't tell if it's possible in wxWidgets though.

2) wxAppConsole of wx 2.9 might be useful somehow. Just replacing  
wxApp with wxAppConsole doesn't work, I'm not sure how it should be  
used. It's not very well documented.

3) Another option might be to use IMPLEMENT_APP_NO_MAIN() and make our  
own main method.
```

---
<a id="m0234"></a>
### #0234 · 2010-02-22 20:17 UTC · Re: Non-GUI option

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Mon, 22 Feb 2010 20:17:42 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-168>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 168)`

```text
mmalmi@cc.hut.fi wrote:
> Just a few clues I've found about running the same binary without a GUI:
> 
> 1) GTK supports running a program without display: 
> http://library.gnome.org/devel/gtk/2.12/gtk-General.html#gtk-init-check. 
> This doesn't tell if it's possible in wxWidgets though.

I see it calls gtk-init-check in wxApp::Initialize.

I can subclass Initialize, call the original one while suppressing the 
error message and ignore the return value.  It seems to be working.

Any suggestions what to name the command line switches and how to 
describe them?  Is there any traditional standard?  I'm currently using:
-daemon (or -d)   (Enables RPC and runs in the background)
-server           (Enables RPC)
```

---
<a id="m0237"></a>
### #0237 · 2010-02-23 01:41 UTC · Re: Non-GUI option

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 23 Feb 2010 01:41:01 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-169>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 169)`

```text
>> Just a few clues I've found about running the same binary without a GUI:
>>
>> 1) GTK supports running a program without display: 
>> http://library.gnome.org/devel/gtk/2.12/gtk-General.html#gtk-init-check. 
>> This doesn't tell if it's possible in wxWidgets though.
> 
> I see it calls gtk-init-check in wxApp::Initialize.
> 
> I can subclass Initialize, call the original one while suppressing the 
> error message and ignore the return value.  It seems to be working.

This is working.  A few more things and I'll upload it.

We'll need to tell people to install the GTK libraries.  Do you remember 
the apt-get command to install GTK, and can you install it without 
having a GUI installed?
```

---
<a id="c-malmi-170"></a>
### Context: Martti Malmi · 2010-02-23 13:19 UTC · Re: Non-GUI option

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 23 Feb 2010 15:19:51 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-170>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 170)`

```text
> mmalmi@cc.hut.fi wrote:
>> Just a few clues I've found about running the same binary without a GUI:
>>
>> 1) GTK supports running a program without display:   
>> http://library.gnome.org/devel/gtk/2.12/gtk-General.html#gtk-init-check.   
>> This doesn't tell if it's possible in wxWidgets though.
>
> I see it calls gtk-init-check in wxApp::Initialize.
>
> I can subclass Initialize, call the original one while suppressing the
> error message and ignore the return value.  It seems to be working.
>
> Any suggestions what to name the command line switches and how to
> describe them?  Is there any traditional standard?  I'm currently using:
> -daemon (or -d)   (Enables RPC and runs in the background)
> -server           (Enables RPC)

That seems good, I don't know of any standards about it.
```

---
<a id="c-malmi-171"></a>
### Context: Martti Malmi · 2010-02-23 14:47 UTC · Re: Non-GUI option

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 23 Feb 2010 16:47:59 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-171>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 171)`

```text
>>> Just a few clues I've found about running the same binary without a GUI:
>>>
>>> 1) GTK supports running a program without display:   
>>> http://library.gnome.org/devel/gtk/2.12/gtk-General.html#gtk-init-check.   
>>> This doesn't tell if it's possible in wxWidgets though.
>>
>> I see it calls gtk-init-check in wxApp::Initialize.
>>
>> I can subclass Initialize, call the original one while suppressing   
>> the error message and ignore the return value.  It seems to be   
>> working.
>
> This is working.  A few more things and I'll upload it.
>
> We'll need to tell people to install the GTK libraries.  Do you
> remember the apt-get command to install GTK, and can you install it
> without having a GUI installed?

It was probably apt-get install libgtk2.0-0. You can search for  
available packages like this: "apt-cache search libgtk".

I'll give Drupal accounts to the bitcoin.org translators, so they can  
keep the translations up to date.
```

---
<a id="m0244"></a>
### #0244 · 2010-02-24 06:34 UTC · Re: Non-GUI option

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 24 Feb 2010 06:34:52 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-172>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 172)`

```text
> I'll give Drupal accounts to the bitcoin.org translators, so they can 
> keep the translations up to date.

Good, that gives them a little sense of ownership and responsibility.

I hope we get at least one .mo file for the software translation in time 
to put into the 0.3 release.
```

---
<a id="c-malmi-173"></a>
### Context: Martti Malmi · 2010-02-28 04:12 UTC · Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 28 Feb 2010 06:12:44 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-173>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 173)`

```text
I tried debugging my build of bitcoind with ddd debugger, but didn't  
have much success yet. It always ends up taking all the system's  
memory and finally crashes. Could you please send me again the latest  
64 bit build of bitcoind, so I can see if the problem is about my build?
```

---
<a id="m0257"></a>
### #0257 · 2010-02-28 14:47 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sun, 28 Feb 2010 14:47:01 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-174>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 174)`

```text
I put it at bitcoin.org/download/linux64-0.2.7.1.tar.gz.  You can delete 
it when you've got it.

I thought about what might cause the problem you're having and made a 
change that this build includes.  This might have been unsafe code, 
although it would probably always get lucky.

in util.cpp, old:
const char* wxGetTranslation(const char* pszEnglish)
{
     // Wrapper of wxGetTranslation returning the same const char* type 
as was passed in
     static CCriticalSection cs;
     CRITICAL_BLOCK(cs)
     {
         // Look in cache
         static map<string, char*> mapCache;
         map<string, char*>::iterator mi = mapCache.find(pszEnglish);
         if (mi != mapCache.end())
             return (*mi).second;

         // wxWidgets translation
         const char* pszTranslated = 
wxGetTranslation(wxString(pszEnglish, wxConvUTF8)).utf8_str();

         // We don't cache unknown strings because caller might be 
passing in a
         // dynamic string and we would keep allocating memory for each 
variation.
         if (strcmp(pszEnglish, pszTranslated) == 0)
             return pszEnglish;

         // Add to cache, memory doesn't need to be freed.  We only 
cache because
         // we must pass back a pointer to permanently allocated memory.
         char* pszCached = new char[strlen(pszTranslated)+1];
         strcpy(pszCached, pszTranslated);
         mapCache[pszEnglish] = pszCached;
         return pszCached;
     }
     return NULL;
}

new:
const char* wxGetTranslation(const char* pszEnglish)
{
     // Wrapper of wxGetTranslation returning the same const char* type 
as was passed in
     static CCriticalSection cs;
     CRITICAL_BLOCK(cs)
     {
         // Look in cache
         static map<string, char*> mapCache;
         map<string, char*>::iterator mi = mapCache.find(pszEnglish);
         if (mi != mapCache.end())
             return (*mi).second;

         // wxWidgets translation
         wxString strTranslated = wxGetTranslation(wxString(pszEnglish, 
wxConvUTF8));

         // We don't cache unknown strings because caller might be 
passing in a
         // dynamic string and we would keep allocating memory for each 
variation.
         if (strcmp(pszEnglish, strTranslated.utf8_str()) == 0)
             return pszEnglish;

         // Add to cache, memory doesn't need to be freed.  We only 
cache because
         // we must pass back a pointer to permanently allocated memory.
         char* pszCached = new char[strlen(strTranslated.utf8_str())+1];
         strcpy(pszCached, strTranslated.utf8_str());
         mapCache[pszEnglish] = pszCached;
         return pszCached;
     }
     return NULL;
}

If you still suspect this code, for testing you could change it to:
const char* wxGetTranslation(const char* pszEnglish)
{
     return pszEnglish;
}


mmalmi@cc.hut.fi wrote:
> I tried debugging my build of bitcoind with ddd debugger, but didn't 
> have much success yet. It always ends up taking all the system's memory 
> and finally crashes. Could you please send me again the latest 64 bit 
> build of bitcoind, so I can see if the problem is about my build?
> 
```

---
<a id="m0258"></a>
### #0258 · 2010-02-28 20:09 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sun, 28 Feb 2010 20:09:07 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-175>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 175)`

```text
Could you send me the debug.log?

mmalmi@cc.hut.fi wrote:
> I tried debugging my build of bitcoind with ddd debugger, but didn't 
> have much success yet. It always ends up taking all the system's memory 
> and finally crashes. Could you please send me again the latest 64 bit 
> build of bitcoind, so I can see if the problem is about my build?
> 
```

---
<a id="c-malmi-176"></a>
### Context: Martti Malmi · 2010-03-02 19:33 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 02 Mar 2010 21:33:24 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-176>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 176)`

```text
Here goes. I forgot to mention the crash error message:

terminate called after throwing an instance of 'std::bad_alloc'
what():  std::bad_alloc

> Could you send me the debug.log?
>
> mmalmi@cc.hut.fi wrote:
>> I tried debugging my build of bitcoind with ddd debugger, but   
>> didn't have much success yet. It always ends up taking all the   
>> system's memory and finally crashes. Could you please send me again  
>>  the latest 64 bit build of bitcoind, so I can see if the problem  
>> is  about my build?
>>
```

---
<a id="c-malmi-177"></a>
### Context: Martti Malmi · 2010-03-02 19:36 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 02 Mar 2010 21:36:10 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-177>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 177)`

```text
This was from the compilation you sent, the same problem occurred with it.

> Here goes. I forgot to mention the crash error message:
>
> terminate called after throwing an instance of 'std::bad_alloc'
> what():  std::bad_alloc
>
>> Could you send me the debug.log?
>>
>> mmalmi@cc.hut.fi wrote:
>>> I tried debugging my build of bitcoind with ddd debugger, but     
>>> didn't have much success yet. It always ends up taking all the     
>>> system's memory and finally crashes. Could you please send me   
>>> again   the latest 64 bit build of bitcoind, so I can see if the   
>>> problem  is  about my build?
>>>
```

---
<a id="m0260"></a>
### #0260 · 2010-03-02 22:27 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Tue, 02 Mar 2010 22:27:22 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-178>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 178)`

```text
Does it still do it if you didn't do getinfo?

You could comment out the CreateThreads listed below, then re-enable 
them one at a time until it does it again.  Then we would know which 
thread the problem is in.

net.cpp, under // Start threads
     CreateThread(ThreadIRCSeed, NULL)
     CreateThread(ThreadSocketHandler, NULL, true)
     CreateThread(ThreadOpenConnections, NULL)
     CreateThread(ThreadMessageHandler, NULL)

init.cpp:
     CreateThread(ThreadRPCServer, NULL);

mmalmi@cc.hut.fi wrote:
> Here goes. I forgot to mention the crash error message:
> 
> terminate called after throwing an instance of 'std::bad_alloc'
> what():  std::bad_alloc
> 
>> Could you send me the debug.log?
>>
>> mmalmi@cc.hut.fi wrote:
>>> I tried debugging my build of bitcoind with ddd debugger, but  didn't 
>>> have much success yet. It always ends up taking all the  system's 
>>> memory and finally crashes. Could you please send me again  the 
>>> latest 64 bit build of bitcoind, so I can see if the problem is  
>>> about my build?
>>>
> 
> 
> 
```

---
<a id="c-malmi-179"></a>
### Context: Martti Malmi · 2010-03-03 01:50 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 03 Mar 2010 03:50:39 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-179>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 179)`

```text
I get the error regardless of the getinfo. Commenting out  
ThreadIRCSeed fixed the problem.

> Does it still do it if you didn't do getinfo?
>
> You could comment out the CreateThreads listed below, then re-enable
> them one at a time until it does it again.  Then we would know which
> thread the problem is in.
>
> net.cpp, under // Start threads
>     CreateThread(ThreadIRCSeed, NULL)
>     CreateThread(ThreadSocketHandler, NULL, true)
>     CreateThread(ThreadOpenConnections, NULL)
>     CreateThread(ThreadMessageHandler, NULL)
>
> init.cpp:
>     CreateThread(ThreadRPCServer, NULL);
>
> mmalmi@cc.hut.fi wrote:
>> Here goes. I forgot to mention the crash error message:
>>
>> terminate called after throwing an instance of 'std::bad_alloc'
>> what():  std::bad_alloc
>>
>>> Could you send me the debug.log?
>>>
>>> mmalmi@cc.hut.fi wrote:
>>>> I tried debugging my build of bitcoind with ddd debugger, but    
>>>> didn't have much success yet. It always ends up taking all the    
>>>> system's memory and finally crashes. Could you please send me   
>>>> again  the latest 64 bit build of bitcoind, so I can see if the   
>>>> problem is  about my build?
>>>>
>>
>>
>>
```

---
<a id="m0261"></a>
### #0261 · 2010-03-03 03:54 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 03 Mar 2010 03:54:52 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-180>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 180)`

```text
That narrows it down a lot.  It didn't print any IRC activity in 
debug.log, so I guess it couldn't have gotten past the RecvUntil. 
Eyeballing it I don't see anything obvious.  I guess it would have to be 
either in ConnectSocket or RecvUntil.

Try it with the attached irc.cpp and net.cpp and send me the debug.log.

Or you could run it in gdb and step through ThreadIRCSeed
gdb --args bitcoin [switches]
b ThreadIRCSeed
run
step
or u to step over and up out of routines.

mmalmi@cc.hut.fi wrote:
> I get the error regardless of the getinfo. Commenting out ThreadIRCSeed 
> fixed the problem.
> 
>> Does it still do it if you didn't do getinfo?
>>
>> You could comment out the CreateThreads listed below, then re-enable
>> them one at a time until it does it again.  Then we would know which
>> thread the problem is in.
>>
>> net.cpp, under // Start threads
>>     CreateThread(ThreadIRCSeed, NULL)
>>     CreateThread(ThreadSocketHandler, NULL, true)
>>     CreateThread(ThreadOpenConnections, NULL)
>>     CreateThread(ThreadMessageHandler, NULL)
>>
>> init.cpp:
>>     CreateThread(ThreadRPCServer, NULL);
>>
>> mmalmi@cc.hut.fi wrote:
>>> Here goes. I forgot to mention the crash error message:
>>>
>>> terminate called after throwing an instance of 'std::bad_alloc'
>>> what():  std::bad_alloc
>>>
>>>> Could you send me the debug.log?
>>>>
>>>> mmalmi@cc.hut.fi wrote:
>>>>> I tried debugging my build of bitcoind with ddd debugger, but   
>>>>> didn't have much success yet. It always ends up taking all the   
>>>>> system's memory and finally crashes. Could you please send me  
>>>>> again  the latest 64 bit build of bitcoind, so I can see if the  
>>>>> problem is  about my build?
>>>>>
>>>
>>>
>>>
> 
> 
> 
```

---
<a id="c-malmi-181"></a>
### Context: Martti Malmi · 2010-03-03 12:32 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 03 Mar 2010 14:32:01 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-181>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 181)`

```text
debug.log attached

> That narrows it down a lot.  It didn't print any IRC activity in
> debug.log, so I guess it couldn't have gotten past the RecvUntil.
> Eyeballing it I don't see anything obvious.  I guess it would have to
> be either in ConnectSocket or RecvUntil.
>
> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>
> Or you could run it in gdb and step through ThreadIRCSeed
> gdb --args bitcoin [switches]
> b ThreadIRCSeed
> run
> step
> or u to step over and up out of routines.
>
> mmalmi@cc.hut.fi wrote:
>> I get the error regardless of the getinfo. Commenting out   
>> ThreadIRCSeed fixed the problem.
>>
>>> Does it still do it if you didn't do getinfo?
>>>
>>> You could comment out the CreateThreads listed below, then re-enable
>>> them one at a time until it does it again.  Then we would know which
>>> thread the problem is in.
>>>
>>> net.cpp, under // Start threads
>>>    CreateThread(ThreadIRCSeed, NULL)
>>>    CreateThread(ThreadSocketHandler, NULL, true)
>>>    CreateThread(ThreadOpenConnections, NULL)
>>>    CreateThread(ThreadMessageHandler, NULL)
>>>
>>> init.cpp:
>>>    CreateThread(ThreadRPCServer, NULL);
>>>
>>> mmalmi@cc.hut.fi wrote:
>>>> Here goes. I forgot to mention the crash error message:
>>>>
>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>> what():  std::bad_alloc
>>>>
>>>>> Could you send me the debug.log?
>>>>>
>>>>> mmalmi@cc.hut.fi wrote:
>>>>>> I tried debugging my build of bitcoind with ddd debugger, but    
>>>>>>  didn't have much success yet. It always ends up taking all the  
>>>>>>    system's memory and finally crashes. Could you please send  
>>>>>> me   again  the latest 64 bit build of bitcoind, so I can see  
>>>>>> if the   problem is  about my build?
>>>>>>
>>>>
>>>>
>>>>
>>
>>
>>
```

---
<a id="m0263"></a>
### #0263 · 2010-03-03 17:15 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 03 Mar 2010 17:15:28 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-182>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 182)`

```text
It's in RecvUntil, but I still can't see anything wrong with it.  The 
only thing I can think of is if the socket is receiving a spew of 
characters.

Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.

mmalmi@cc.hut.fi wrote:
> debug.log attached
> 
>> That narrows it down a lot.  It didn't print any IRC activity in
>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>> Eyeballing it I don't see anything obvious.  I guess it would have to
>> be either in ConnectSocket or RecvUntil.
>>
>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>
>> Or you could run it in gdb and step through ThreadIRCSeed
>> gdb --args bitcoin [switches]
>> b ThreadIRCSeed
>> run
>> step
>> or u to step over and up out of routines.
>>
>> mmalmi@cc.hut.fi wrote:
>>> I get the error regardless of the getinfo. Commenting out  
>>> ThreadIRCSeed fixed the problem.
>>>
>>>> Does it still do it if you didn't do getinfo?
>>>>
>>>> You could comment out the CreateThreads listed below, then re-enable
>>>> them one at a time until it does it again.  Then we would know which
>>>> thread the problem is in.
>>>>
>>>> net.cpp, under // Start threads
>>>>    CreateThread(ThreadIRCSeed, NULL)
>>>>    CreateThread(ThreadSocketHandler, NULL, true)
>>>>    CreateThread(ThreadOpenConnections, NULL)
>>>>    CreateThread(ThreadMessageHandler, NULL)
>>>>
>>>> init.cpp:
>>>>    CreateThread(ThreadRPCServer, NULL);
>>>>
>>>> mmalmi@cc.hut.fi wrote:
>>>>> Here goes. I forgot to mention the crash error message:
>>>>>
>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>> what():  std::bad_alloc
>>>>>
>>>>>> Could you send me the debug.log?
>>>>>>
>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but   
>>>>>>>  didn't have much success yet. It always ends up taking all the 
>>>>>>>    system's memory and finally crashes. Could you please send 
>>>>>>> me   again  the latest 64 bit build of bitcoind, so I can see if 
>>>>>>> the   problem is  about my build?
>>>>>>>
>>>>>
>>>>>
>>>>>
>>>
>>>
>>>
> 
> 
> 
```

---
<a id="c-malmi-183"></a>
### Context: Martti Malmi · 2010-03-04 22:27 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 05 Mar 2010 00:27:08 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-183>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 183)`

```text
Here's the debug.log. I stopped bitcoind before it took up all the memory.

> It's in RecvUntil, but I still can't see anything wrong with it.  The
> only thing I can think of is if the socket is receiving a spew of
> characters.
>
> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>
> mmalmi@cc.hut.fi wrote:
>> debug.log attached
>>
>>> That narrows it down a lot.  It didn't print any IRC activity in
>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>> be either in ConnectSocket or RecvUntil.
>>>
>>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>>
>>> Or you could run it in gdb and step through ThreadIRCSeed
>>> gdb --args bitcoin [switches]
>>> b ThreadIRCSeed
>>> run
>>> step
>>> or u to step over and up out of routines.
>>>
>>> mmalmi@cc.hut.fi wrote:
>>>> I get the error regardless of the getinfo. Commenting out    
>>>> ThreadIRCSeed fixed the problem.
>>>>
>>>>> Does it still do it if you didn't do getinfo?
>>>>>
>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>> them one at a time until it does it again.  Then we would know which
>>>>> thread the problem is in.
>>>>>
>>>>> net.cpp, under // Start threads
>>>>>   CreateThread(ThreadIRCSeed, NULL)
>>>>>   CreateThread(ThreadSocketHandler, NULL, true)
>>>>>   CreateThread(ThreadOpenConnections, NULL)
>>>>>   CreateThread(ThreadMessageHandler, NULL)
>>>>>
>>>>> init.cpp:
>>>>>   CreateThread(ThreadRPCServer, NULL);
>>>>>
>>>>> mmalmi@cc.hut.fi wrote:
>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>
>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>> what():  std::bad_alloc
>>>>>>
>>>>>>> Could you send me the debug.log?
>>>>>>>
>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but  
>>>>>>>>     didn't have much success yet. It always ends up taking  
>>>>>>>> all  the   system's memory and finally crashes. Could you  
>>>>>>>> please  send me   again  the latest 64 bit build of bitcoind,  
>>>>>>>> so I  can see if the  problem is  about my build?
>>>>>>>>
>>>>>>
>>>>>>
>>>>>>
>>>>
>>>>
>>>>
>>
>>
>>
```

---
<a id="c-malmi-184"></a>
### Context: Martti Malmi · 2010-03-05 00:09 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 05 Mar 2010 02:09:02 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-184>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 184)`

```text
Here's another test run debug.log I got when debugging with gdb. The  
program started eating memory after the debug line "irc 8" and within  
a few seconds crashed with "terminate called after throwing an  
instance of 'std::bad_alloc'".

> It's in RecvUntil, but I still can't see anything wrong with it.  The
> only thing I can think of is if the socket is receiving a spew of
> characters.
>
> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>
> mmalmi@cc.hut.fi wrote:
>> debug.log attached
>>
>>> That narrows it down a lot.  It didn't print any IRC activity in
>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>> be either in ConnectSocket or RecvUntil.
>>>
>>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>>
>>> Or you could run it in gdb and step through ThreadIRCSeed
>>> gdb --args bitcoin [switches]
>>> b ThreadIRCSeed
>>> run
>>> step
>>> or u to step over and up out of routines.
>>>
>>> mmalmi@cc.hut.fi wrote:
>>>> I get the error regardless of the getinfo. Commenting out    
>>>> ThreadIRCSeed fixed the problem.
>>>>
>>>>> Does it still do it if you didn't do getinfo?
>>>>>
>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>> them one at a time until it does it again.  Then we would know which
>>>>> thread the problem is in.
>>>>>
>>>>> net.cpp, under // Start threads
>>>>>   CreateThread(ThreadIRCSeed, NULL)
>>>>>   CreateThread(ThreadSocketHandler, NULL, true)
>>>>>   CreateThread(ThreadOpenConnections, NULL)
>>>>>   CreateThread(ThreadMessageHandler, NULL)
>>>>>
>>>>> init.cpp:
>>>>>   CreateThread(ThreadRPCServer, NULL);
>>>>>
>>>>> mmalmi@cc.hut.fi wrote:
>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>
>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>> what():  std::bad_alloc
>>>>>>
>>>>>>> Could you send me the debug.log?
>>>>>>>
>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but  
>>>>>>>>     didn't have much success yet. It always ends up taking  
>>>>>>>> all  the   system's memory and finally crashes. Could you  
>>>>>>>> please  send me   again  the latest 64 bit build of bitcoind,  
>>>>>>>> so I  can see if the  problem is  about my build?
>>>>>>>>
>>>>>>
>>>>>>
>>>>>>
>>>>
>>>>
>>>>
>>
>>
>>
```

---
<a id="m0265"></a>
### #0265 · 2010-03-05 00:42 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 05 Mar 2010 00:42:16 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-185>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 185)`

```text
It's in util.c ParseString.  I'm guessing the problem is incompatibility 
between the type "unsigned int" and the type of str.npos, which is 
size_type.

Try changing the two "unsigned int"s to "size_type".

old:
void ParseString(const string& str, char c, vector<string>& v)
{
     unsigned int i1 = 0;
     unsigned int i2;
     do
     {
         i2 = str.find(c, i1);
         v.push_back(str.substr(i1, i2-i1));
         i1 = i2+1;
     }
     while (i2 != str.npos);
}

new:
void ParseString(const string& str, char c, vector<string>& v)
{
     size_type i1 = 0;
     size_type i2;
     do
     {
         i2 = str.find(c, i1);
         v.push_back(str.substr(i1, i2-i1));
         i1 = i2+1;
     }
     while (i2 != str.npos);
}


mmalmi@cc.hut.fi wrote:
> Here's another test run debug.log I got when debugging with gdb. The 
> program started eating memory after the debug line "irc 8" and within a 
> few seconds crashed with "terminate called after throwing an instance of 
> 'std::bad_alloc'".
> 
>> It's in RecvUntil, but I still can't see anything wrong with it.  The
>> only thing I can think of is if the socket is receiving a spew of
>> characters.
>>
>> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>>
>> mmalmi@cc.hut.fi wrote:
>>> debug.log attached
>>>
>>>> That narrows it down a lot.  It didn't print any IRC activity in
>>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>>> be either in ConnectSocket or RecvUntil.
>>>>
>>>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>>>
>>>> Or you could run it in gdb and step through ThreadIRCSeed
>>>> gdb --args bitcoin [switches]
>>>> b ThreadIRCSeed
>>>> run
>>>> step
>>>> or u to step over and up out of routines.
>>>>
>>>> mmalmi@cc.hut.fi wrote:
>>>>> I get the error regardless of the getinfo. Commenting out   
>>>>> ThreadIRCSeed fixed the problem.
>>>>>
>>>>>> Does it still do it if you didn't do getinfo?
>>>>>>
>>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>>> them one at a time until it does it again.  Then we would know which
>>>>>> thread the problem is in.
>>>>>>
>>>>>> net.cpp, under // Start threads
>>>>>>   CreateThread(ThreadIRCSeed, NULL)
>>>>>>   CreateThread(ThreadSocketHandler, NULL, true)
>>>>>>   CreateThread(ThreadOpenConnections, NULL)
>>>>>>   CreateThread(ThreadMessageHandler, NULL)
>>>>>>
>>>>>> init.cpp:
>>>>>>   CreateThread(ThreadRPCServer, NULL);
>>>>>>
>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>>
>>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>>> what():  std::bad_alloc
>>>>>>>
>>>>>>>> Could you send me the debug.log?
>>>>>>>>
>>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but 
>>>>>>>>>     didn't have much success yet. It always ends up taking all  
>>>>>>>>> the   system's memory and finally crashes. Could you please  
>>>>>>>>> send me   again  the latest 64 bit build of bitcoind, so I  can 
>>>>>>>>> see if the  problem is  about my build?
>>>>>>>>>
>>>>>>>
>>>>>>>
>>>>>>>
>>>>>
>>>>>
>>>>>
>>>
>>>
>>>
> 
> 
> 
```

---
<a id="m0266"></a>
### #0266 · 2010-03-05 00:54 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 05 Mar 2010 00:54:40 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-186>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 186)`

```text
Actually, please try this instead, this is more correct:

void ParseString(const string& str, char c, vector<string>& v)
{
     string::size_type i1 = 0;
     string::size_type i2;
     loop
     {
         i2 = str.find(c, i1);
         if (i2 == str.npos)
         {
             v.push_back(str.substr(i1));
             return;
         }
         v.push_back(str.substr(i1, i2-i1));
         i1 = i2+1;
     }
}



Satoshi Nakamoto wrote:
> It's in util.c ParseString.  I'm guessing the problem is incompatibility 
> between the type "unsigned int" and the type of str.npos, which is 
> size_type.
> 
> Try changing the two "unsigned int"s to "size_type".
> 
> old:
> void ParseString(const string& str, char c, vector<string>& v)
> {
>     unsigned int i1 = 0;
>     unsigned int i2;
>     do
>     {
>         i2 = str.find(c, i1);
>         v.push_back(str.substr(i1, i2-i1));
>         i1 = i2+1;
>     }
>     while (i2 != str.npos);
> }
> 
> new:
> void ParseString(const string& str, char c, vector<string>& v)
> {
>     size_type i1 = 0;
>     size_type i2;
>     do
>     {
>         i2 = str.find(c, i1);
>         v.push_back(str.substr(i1, i2-i1));
>         i1 = i2+1;
>     }
>     while (i2 != str.npos);
> }
> 
> 
> mmalmi@cc.hut.fi wrote:
>> Here's another test run debug.log I got when debugging with gdb. The 
>> program started eating memory after the debug line "irc 8" and within 
>> a few seconds crashed with "terminate called after throwing an 
>> instance of 'std::bad_alloc'".
>>
>>> It's in RecvUntil, but I still can't see anything wrong with it.  The
>>> only thing I can think of is if the socket is receiving a spew of
>>> characters.
>>>
>>> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>>>
>>> mmalmi@cc.hut.fi wrote:
>>>> debug.log attached
>>>>
>>>>> That narrows it down a lot.  It didn't print any IRC activity in
>>>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>>>> be either in ConnectSocket or RecvUntil.
>>>>>
>>>>> Try it with the attached irc.cpp and net.cpp and send me the 
>>>>> debug.log.
>>>>>
>>>>> Or you could run it in gdb and step through ThreadIRCSeed
>>>>> gdb --args bitcoin [switches]
>>>>> b ThreadIRCSeed
>>>>> run
>>>>> step
>>>>> or u to step over and up out of routines.
>>>>>
>>>>> mmalmi@cc.hut.fi wrote:
>>>>>> I get the error regardless of the getinfo. Commenting out   
>>>>>> ThreadIRCSeed fixed the problem.
>>>>>>
>>>>>>> Does it still do it if you didn't do getinfo?
>>>>>>>
>>>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>>>> them one at a time until it does it again.  Then we would know which
>>>>>>> thread the problem is in.
>>>>>>>
>>>>>>> net.cpp, under // Start threads
>>>>>>>   CreateThread(ThreadIRCSeed, NULL)
>>>>>>>   CreateThread(ThreadSocketHandler, NULL, true)
>>>>>>>   CreateThread(ThreadOpenConnections, NULL)
>>>>>>>   CreateThread(ThreadMessageHandler, NULL)
>>>>>>>
>>>>>>> init.cpp:
>>>>>>>   CreateThread(ThreadRPCServer, NULL);
>>>>>>>
>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>>>
>>>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>>>> what():  std::bad_alloc
>>>>>>>>
>>>>>>>>> Could you send me the debug.log?
>>>>>>>>>
>>>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but 
>>>>>>>>>>     didn't have much success yet. It always ends up taking 
>>>>>>>>>> all  the   system's memory and finally crashes. Could you 
>>>>>>>>>> please  send me   again  the latest 64 bit build of bitcoind, 
>>>>>>>>>> so I  can see if the  problem is  about my build?
>>>>>>>>>>
>>>>>>>>
>>>>>>>>
>>>>>>>>
>>>>>>
>>>>>>
>>>>>>
>>>>
>>>>
>>>>
>>
>>
>>
> 
> 
```

---
<a id="c-malmi-187"></a>
### Context: Martti Malmi · 2010-03-05 01:33 UTC · Re: Bitcoind

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 05 Mar 2010 03:33:34 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-187>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 187)`

```text
Great! Works fine now.

> Actually, please try this instead, this is more correct:
>
> void ParseString(const string& str, char c, vector<string>& v)
> {
>     string::size_type i1 = 0;
>     string::size_type i2;
>     loop
>     {
>         i2 = str.find(c, i1);
>         if (i2 == str.npos)
>         {
>             v.push_back(str.substr(i1));
>             return;
>         }
>         v.push_back(str.substr(i1, i2-i1));
>         i1 = i2+1;
>     }
> }
>
>
>
> Satoshi Nakamoto wrote:
>> It's in util.c ParseString.  I'm guessing the problem is   
>> incompatibility between the type "unsigned int" and the type of   
>> str.npos, which is size_type.
>>
>> Try changing the two "unsigned int"s to "size_type".
>>
>> old:
>> void ParseString(const string& str, char c, vector<string>& v)
>> {
>>    unsigned int i1 = 0;
>>    unsigned int i2;
>>    do
>>    {
>>        i2 = str.find(c, i1);
>>        v.push_back(str.substr(i1, i2-i1));
>>        i1 = i2+1;
>>    }
>>    while (i2 != str.npos);
>> }
>>
>> new:
>> void ParseString(const string& str, char c, vector<string>& v)
>> {
>>    size_type i1 = 0;
>>    size_type i2;
>>    do
>>    {
>>        i2 = str.find(c, i1);
>>        v.push_back(str.substr(i1, i2-i1));
>>        i1 = i2+1;
>>    }
>>    while (i2 != str.npos);
>> }
>>
>>
>> mmalmi@cc.hut.fi wrote:
>>> Here's another test run debug.log I got when debugging with gdb.   
>>> The program started eating memory after the debug line "irc 8" and  
>>>  within a few seconds crashed with "terminate called after  
>>> throwing  an instance of 'std::bad_alloc'".
>>>
>>>> It's in RecvUntil, but I still can't see anything wrong with it.  The
>>>> only thing I can think of is if the socket is receiving a spew of
>>>> characters.
>>>>
>>>> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>>>>
>>>> mmalmi@cc.hut.fi wrote:
>>>>> debug.log attached
>>>>>
>>>>>> That narrows it down a lot.  It didn't print any IRC activity in
>>>>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>>>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>>>>> be either in ConnectSocket or RecvUntil.
>>>>>>
>>>>>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>>>>>
>>>>>> Or you could run it in gdb and step through ThreadIRCSeed
>>>>>> gdb --args bitcoin [switches]
>>>>>> b ThreadIRCSeed
>>>>>> run
>>>>>> step
>>>>>> or u to step over and up out of routines.
>>>>>>
>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>> I get the error regardless of the getinfo. Commenting out     
>>>>>>> ThreadIRCSeed fixed the problem.
>>>>>>>
>>>>>>>> Does it still do it if you didn't do getinfo?
>>>>>>>>
>>>>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>>>>> them one at a time until it does it again.  Then we would know which
>>>>>>>> thread the problem is in.
>>>>>>>>
>>>>>>>> net.cpp, under // Start threads
>>>>>>>>  CreateThread(ThreadIRCSeed, NULL)
>>>>>>>>  CreateThread(ThreadSocketHandler, NULL, true)
>>>>>>>>  CreateThread(ThreadOpenConnections, NULL)
>>>>>>>>  CreateThread(ThreadMessageHandler, NULL)
>>>>>>>>
>>>>>>>> init.cpp:
>>>>>>>>  CreateThread(ThreadRPCServer, NULL);
>>>>>>>>
>>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>>>>
>>>>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>>>>> what():  std::bad_alloc
>>>>>>>>>
>>>>>>>>>> Could you send me the debug.log?
>>>>>>>>>>
>>>>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>>>>> I tried debugging my build of bitcoind with ddd debugger,   
>>>>>>>>>>> but    didn't have much success yet. It always ends up   
>>>>>>>>>>> taking all  the   system's memory and finally crashes.   
>>>>>>>>>>> Could you please  send me   again  the latest 64 bit build  
>>>>>>>>>>>  of bitcoind, so I  can see if the  problem is  about my   
>>>>>>>>>>> build?
>>>>>>>>>>>
>>>>>>>>>
>>>>>>>>>
>>>>>>>>>
>>>>>>>
>>>>>>>
>>>>>>>
>>>>>
>>>>>
>>>>>
>>>
>>>
>>>
>>
>>
```

---
<a id="m0267"></a>
### #0267 · 2010-03-05 01:42 UTC · Re: Bitcoind

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 05 Mar 2010 01:42:00 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-188>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 188)`

```text
I confirmed that ParseString has this problem, and uploaded the fixed 
util.cpp to SVN.

string::npos == -1

Comparing unsigned int -1 (0xffffffff) with long unsigned int -1 
(0xffffffffffffffff) results in the unsigned int being promoted to 
64-bit, which is 0x00000000ffffffff != 0xffffffffffffffff.

mmalmi@cc.hut.fi wrote:
> Here's another test run debug.log I got when debugging with gdb. The 
> program started eating memory after the debug line "irc 8" and within a 
> few seconds crashed with "terminate called after throwing an instance of 
> 'std::bad_alloc'".
> 
>> It's in RecvUntil, but I still can't see anything wrong with it.  The
>> only thing I can think of is if the socket is receiving a spew of
>> characters.
>>
>> Try this irc.cpp.  debug.log may grow rapidly so be ready to kill it.
>>
>> mmalmi@cc.hut.fi wrote:
>>> debug.log attached
>>>
>>>> That narrows it down a lot.  It didn't print any IRC activity in
>>>> debug.log, so I guess it couldn't have gotten past the RecvUntil.
>>>> Eyeballing it I don't see anything obvious.  I guess it would have to
>>>> be either in ConnectSocket or RecvUntil.
>>>>
>>>> Try it with the attached irc.cpp and net.cpp and send me the debug.log.
>>>>
>>>> Or you could run it in gdb and step through ThreadIRCSeed
>>>> gdb --args bitcoin [switches]
>>>> b ThreadIRCSeed
>>>> run
>>>> step
>>>> or u to step over and up out of routines.
>>>>
>>>> mmalmi@cc.hut.fi wrote:
>>>>> I get the error regardless of the getinfo. Commenting out   
>>>>> ThreadIRCSeed fixed the problem.
>>>>>
>>>>>> Does it still do it if you didn't do getinfo?
>>>>>>
>>>>>> You could comment out the CreateThreads listed below, then re-enable
>>>>>> them one at a time until it does it again.  Then we would know which
>>>>>> thread the problem is in.
>>>>>>
>>>>>> net.cpp, under // Start threads
>>>>>>   CreateThread(ThreadIRCSeed, NULL)
>>>>>>   CreateThread(ThreadSocketHandler, NULL, true)
>>>>>>   CreateThread(ThreadOpenConnections, NULL)
>>>>>>   CreateThread(ThreadMessageHandler, NULL)
>>>>>>
>>>>>> init.cpp:
>>>>>>   CreateThread(ThreadRPCServer, NULL);
>>>>>>
>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>> Here goes. I forgot to mention the crash error message:
>>>>>>>
>>>>>>> terminate called after throwing an instance of 'std::bad_alloc'
>>>>>>> what():  std::bad_alloc
>>>>>>>
>>>>>>>> Could you send me the debug.log?
>>>>>>>>
>>>>>>>> mmalmi@cc.hut.fi wrote:
>>>>>>>>> I tried debugging my build of bitcoind with ddd debugger, but 
>>>>>>>>>     didn't have much success yet. It always ends up taking all  
>>>>>>>>> the   system's memory and finally crashes. Could you please  
>>>>>>>>> send me   again  the latest 64 bit build of bitcoind, so I  can 
>>>>>>>>> see if the  problem is  about my build?
>>>>>>>>>
>>>>>>>
>>>>>>>
>>>>>>>
>>>>>
>>>>>
>>>>>
>>>
>>>
>>>
> 
> 
> 
```

---
<a id="m0269"></a>
### #0269 · 2010-03-06 06:39 UTC · Blog

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Sat, 06 Mar 2010 06:39:53 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-189>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 189)`

```text
There's a blog writer who wants to write a story about Bitcoin, but I 
don't have time right now to answer his questions.  Would you be 
interested in answering his questions if I refer him to you?  We might 
get a good link out of it.

The blog is
http://themonetaryfuture.blogspot.com
```

---
<a id="c-malmi-190"></a>
### Context: Martti Malmi · 2010-03-07 00:46 UTC · Re: Blog

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 07 Mar 2010 02:46:35 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-190>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 190)`

```text
Yes, I could do that.

> There's a blog writer who wants to write a story about Bitcoin, but I
> don't have time right now to answer his questions.  Would you be
> interested in answering his questions if I refer him to you?  We might
> get a good link out of it.
>
> The blog is
> http://themonetaryfuture.blogspot.com
```

---
<a id="c-malmi-191"></a>
### Context: Martti Malmi · 2010-05-14 06:16 UTC · Status update

- **From:** mmalmi@cc.hut.fi
- **To:** satoshin@gmx.com
- **Date as recorded:** `Fri, 14 May 2010 09:16:52 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-191>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 191)`

```text
Hi!

How are you doing? Haven't seen you around in a while.

I've been at full-time work lately, and will be until the end of June,  
so I haven't had that much time to work with Bitcoin or my exchange  
service. I have a working beta of my service though, and a few weeks  
ago made my first transaction: sold 10,000 btc for 20 euros via EU  
bank transfer. Maybe I can make it public soon.

I divided the forum into 6 boards, which are Bitcoin Discussion,  
Development & Technical Discussion, Technical support, Economics,  
Marketplace and Trading Discussion. Hope this is ok?

I also added a page "Trade" on the bitcoin.org site, where  
btc-accepting services are listed. It's nice to see that there are  
already useful services that accept btc.

The community has been growing nicely. We've had around 10-20 people  
and active discussion at #bitcoin-dev lately.

It would be nice to get the daemon-able binaries to SF.net. We have  
some skilled programmers in the community now, so maybe we can finish  
the JSON API functions if you don't have time to.

Best regards.
```

---
<a id="m0278"></a>
### #0278 · 2010-05-16 19:12 UTC · Re: Status update

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sun, 16 May 2010 20:12:21 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-192>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 192)`

```text
I've also been busy with other things for the last month and a half.  I 
just now downloaded my e-mail since the beginning of April.  I mostly 
have things sorted and should be back to Bitcoin shortly.  Glad that 
you've been handling things in my absence.  Congrats on your first 
transaction!

As I recall, the code was nearly ready for a 0.3 release.  I think all 
it needed was a little testing time and to install the new icon xpm.

The JSON API functions are complete.  I wanted to take another fresh 
look at them in case I think of any better function names before 
committing.  I ought to write some sample code showing the proper way to 
use them, particularly with polling for received transactions.  When I 
left off, I was thinking about bolting a payment mechanism onto a free 
upload server software as an example.  It would make sense to actually 
build one practical application with the API before releasing it.  You 
don't realise the problems with an API until you actually try to use it.

mmalmi@cc.hut.fi wrote:
> Hi!
> 
> How are you doing? Haven't seen you around in a while.
> 
> I've been at full-time work lately, and will be until the end of June, 
> so I haven't had that much time to work with Bitcoin or my exchange 
> service. I have a working beta of my service though, and a few weeks ago 
> made my first transaction: sold 10,000 btc for 20 euros via EU bank 
> transfer. Maybe I can make it public soon.
> 
> I divided the forum into 6 boards, which are Bitcoin Discussion, 
> Development & Technical Discussion, Technical support, Economics, 
> Marketplace and Trading Discussion. Hope this is ok?
> 
> I also added a page "Trade" on the bitcoin.org site, where btc-accepting 
> services are listed. It's nice to see that there are already useful 
> services that accept btc.
> 
> The community has been growing nicely. We've had around 10-20 people and 
> active discussion at #bitcoin-dev lately.
> 
> It would be nice to get the daemon-able binaries to SF.net. We have some 
> skilled programmers in the community now, so maybe we can finish the 
> JSON API functions if you don't have time to.
> 
> Best regards.
> 
```

---
<a id="m0321"></a>
### #0321 · 2010-06-22 17:36 UTC · 0.3.0 rc1 quickie download link

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 22 Jun 2010 18:36:22 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-193>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 193)`

```text
If bandwidth is a problem, delete my link in the "0.3 almost ready" 
thread.  I just don't want to upload it to sourceforge for a quickie 
share for a day or two, possibly taking it down immediately if there's a 
bug.  Sourceforge has a policy of not allowing removal of files once 
they're added, and it's a pain to upload to.  I'll delete the file once 
the release is ready.

BTW, it's looking like I may be able to get us some money soon to cover 
web host costs, back your exchange service, etc, in the form of cash in 
the mail.  Can you receive it and act as the project's treasurer?
```

---
<a id="c-malmi-194"></a>
### Context: Martti Malmi · 2010-06-22 18:51 UTC · Re: 0.3.0 rc1 quickie download link

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 22 Jun 2010 21:51:21 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-194>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 194)`

```text
> If bandwidth is a problem, delete my link in the "0.3 almost ready"
> thread.  I just don't want to upload it to sourceforge for a quickie
> share for a day or two, possibly taking it down immediately if there's
> a bug.  Sourceforge has a policy of not allowing removal of files once
> they're added, and it's a pain to upload to.  I'll delete the file once
> the release is ready.

Ok, I'll monitor it. Bandwidth hasn't been a problem so far - it's  
been about 2 GB (0.5 dollars) per month at most. Other costs are about  
15$ a month.

> BTW, it's looking like I may be able to get us some money soon to cover
> web host costs, back your exchange service, etc, in the form of cash in
> the mail.  Can you receive it and act as the project's treasurer?

That would be nice, I can do it. Sending cash in the mail may have its  
risks, but maybe it's still the best anonymous option. We can also ask  
for donations in BTC on the forum.
```

---
<a id="m0327"></a>
### #0327 · 2010-06-23 20:33 UTC · Re: donation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 23 Jun 2010 21:33:57 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-195>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 195)`

```text
>> BTW, it's looking like I may be able to get us some money soon to cover
>> web host costs, back your exchange service, etc, in the form of cash in
>> the mail.  Can you receive it and act as the project's treasurer?
> 
> That would be nice, I can do it. Sending cash in the mail may have its 
> risks, but maybe it's still the best anonymous option. We can also ask 
> for donations in BTC on the forum.

I got a donation offer for $2000 USD.  I need to get your postal mailing 
address to have him send to.  And yes, he wants to remain anonymous, so 
please keep the envelope's origin private.
```

---
<a id="c-malmi-196"></a>
### Context: Martti Malmi · 2010-06-25 05:55 UTC · Re: donation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 25 Jun 2010 08:55:14 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-196>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 196)`

```text
You can give this address:

Martti Malmi
[postal address removed from this copy]
Finland

>>> BTW, it's looking like I may be able to get us some money soon to cover
>>> web host costs, back your exchange service, etc, in the form of cash in
>>> the mail.  Can you receive it and act as the project's treasurer?
>>
>> That would be nice, I can do it. Sending cash in the mail may have   
>> its risks, but maybe it's still the best anonymous option. We can   
>> also ask for donations in BTC on the forum.
>
> I got a donation offer for $2000 USD.  I need to get your postal
> mailing address to have him send to.  And yes, he wants to remain
> anonymous, so please keep the envelope's origin private.
```

---
<a id="m0352"></a>
### #0352 · 2010-07-06 02:59 UTC · Anonymous, homepage changes

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 06 Jul 2010 03:59:57 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-197>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 197)`

```text
I think we should de-emphasize the anonymous angle.  With the popularity 
of bitcoin addresses instead of sending by IP, we can't give the 
impression it's automatically anonymous.  It's possible to be 
pseudonymous, but you have to be careful.  If someone digs through the 
transaction history and starts exposing information people thought was 
anonymous, the backlash will be much worse if we haven't prepared 
expectations by warning in advance that you have to take precautions if 
you really want to make that work.  Like Tor says, "Tor does not 
magically encrypt all of your Internet activities.  Understand what Tor 
does and does not do for you."

Also, anonymous sounds a bit shady.  I think the people who want 
anonymous will still figure it out without us trumpeting it.

I made some changes to the bitcoin.org homepage.  It's not really 
crucial to update the translations.  I tend to keep editing and 
correcting for some time afterwards, so if they want to update, they 
should wait.

I removed the word "anonymous", and the sentence about "anonymity 
means", although you worded it so carefully "...CAN be kept hidden..." 
it was a shame to remove it.

Instead, I added Tor instructions at the bottom, with instructions for 
how to stay anonymous (pseudonymous) directly after the Tor 
instructions: "If you want to remain anonymous (pseudonymous, really), 
be careful not to reveal any information linking your bitcoin addresses 
to your identity, and use a new bitcoin address for each payment you 
receive."

It helps that it can now seed automatically through Tor.

Even though it doesn't say anonymous until the bottom, I think anonymous 
seekers would already suspect it based on all the other attributes like 
no central authority to take your ID info and the way bitcoin addresses 
look.
```

---
<a id="m0353"></a>
### #0353 · 2010-07-06 18:03 UTC · 0.3.0 released

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 06 Jul 2010 19:03:50 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-198>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 198)`

```text
I uploaded 0.3.0 beta to sourceforge and updated the links on 
bitcoin.org.  I still need to post the announcement message on the forum 
and mailing list.  Here's what I've prepared:

Announcing version 0.3 of Bitcoin, the P2P cryptocurrency!  Bitcoin is a 
digital currency using cryptography and a distributed network to replace 
the need for a trusted central server.  Escape the arbitrary inflation 
risk of centrally managed currencies!  Bitcoin's total circulation is 
limited to 21 million coins.  The coins are gradually being released to 
the networks nodes based on the CPU power they contribute.  You can get 
a share of them just by installing the software and contributing your 
idle CPU time.

What's new:
- Command line and JSON-RPC control
- Includes a daemon version without GUI
- Tabs for sent and received transactions
- 20% faster hashing
- Hashmeter performance display
- Mac OS X version (thanks to Laszlo)
- German, Dutch and Italian translations (thanks to DataWraith, Xunie 
and Joozero)
```

---
<a id="m0355"></a>
### #0355 · 2010-07-06 18:40 UTC · Re: 0.3.0 released

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 06 Jul 2010 19:40:11 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-199>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 199)`

```text
Actually, "tabs for sent and received transactions" sounds really 
immature if it doesn't have that already.  "Transaction filter tabs" 
sounds better.

I'm still editing it a little more and then I'll e-mail it to 
bitcoin-list and send it to the cryptography list.

"Get it at http://www.bitcoin.org or read the forum to find out more."

Satoshi Nakamoto wrote:
> I uploaded 0.3.0 beta to sourceforge and updated the links on 
> bitcoin.org.  I still need to post the announcement message on the forum 
> and mailing list.  Here's what I've prepared:
> 
> Announcing version 0.3 of Bitcoin, the P2P cryptocurrency!  Bitcoin is a 
> digital currency using cryptography and a distributed network to replace 
> the need for a trusted central server.  Escape the arbitrary inflation 
> risk of centrally managed currencies!  Bitcoin's total circulation is 
> limited to 21 million coins.  The coins are gradually being released to 
> the networks nodes based on the CPU power they contribute.  You can get 
> a share of them just by installing the software and contributing your 
> idle CPU time.
> 
> What's new:
> - Command line and JSON-RPC control
> - Includes a daemon version without GUI
> - Tabs for sent and received transactions
> - 20% faster hashing
> - Hashmeter performance display
> - Mac OS X version (thanks to Laszlo)
> - German, Dutch and Italian translations (thanks to DataWraith, Xunie 
> and Joozero)
> 
```

---
<a id="m0357"></a>
### #0357 · 2010-07-06 21:53 UTC · [bitcoin-list] Bitcoin 0.3 released!

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** bitcoin-list@lists.sourceforge.net
- **Date as recorded:** `Tue, 06 Jul 2010 22:53:07 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-200>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 200)`

```text
Announcing version 0.3 of Bitcoin, the P2P cryptocurrency!  Bitcoin is a 
digital currency using cryptography and a distributed network to replace 
the need for a trusted central server.  Escape the arbitrary inflation 
risk of centrally managed currencies!  Bitcoin's total circulation is 
limited to 21 million coins.  The coins are gradually released to the 
network's nodes based on the CPU power they contribute, so you can get a 
share of them by contributing your idle CPU time.

What's new:
- Command line and JSON-RPC control
- Includes a daemon version without GUI
- Transaction filter tabs
- 20% faster hashing
- Hashmeter performance display
- Mac OS X version (thanks to Laszlo)
- German, Dutch and Italian translations (thanks to DataWraith, Xunie 
and Joozero)

Get it at www.bitcoin.org, and read the forum to find out more.


------------------------------------------------------------------------------
This SF.net email is sponsored by Sprint
What will you do first with EVO, the first 4G phone?
Visit sprint.com/first -- http://p.sf.net/sfu/sprint-com-first
_______________________________________________
bitcoin-list mailing list
bitcoin-list@lists.sourceforge.net
https://lists.sourceforge.net/lists/listinfo/bitcoin-list
```

---
<a id="c-malmi-201"></a>
### Context: Martti Malmi · 2010-07-06 22:17 UTC · Re: Anonymous, homepage changes

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 07 Jul 2010 01:17:54 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-201>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 201)`

```text
Ok, that sounds reasonable.

> I think we should de-emphasize the anonymous angle.  With the
> popularity of bitcoin addresses instead of sending by IP, we can't give
> the impression it's automatically anonymous.  It's possible to be
> pseudonymous, but you have to be careful.  If someone digs through the
> transaction history and starts exposing information people thought was
> anonymous, the backlash will be much worse if we haven't prepared
> expectations by warning in advance that you have to take precautions if
> you really want to make that work.  Like Tor says, "Tor does not
> magically encrypt all of your Internet activities.  Understand what Tor
> does and does not do for you."
>
> Also, anonymous sounds a bit shady.  I think the people who want
> anonymous will still figure it out without us trumpeting it.
>
> I made some changes to the bitcoin.org homepage.  It's not really
> crucial to update the translations.  I tend to keep editing and
> correcting for some time afterwards, so if they want to update, they
> should wait.
>
> I removed the word "anonymous", and the sentence about "anonymity
> means", although you worded it so carefully "...CAN be kept hidden..."
> it was a shame to remove it.
>
> Instead, I added Tor instructions at the bottom, with instructions for
> how to stay anonymous (pseudonymous) directly after the Tor
> instructions: "If you want to remain anonymous (pseudonymous, really),
> be careful not to reveal any information linking your bitcoin addresses
> to your identity, and use a new bitcoin address for each payment you
> receive."
>
> It helps that it can now seed automatically through Tor.
>
> Even though it doesn't say anonymous until the bottom, I think
> anonymous seekers would already suspect it based on all the other
> attributes like no central authority to take your ID info and the way
> bitcoin addresses look.
```

---
<a id="m0378"></a>
### #0378 · 2010-07-14 21:52 UTC · Fwd: Re: bitcoin!!!!

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Wed, 14 Jul 2010 22:52:46 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-202>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 202)`

```text
I see the interior pages of the old sourceforge wiki are still up, 
though the homepage forwards.


-------- Original Message --------
Subject: Re: bitcoin!!!!
Date: Wed, 14 Jul 2010 10:56:21 -0400
From: Sam <samm@sammaloney.com>
To: Satoshi Nakamoto <satoshin@gmx.com>
References: <201004111508.52168.samm@sammaloney.com> 
<201007111859.29171.samm@sammaloney.com> <4C3DCD97.8030003@gmx.com>

It was an old FAQ on sourceforge that had been linked from slashdot (on a
highly visible comment). people were going there because bitcoin.org was 
down
for a while.

http://bitcoin.sourceforge.net/wiki/index.php?page=FAQ

Probably not an issue anymore, but might be a good idea to delete or update
that wiki page.

> I don't see any 0.1.5 download links on the FAQ.  Do you mean
> bitcoin.org/faq?  Is it on one of the other languages?  Or maybe someone
> else fixed it already.
> 
> > Anyways, I write to you now to let you know you must update the FAQ
> > immediately. It points to 0.15 of bitcoin for download. You must update
> > it to 0.30, as it is slashdotted!
> 
```

---
<a id="m0385"></a>
### #0385 · 2010-07-15 17:41 UTC · bitcoin.org drupal users

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 15 Jul 2010 18:41:10 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-203>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 203)`

```text
Is it possible for the translators (at least the more trusted ones) to 
have user accounts on drupal so they can update their translated text 
directly?  The user accounts on drupal appear to be pretty weak.  I 
created a satoshi account and it can't even edit the side bar stuff, 
just the main text of pages.  I don't think user accounts can access any 
of the admin stuff.  Do you think it's safe, or do you feel insecure 
about doing that?  If you're worried, maybe there's a way to lock just 
the english version of the homepage.

It would be nice if when I need to make changes to the homepage, I could 
enlist someone like Xunie to do the rote work of reflecting it to all 
the translations instead of having to do all that work myself.  (many 
light changes don't require understanding the language to fix the 
translated pages)
```

---
<a id="m0386"></a>
### #0386 · 2010-07-15 17:43 UTC · Fwd: Please update the bitcoin FAQ so new member can have the right info

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 15 Jul 2010 18:43:55 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-204>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 204)`

```text
-------- Original Message --------
Subject: 	Please update the bitcoin FAQ so new member can have the right
info
Date: 	Mon, 12 Jul 2010 14:13:20 -0700
From: 	Jim Nguyen <jimmy.winn@gmail.com>
To: 	satoshin@gmx.com



Hi,

In the FAQ of bitcoin.org <http://bitcoin.org> the backing up of the
wallet had old instructions, right?  Should it just be to back up
wallat.dat instead of the entire folder???  See below.


"How do I backup my wallet?

Your data is stored in the directory ''%appdata%\Bitcoin'', which is
typically:

  Windows XP:
    C:\Documents and Settings\username\Application Data\Bitcoin
  Windows Vista:
    C:\Users\username\AppData\Roaming\Bitcoin

It’s recommended that you stop Bitcoin before backing it up to make sure
the backup will be correct."
```

---
<a id="m0392"></a>
### #0392 · 2010-07-15 20:00 UTC · bitcoin.org server

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 15 Jul 2010 21:00:12 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-205>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 205)`

```text
You did some research when choosing hosting, this was a well chosen one, 
right?  It seems like it would be a tremendous hassle to change, and 
we've had good luck with this one.  Cheaper will usually have some 
offsetting drawback in quality.

I wonder if that extra memory is just disk cache or something.

I take it you haven't received anything from that donor yet?  He seemed 
pretty certain he was going to send it, maybe more.  (if you get 
anything, we need to keep private for him the fact that we got a donation)
```

---
<a id="c-malmi-206"></a>
### Context: Martti Malmi · 2010-07-17 01:27 UTC · Re: bitcoin.org drupal users

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sat, 17 Jul 2010 04:27:38 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-206>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 206)`

```text
Yes, we could give accounts to trusted translators. I haven't found a  
way to give them edit permissions to only one page, but they can be  
forced to create a new revision with every page change they make, and  
not be allowed to delete revisions. Xunie would be the first on the  
list I'd give an account. :)

> Is it possible for the translators (at least the more trusted ones) to
> have user accounts on drupal so they can update their translated text
> directly?  The user accounts on drupal appear to be pretty weak.  I
> created a satoshi account and it can't even edit the side bar stuff,
> just the main text of pages.  I don't think user accounts can access
> any of the admin stuff.  Do you think it's safe, or do you feel
> insecure about doing that?  If you're worried, maybe there's a way to
> lock just the english version of the homepage.
>
> It would be nice if when I need to make changes to the homepage, I
> could enlist someone like Xunie to do the rote work of reflecting it to
> all the translations instead of having to do all that work myself.
> (many light changes don't require understanding the language to fix the
> translated pages)
```

---
<a id="c-malmi-207"></a>
### Context: Martti Malmi · 2010-07-17 01:33 UTC · Re: Fwd: Re: bitcoin!!!!

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sat, 17 Jul 2010 04:33:46 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-207>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 207)`

```text
Relocated the old site to /oldsite, now there's only the redirection.

> I see the interior pages of the old sourceforge wiki are still up,
> though the homepage forwards.
>
>
> -------- Original Message --------
> Subject: Re: bitcoin!!!!
> Date: Wed, 14 Jul 2010 10:56:21 -0400
> From: Sam <samm@sammaloney.com>
> To: Satoshi Nakamoto <satoshin@gmx.com>
> References: <201004111508.52168.samm@sammaloney.com>
> <201007111859.29171.samm@sammaloney.com> <4C3DCD97.8030003@gmx.com>
>
> It was an old FAQ on sourceforge that had been linked from slashdot (on a
> highly visible comment). people were going there because bitcoin.org was down
> for a while.
>
> http://bitcoin.sourceforge.net/wiki/index.php?page=FAQ
>
> Probably not an issue anymore, but might be a good idea to delete or update
> that wiki page.
>
>> I don't see any 0.1.5 download links on the FAQ.  Do you mean
>> bitcoin.org/faq?  Is it on one of the other languages?  Or maybe someone
>> else fixed it already.
>>
>>> Anyways, I write to you now to let you know you must update the FAQ
>>> immediately. It points to 0.15 of bitcoin for download. You must update
>>> it to 0.30, as it is slashdotted!
>>
```

---
<a id="c-malmi-208"></a>
### Context: Martti Malmi · 2010-07-17 23:21 UTC · Fwd: bitcoin hosting

- **From:** mmalmi@cc.hut.fi
- **To:** satoshin@gmx.com
- **Date as recorded:** `Sun, 18 Jul 2010 02:21:45 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-208>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 208)`

```text
Rackspace has very good support, good backend, good connections and  
nicely scaling cloud based virtual servers. I got this offer from  
Thufir:

-----
Hi Sirius,

Check out www.citrusdesignstudio.com. You will see through the portfolio that
I am a real business with many clients.

That is my business that I provide managed hosting through.
I also do unmanaged VPSes.

Normally I would charge $15/mo for 512MB.
I will do it for $10/mo for you.

To see my pricing, go to www.linnode.com. I match everything they have except
their great panel -- you have to email or call my people.

I provide VPS services normally for 3/4ths the posted cost on linnode.com.
(Rackspace is even more expensive.)

I will do it for 1/2 of linnode's price for you.

It scales linerally just like linnodes, so for 2048 MB of memory, I would
charge $40, etc.

Later!
-----

That would be worth considering, if they have good datacenters and  
connections. $10 / month is about $20 less than what Rackspace costs.  
On the other hand, Rackspace prices are no problem if the donation is  
to arrive.
```

---
<a id="m0434"></a>
### #0434 · 2010-07-18 15:23 UTC · wiki

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Sun, 18 Jul 2010 16:23:21 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-209>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 209)`

```text
http://www.bitcoin.org/smf/index.php?topic=393.msg3785#msg3785

AndrewBuck:
...

EDIT:  The wiki doesn't seem to be sending the registration e-mail so I 
can log in to edit, is there some problem with the server or something?

-Buck
```

---
<a id="m0433"></a>
### #0433 · 2010-07-18 15:23 UTC · Re: Fwd: bitcoin hosting

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sun, 18 Jul 2010 16:23:10 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-210>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 210)`

```text
Please promise me you won't make a switch now.  The last thing we need 
is switchover hassle on top of the slashdot flood of work we've got now. 
  I'm losing my mind there are so many things that need to be done.

Also, it would suck to be on a smaller, less reliable host just to save 
a measly $20.

I will try to think of a polite way to ask the donor if he sent it, but 
right now there are other higher priority things that are going to bump 
even that for a few days.

Would a donation of bitcoins help in the short term?

mmalmi@cc.hut.fi wrote:
> Rackspace has very good support, good backend, good connections and 
> nicely scaling cloud based virtual servers. I got this offer from Thufir:
> 
> -----
> Hi Sirius,
> 
> Check out www.citrusdesignstudio.com. You will see through the portfolio 
> that
> I am a real business with many clients.
> 
> That is my business that I provide managed hosting through.
> I also do unmanaged VPSes.
> 
> Normally I would charge $15/mo for 512MB.
> I will do it for $10/mo for you.
> 
> To see my pricing, go to www.linnode.com. I match everything they have 
> except
> their great panel -- you have to email or call my people.
> 
> I provide VPS services normally for 3/4ths the posted cost on linnode.com.
> (Rackspace is even more expensive.)
> 
> I will do it for 1/2 of linnode's price for you.
> 
> It scales linerally just like linnodes, so for 2048 MB of memory, I would
> charge $40, etc.
> 
> Later!
> -----
> 
> That would be worth considering, if they have good datacenters and 
> connections. $10 / month is about $20 less than what Rackspace costs. On 
> the other hand, Rackspace prices are no problem if the donation is to 
> arrive.
> 
```

---
<a id="c-malmi-211"></a>
### Context: Martti Malmi · 2010-07-18 23:51 UTC · Re: Fwd: bitcoin hosting

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 19 Jul 2010 02:51:11 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-211>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 211)`

```text
Ok, I won't switch it. Donations in Bitcoin are helpful and can be  
sent to 14EXchS9j3AAfim6mL4jtw6VWMosSUiG5U.

> Please promise me you won't make a switch now.  The last thing we need
> is switchover hassle on top of the slashdot flood of work we've got
> now.  I'm losing my mind there are so many things that need to be done.
>
> Also, it would suck to be on a smaller, less reliable host just to save
> a measly $20.
>
> I will try to think of a polite way to ask the donor if he sent it, but
> right now there are other higher priority things that are going to bump
> even that for a few days.
>
> Would a donation of bitcoins help in the short term?
>
> mmalmi@cc.hut.fi wrote:
>> Rackspace has very good support, good backend, good connections and  
>>  nicely scaling cloud based virtual servers. I got this offer from   
>> Thufir:
>>
>> -----
>> Hi Sirius,
>>
>> Check out www.citrusdesignstudio.com. You will see through the   
>> portfolio that
>> I am a real business with many clients.
>>
>> That is my business that I provide managed hosting through.
>> I also do unmanaged VPSes.
>>
>> Normally I would charge $15/mo for 512MB.
>> I will do it for $10/mo for you.
>>
>> To see my pricing, go to www.linnode.com. I match everything they   
>> have except
>> their great panel -- you have to email or call my people.
>>
>> I provide VPS services normally for 3/4ths the posted cost on linnode.com.
>> (Rackspace is even more expensive.)
>>
>> I will do it for 1/2 of linnode's price for you.
>>
>> It scales linerally just like linnodes, so for 2048 MB of memory, I would
>> charge $40, etc.
>>
>> Later!
>> -----
>>
>> That would be worth considering, if they have good datacenters and   
>> connections. $10 / month is about $20 less than what Rackspace   
>> costs. On the other hand, Rackspace prices are no problem if the   
>> donation is to arrive.
>>
```

---
<a id="c-malmi-212"></a>
### Context: Martti Malmi · 2010-07-21 20:33 UTC · Donation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 21 Jul 2010 23:33:18 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-212>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 212)`

```text
Good news: I received the donation of $3600. At least the hosting  
costs are no problem anymore.

What do you think of the idea to offer rewards of $100-200 to the  
first 5-10 established companies that start accepting Bitcoin? We'd  
also assign them a dedicated support person to help with integration.  
I have companies like prq.se, ipredator.se, relakks.com or  
perfect-privacy.com in mind. We could also make the offer public.
```

---
<a id="m0449"></a>
### #0449 · 2010-07-21 22:28 UTC · Re: Donation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 21 Jul 2010 23:28:33 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-213>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 213)`

```text
mmalmi@cc.hut.fi wrote:
> Good news: I received the donation of $3600. At least the hosting costs 
> are no problem anymore.

That's great!  I'll let him know it was received and thank him.

It might be a long time before we get another donation like that, we 
should save a lot of it.

Spend what you need on hosting.  Email me a simple accounting when you 
take out money for expenses, like:
    -$60 rackspace monthly
   $2540 balance


> What do you think of the idea to offer rewards of $100-200 to the first 
> 5-10 established companies that start accepting Bitcoin? We'd also 
> assign them a dedicated support person to help with integration. I have 
> companies like prq.se, ipredator.se, relakks.com or perfect-privacy.com 
> in mind. We could also make the offer public.

$100-200 is chump change if they're a serious company, it would only 
make us sound small.

What they need most is confidence they can convert it to fiat currency. 
  That VOIP company essentially said so in a recent post.  The best 
thing we can do is make sure there's cash available to cash out and 
support and steady the conversion rate.

The money is leveraged better that way too.  Theoretically, imagine 10 
businesses have their eye on a $100 bill being offered for bitcoins, but 
don't actually cash out because they know it's there if they need it. 
That one $100 bill allowed 10 different people to act like their 5000 
bitcoins were equivalent to $100.

I think we should allocate $1000 at this point to your exchange.
```

---
<a id="c-malmi-214"></a>
### Context: Martti Malmi · 2010-07-23 04:41 UTC · Re: Donation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 23 Jul 2010 07:41:11 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-214>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 214)`

```text
> Spend what you need on hosting.  Email me a simple accounting when you
> take out money for expenses, like:
>    -$60 rackspace monthly
>   $2540 balance

Ok.

>> What do you think of the idea to offer rewards of $100-200 to the   
>> first 5-10 established companies that start accepting Bitcoin? We'd  
>>  also assign them a dedicated support person to help with   
>> integration. I have companies like prq.se, ipredator.se,   
>> relakks.com or perfect-privacy.com in mind. We could also make the   
>> offer public.
>
> $100-200 is chump change if they're a serious company, it would only
> make us sound small.
>
> What they need most is confidence they can convert it to fiat currency.
>  That VOIP company essentially said so in a recent post.  The best
> thing we can do is make sure there's cash available to cash out and
> support and steady the conversion rate.
>
> The money is leveraged better that way too.  Theoretically, imagine 10
> businesses have their eye on a $100 bill being offered for bitcoins,
> but don't actually cash out because they know it's there if they need
> it. That one $100 bill allowed 10 different people to act like their
> 5000 bitcoins were equivalent to $100.
>
> I think we should allocate $1000 at this point to your exchange.

Alright, I'll add $1000 dollars to the exchange reserves. That way I  
can offer more stable pricing.

A week ago somebody bought coins with 1000 €. That was probably meant  
as a donation to some extent, since 1000 € would have bought him a lot  
more coins at bitcoinmarket.com than at my service.
```

---
<a id="m0451"></a>
### #0451 · 2010-07-23 15:59 UTC · Re: Donation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 23 Jul 2010 16:59:42 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-215>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 215)`

```text
>> I think we should allocate $1000 at this point to your exchange.
> 
> Alright, I'll add $1000 dollars to the exchange reserves. That way I can 
> offer more stable pricing.
> 
> A week ago somebody bought coins with 1000 €. That was probably meant as 
> a donation to some extent, since 1000 € would have bought him a lot more 
> coins at bitcoinmarket.com than at my service.

Interesting, so how is the balance between purchases of coins and cash 
going?

Btw, are you able to use my builds of bitcoind on your host, or do you 
have to build it yourself?
```

---
<a id="c-malmi-216"></a>
### Context: Martti Malmi · 2010-07-24 04:32 UTC · Re: Donation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sat, 24 Jul 2010 07:32:37 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-216>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 216)`

```text
> Interesting, so how is the balance between purchases of coins and cash going?

About +1000€ (plus the $1000) and -40000 BTC since when I started. I  
should have set the initial BTC price higher, it was only 1€ / 1000  
BTC in the beginning.

> Btw, are you able to use my builds of bitcoind on your host, or do you
> have to build it yourself?

I had to build it myself. It had the same problem that has been  
reported on the forums: /usr/lib/libstdc++.so.6: version  
`GLIBCXX_3.4.11' not found.
```

---
<a id="m0463"></a>
### #0463 · 2010-07-24 14:38 UTC · Re: Donation

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Sat, 24 Jul 2010 15:38:53 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-217>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 217)`

```text
> A week ago somebody bought coins with 1000 €. That was probably meant as 
> a donation to some extent, since 1000 € would have bought him a lot more 
> coins at bitcoinmarket.com than at my service.

They probably couldn't have gotten that large of a trade on 
bitcoinmarket.com.
```

---
<a id="m0477"></a>
### #0477 · 2010-07-26 18:22 UTC · Re: /usr/lib/libstdc++.so.6: version `GLIBCXX_3.4.11'

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Mon, 26 Jul 2010 19:22:08 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-218>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 218)`

```text
>> Btw, are you able to use my builds of bitcoind on your host, or do you
>> have to build it yourself?
> 
> I had to build it myself. It had the same problem that has been reported 
> on the forums: /usr/lib/libstdc++.so.6: version `GLIBCXX_3.4.11' not found.

Wish I could figure out how to fix that.  What version of GLIBCXX does 
your system have?

Make sure you upgrade to Bitcoin 0.3.3 as soon as possible.
```

---
<a id="m0488"></a>
### #0488 · 2010-07-29 02:18 UTC · Forum e-mail notifications and PBL blacklist and wiki registration

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 29 Jul 2010 03:18:56 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-219>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 219)`

http://www.bitcoin.org/smf/index.php?topic=338.0

> of e-mail blackhole list or at least the ISP that hosts the e-mail server for registration is on one of those lists.
> 
> "Looks like bitcoin.org is listed on the PBL."  
> http://www.spamhaus.org/pbl/query/PBL340779

I think our problem may be that we have forum notifications on, like   
e-mail you when you receive a PM, but we don't have e-mail verification   
of new accounts.  Can someone put someone else's e-mail address without   
verifying it, then have stuff sent there?  We need to stop that right   
away before it gets used for something bad.  Either disallow all   
notification, or make sure e-mail addresses are verified.

I'm more inclined to disallow notifications or anything where the forum   
sends you e-mail.  I kinda like not requiring e-mail verification.  But   
if that's the only way to make sure we don't send e-mails to un-verified   
addresses, then we could do that.

If we request to get off of PBL, we'd better make sure we've got the   
problem secured first.

I changed Registration->settings->registration of new members to "Member   
Activation".  I assume that means it e-mail verifies.  
"Member Activation  
When this option is enabled any members registering to the forum will   
have a activation link emailed to them which they must click before they   
can become full members"

I think that's the only way to make sure the forum can't be used to send   
to other people's e-mail addresses and potentially use it to spam.

---
<a id="m0498"></a>
### #0498 · 2010-07-30 05:34 UTC · [bitcoin-list] Alert: upgrade to bitcoin 0.3.6

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** bitcoin-list@lists.sourceforge.net
- **Date as recorded:** `Fri, 30 Jul 2010 06:34:38 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-220>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 220)`

```text
Please upgrade to 0.3.6 ASAP to get an important bugfix.

See the bitcoin.org homepage for download links.


------------------------------------------------------------------------------
The Palm PDK Hot Apps Program offers developers who use the
Plug-In Development Kit to bring their C/C++ apps to Palm for a share
of $1 Million in cash or HP Products. Visit us here for more details:
http://p.sf.net/sfu/dev2dev-palm
_______________________________________________
bitcoin-list mailing list
bitcoin-list@lists.sourceforge.net
https://lists.sourceforge.net/lists/listinfo/bitcoin-list
```

---
<a id="m0511"></a>
### #0511 · 2010-08-02 20:56 UTC · [Fwd: no activation mail]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Mon, 02 Aug 2010 21:56:06 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-221>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 221)`

```text
Oh great, now we're screwed.

We probably got spam blocked because we were allowing registrations 
without e-mail verification.  But now that we've enabled it, our 
verification e-mails are blocked.

There could still be some existing user accounts created before the 
registration requirement being used by spammers.

We're kind of in a jam here.  Can you make sure there's nothing else you 
can think of that might be acting as an open e-mail gateway or way for 
spammers to use our system for putting out spam?  Check the e-mail logs 
and see if there's been a lot of traffic and what it's from.  If you can 
figure out what the problem was and shut it down, then after you're sure 
it's fixed, request PBL to take us off the block list.

If there's a way to prohibit the forum from sending e-mail 
notifications, maybe we should do that.



-------- Original Message --------
Subject: no activation mail
Date: Mon, 02 Aug 2010 22:30:35 +0200
From: Youri <youri.de.bruycker@telenet.be>
To: satoshin@gmx.com

Hey Satoshin,

I tried to register me at the bitcoinforum, but I didn't get an activation
mail.
Tried the resend activation code option a few times, changed the
mailadress from my telenet to my gmail and back, but no luck. Looked at my
spam folder but it's not there. So I guess something went wrong, could you
activate my account?

My username is Skull88.

Thanks in advance,
Youri
```

---
<a id="m0512"></a>
### #0512 · 2010-08-02 21:08 UTC · Disabled some notifications

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Mon, 02 Aug 2010 22:08:22 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-222>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 222)`

```text
For "normal members" I disabled "Request notification on replies" and 
"Request notification on new topics".

I'm pretty sure there's a notification option for when you receive PMs, 
but I don't see a way to disable it.  If we have to, I guess we could 
edit the php code.
```

---
<a id="m0513"></a>
### #0513 · 2010-08-02 21:09 UTC · [Fwd: Forum e-mail notifications and PBL blacklist and wiki registration]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Mon, 02 Aug 2010 22:09:20 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-223>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 223)`

Here's the info about PBL again.


-------- Original Message --------  
Subject: Forum e-mail notifications and PBL blacklist and wiki registration  
Date: Thu, 29 Jul 2010 03:18:56 +0100  
From: Satoshi Nakamoto \<satoshin@gmx.com>  
To: Martti Malmi \<mmalmi@cc.hut.fi>

http://www.bitcoin.org/smf/index.php?topic=338.0

> of e-mail blackhole list or at least the ISP that hosts the e-mail server for registration is on one of those lists.
> 
> "Looks like bitcoin.org is listed on the PBL."  
> http://www.spamhaus.org/pbl/query/PBL340779

I think our problem may be that we have forum notifications on, like  
e-mail you when you receive a PM, but we don't have e-mail verification  
of new accounts.  Can someone put someone else's e-mail address without  
verifying it, then have stuff sent there?  We need to stop that right  
away before it gets used for something bad.  Either disallow all  
notification, or make sure e-mail addresses are verified.

I'm more inclined to disallow notifications or anything where the forum  
sends you e-mail.  I kinda like not requiring e-mail verification.  But  
if that's the only way to make sure we don't send e-mails to un-verified  
addresses, then we could do that.

If we request to get off of PBL, we'd better make sure we've got the  
problem secured first.

I changed Registration->settings->registration of new members to "Member  
Activation".  I assume that means it e-mail verifies.  
"Member Activation  
When this option is enabled any members registering to the forum will  
have a activation link emailed to them which they must click before they  
can become full members"

I think that's the only way to make sure the forum can't be used to send  
to other people's e-mail addresses and potentially use it to spam.

---
<a id="c-malmi-224"></a>
### Context: Martti Malmi · 2010-08-03 21:37 UTC · Re: [Fwd: no activation mail]

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 04 Aug 2010 00:37:13 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-224>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 224)`

```text
The logs don't tell very much, they just confirm that many servers  
reject the emails sent by our server. I can't think of anything other  
than pm notifications that could have caused the spam listing. I'll  
check if I can disable the notifications from the code.

We can allow registrations without email confirmation. It's no problem  
when we're already on the spam list and no problem after the  
notifications are disabled.

> Oh great, now we're screwed.
>
> We probably got spam blocked because we were allowing registrations
> without e-mail verification.  But now that we've enabled it, our
> verification e-mails are blocked.
>
> There could still be some existing user accounts created before the
> registration requirement being used by spammers.
>
> We're kind of in a jam here.  Can you make sure there's nothing else
> you can think of that might be acting as an open e-mail gateway or way
> for spammers to use our system for putting out spam?  Check the e-mail
> logs and see if there's been a lot of traffic and what it's from.  If
> you can figure out what the problem was and shut it down, then after
> you're sure it's fixed, request PBL to take us off the block list.
>
> If there's a way to prohibit the forum from sending e-mail
> notifications, maybe we should do that.
>
>
>
> -------- Original Message --------
> Subject: no activation mail
> Date: Mon, 02 Aug 2010 22:30:35 +0200
> From: Youri <youri.de.bruycker@telenet.be>
> To: satoshin@gmx.com
>
> Hey Satoshin,
>
> I tried to register me at the bitcoinforum, but I didn't get an activation
> mail.
> Tried the resend activation code option a few times, changed the
> mailadress from my telenet to my gmail and back, but no luck. Looked at my
> spam folder but it's not there. So I guess something went wrong, could you
> activate my account?
>
> My username is Skull88.
>
> Thanks in advance,
> Youri
```

---
<a id="c-malmi-225"></a>
### Context: Martti Malmi · 2010-08-05 17:03 UTC · Re: [Fwd: no activation mail]

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Thu, 05 Aug 2010 20:03:11 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-225>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 225)`

```text
I edited the forum code, it shouldn't send notifications anymore.

> Oh great, now we're screwed.
>
> We probably got spam blocked because we were allowing registrations
> without e-mail verification.  But now that we've enabled it, our
> verification e-mails are blocked.
>
> There could still be some existing user accounts created before the
> registration requirement being used by spammers.
>
> We're kind of in a jam here.  Can you make sure there's nothing else
> you can think of that might be acting as an open e-mail gateway or way
> for spammers to use our system for putting out spam?  Check the e-mail
> logs and see if there's been a lot of traffic and what it's from.  If
> you can figure out what the problem was and shut it down, then after
> you're sure it's fixed, request PBL to take us off the block list.
>
> If there's a way to prohibit the forum from sending e-mail
> notifications, maybe we should do that.
>
>
>
> -------- Original Message --------
> Subject: no activation mail
> Date: Mon, 02 Aug 2010 22:30:35 +0200
> From: Youri <youri.de.bruycker@telenet.be>
> To: satoshin@gmx.com
>
> Hey Satoshin,
>
> I tried to register me at the bitcoinforum, but I didn't get an activation
> mail.
> Tried the resend activation code option a few times, changed the
> mailadress from my telenet to my gmail and back, but no luck. Looked at my
> spam folder but it's not there. So I guess something went wrong, could you
> activate my account?
>
> My username is Skull88.
>
> Thanks in advance,
> Youri
```

---
<a id="c-malmi-226"></a>
### Context: Martti Malmi · 2010-08-10 01:28 UTC · Re: [Fwd: Forum e-mail notifications and PBL blacklist and wiki	registration]

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 10 Aug 2010 04:28:38 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-226>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 226)`

```text
I sent a removal request to PBL.

The FAQ says: "The first thing to know is: THE PBL IS NOT A BLACKLIST.  
You are not listed for spamming or for anything you have done. The PBL  
is simply a list of all of the world's dynamic IP space, i.e: IP  
ranges normally assigned to ISP broadband customers (DSL, DHCP, PPP,  
cable, dialup). It is perfectly normal for dynamic IP addresses to be  
listed on the PBL. In fact all dynamic IP addresses in the world  
should be on the PBL. Even static IPs which do not send mail should be  
listed in the PBL." So we didn't even need to allow spam to be on the  
list.

> Here's the info about PBL again.
>
>
> -------- Original Message --------
> Subject: Forum e-mail notifications and PBL blacklist and wiki registration
> Date: Thu, 29 Jul 2010 03:18:56 +0100
> From: Satoshi Nakamoto <satoshin@gmx.com>
> To: Martti Malmi <mmalmi@cc.hut.fi>
>
> http://www.bitcoin.org/smf/index.php?topic=338.0
>
>> of e-mail blackhole list or at least the ISP that hosts the e-mail   
>> server for registration is on one of those lists.
>>
>> "Looks like bitcoin.org is listed on the PBL."
>> http://www.spamhaus.org/pbl/query/PBL340779
>
> I think our problem may be that we have forum notifications on, like
> e-mail you when you receive a PM, but we don't have e-mail verification
> of new accounts.  Can someone put someone else's e-mail address without
> verifying it, then have stuff sent there?  We need to stop that right
> away before it gets used for something bad.  Either disallow all
> notification, or make sure e-mail addresses are verified.
>
> I'm more inclined to disallow notifications or anything where the forum
> sends you e-mail.  I kinda like not requiring e-mail verification.  But
> if that's the only way to make sure we don't send e-mails to un-verified
> addresses, then we could do that.
>
> If we request to get off of PBL, we'd better make sure we've got the
> problem secured first.
>
> I changed Registration->settings->registration of new members to "Member
> Activation".  I assume that means it e-mail verifies.
> "Member Activation
> When this option is enabled any members registering to the forum will
> have a activation link emailed to them which they must click before they
> can become full members"
>
> I think that's the only way to make sure the forum can't be used to send
> to other people's e-mail addresses and potentially use it to spam.
```

---
<a id="c-malmi-227"></a>
### Context: Martti Malmi · 2010-08-10 22:19 UTC · Re: Donation

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 11 Aug 2010 01:19:38 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-227>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 227)`

```text
I deposited the donation to a bank as euros. The donation was actually  
not $3600 but 3500$. I miscalculated it as it was packed in (18 + 17)  
* $100 instead of (18 + 18) * $100.

$3500 made 2608.28€.

-750€ to back up BitcoinExchange.com
-28.92€ for the hosting in July
1829€ balance
```

---
<a id="m0547"></a>
### #0547 · 2010-08-11 01:54 UTC · Re: [Fwd: Forum e-mail notifications and PBL blacklist and wiki	registration]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 11 Aug 2010 02:54:27 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-228>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 228)`

```text
Are PM notifications still disabled?  (All we really need is disable the 
forum's access to the mail server)

> Does it work correctly now? I had made some forum code changes to
> disable PM email notification, but just reverted most of them as
> unnecessary.

mmalmi@cc.hut.fi wrote:
> I sent a removal request to PBL.
> 
> The FAQ says: "The first thing to know is: THE PBL IS NOT A BLACKLIST. 
> You are not listed for spamming or for anything you have done. The PBL 
> is simply a list of all of the world's dynamic IP space, i.e: IP ranges 
> normally assigned to ISP broadband customers (DSL, DHCP, PPP, cable, 
> dialup). It is perfectly normal for dynamic IP addresses to be listed on 
> the PBL. In fact all dynamic IP addresses in the world should be on the 
> PBL. Even static IPs which do not send mail should be listed in the 
> PBL." So we didn't even need to allow spam to be on the list.
> 
>> Here's the info about PBL again.
>>
>>
>> -------- Original Message --------
>> Subject: Forum e-mail notifications and PBL blacklist and wiki 
>> registration
>> Date: Thu, 29 Jul 2010 03:18:56 +0100
>> From: Satoshi Nakamoto <satoshin@gmx.com>
>> To: Martti Malmi <mmalmi@cc.hut.fi>
>>
>> http://www.bitcoin.org/smf/index.php?topic=338.0
>>
>>> of e-mail blackhole list or at least the ISP that hosts the e-mail  
>>> server for registration is on one of those lists.
>>>
>>> "Looks like bitcoin.org is listed on the PBL."
>>> http://www.spamhaus.org/pbl/query/PBL340779
>>
>> I think our problem may be that we have forum notifications on, like
>> e-mail you when you receive a PM, but we don't have e-mail verification
>> of new accounts.  Can someone put someone else's e-mail address without
>> verifying it, then have stuff sent there?  We need to stop that right
>> away before it gets used for something bad.  Either disallow all
>> notification, or make sure e-mail addresses are verified.
>>
>> I'm more inclined to disallow notifications or anything where the forum
>> sends you e-mail.  I kinda like not requiring e-mail verification.  But
>> if that's the only way to make sure we don't send e-mails to un-verified
>> addresses, then we could do that.
>>
>> If we request to get off of PBL, we'd better make sure we've got the
>> problem secured first.
>>
>> I changed Registration->settings->registration of new members to "Member
>> Activation".  I assume that means it e-mail verifies.
>> "Member Activation
>> When this option is enabled any members registering to the forum will
>> have a activation link emailed to them which they must click before they
>> can become full members"
>>
>> I think that's the only way to make sure the forum can't be used to send
>> to other people's e-mail addresses and potentially use it to spam.
> 
> 
> 
```

---
<a id="c-malmi-229"></a>
### Context: Martti Malmi · 2010-08-11 03:42 UTC · Re: [Fwd: Forum e-mail notifications and PBL blacklist and wiki	registration]

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Wed, 11 Aug 2010 06:42:32 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-229>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 229)`

```text
Yes, they're still disabled. Disabling the access to the mail server  
would be easy, but we probably want to keep the password recovery by  
email.

> Are PM notifications still disabled?  (All we really need is disable
> the forum's access to the mail server)
>
>> Does it work correctly now? I had made some forum code changes to
>> disable PM email notification, but just reverted most of them as
>> unnecessary.
>
> mmalmi@cc.hut.fi wrote:
>> I sent a removal request to PBL.
>>
>> The FAQ says: "The first thing to know is: THE PBL IS NOT A   
>> BLACKLIST. You are not listed for spamming or for anything you have  
>>  done. The PBL is simply a list of all of the world's dynamic IP   
>> space, i.e: IP ranges normally assigned to ISP broadband customers   
>> (DSL, DHCP, PPP, cable, dialup). It is perfectly normal for dynamic  
>>  IP addresses to be listed on the PBL. In fact all dynamic IP   
>> addresses in the world should be on the PBL. Even static IPs which   
>> do not send mail should be listed in the PBL." So we didn't even   
>> need to allow spam to be on the list.
>>
>>> Here's the info about PBL again.
>>>
>>>
>>> -------- Original Message --------
>>> Subject: Forum e-mail notifications and PBL blacklist and wiki registration
>>> Date: Thu, 29 Jul 2010 03:18:56 +0100
>>> From: Satoshi Nakamoto <satoshin@gmx.com>
>>> To: Martti Malmi <mmalmi@cc.hut.fi>
>>>
>>> http://www.bitcoin.org/smf/index.php?topic=338.0
>>>
>>>> of e-mail blackhole list or at least the ISP that hosts the   
>>>> e-mail  server for registration is on one of those lists.
>>>>
>>>> "Looks like bitcoin.org is listed on the PBL."
>>>> http://www.spamhaus.org/pbl/query/PBL340779
>>>
>>> I think our problem may be that we have forum notifications on, like
>>> e-mail you when you receive a PM, but we don't have e-mail verification
>>> of new accounts.  Can someone put someone else's e-mail address without
>>> verifying it, then have stuff sent there?  We need to stop that right
>>> away before it gets used for something bad.  Either disallow all
>>> notification, or make sure e-mail addresses are verified.
>>>
>>> I'm more inclined to disallow notifications or anything where the forum
>>> sends you e-mail.  I kinda like not requiring e-mail verification.  But
>>> if that's the only way to make sure we don't send e-mails to un-verified
>>> addresses, then we could do that.
>>>
>>> If we request to get off of PBL, we'd better make sure we've got the
>>> problem secured first.
>>>
>>> I changed Registration->settings->registration of new members to "Member
>>> Activation".  I assume that means it e-mail verifies.
>>> "Member Activation
>>> When this option is enabled any members registering to the forum will
>>> have a activation link emailed to them which they must click before they
>>> can become full members"
>>>
>>> I think that's the only way to make sure the forum can't be used to send
>>> to other people's e-mail addresses and potentially use it to spam.
>>
>>
>>
```

---
<a id="m0548"></a>
### #0548 · 2010-08-11 20:00 UTC · Re: [Fwd: Forum e-mail notifications and PBL blacklist and wiki	registration]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Wed, 11 Aug 2010 21:00:13 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-230>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 230)`

```text
Right, forgot about that.

Hopefully theymos was right that the PBL is the source of the problem.

mmalmi@cc.hut.fi wrote:
> Yes, they're still disabled. Disabling the access to the mail server 
> would be easy, but we probably want to keep the password recovery by email.
> 
>> Are PM notifications still disabled?  (All we really need is disable
>> the forum's access to the mail server)
>>
>>> Does it work correctly now? I had made some forum code changes to
>>> disable PM email notification, but just reverted most of them as
>>> unnecessary.
>>
>> mmalmi@cc.hut.fi wrote:
>>> I sent a removal request to PBL.
>>>
>>> The FAQ says: "The first thing to know is: THE PBL IS NOT A  
>>> BLACKLIST. You are not listed for spamming or for anything you have 
>>>  done. The PBL is simply a list of all of the world's dynamic IP  
>>> space, i.e: IP ranges normally assigned to ISP broadband customers  
>>> (DSL, DHCP, PPP, cable, dialup). It is perfectly normal for dynamic 
>>>  IP addresses to be listed on the PBL. In fact all dynamic IP  
>>> addresses in the world should be on the PBL. Even static IPs which  
>>> do not send mail should be listed in the PBL." So we didn't even  
>>> need to allow spam to be on the list.
>>>
>>>> Here's the info about PBL again.
>>>>
>>>>
>>>> -------- Original Message --------
>>>> Subject: Forum e-mail notifications and PBL blacklist and wiki 
>>>> registration
>>>> Date: Thu, 29 Jul 2010 03:18:56 +0100
>>>> From: Satoshi Nakamoto <satoshin@gmx.com>
>>>> To: Martti Malmi <mmalmi@cc.hut.fi>
>>>>
>>>> http://www.bitcoin.org/smf/index.php?topic=338.0
>>>>
>>>>> of e-mail blackhole list or at least the ISP that hosts the  
>>>>> e-mail  server for registration is on one of those lists.
>>>>>
>>>>> "Looks like bitcoin.org is listed on the PBL."
>>>>> http://www.spamhaus.org/pbl/query/PBL340779
>>>>
>>>> I think our problem may be that we have forum notifications on, like
>>>> e-mail you when you receive a PM, but we don't have e-mail verification
>>>> of new accounts.  Can someone put someone else's e-mail address without
>>>> verifying it, then have stuff sent there?  We need to stop that right
>>>> away before it gets used for something bad.  Either disallow all
>>>> notification, or make sure e-mail addresses are verified.
>>>>
>>>> I'm more inclined to disallow notifications or anything where the forum
>>>> sends you e-mail.  I kinda like not requiring e-mail verification.  But
>>>> if that's the only way to make sure we don't send e-mails to 
>>>> un-verified
>>>> addresses, then we could do that.
>>>>
>>>> If we request to get off of PBL, we'd better make sure we've got the
>>>> problem secured first.
>>>>
>>>> I changed Registration->settings->registration of new members to 
>>>> "Member
>>>> Activation".  I assume that means it e-mail verifies.
>>>> "Member Activation
>>>> When this option is enabled any members registering to the forum will
>>>> have a activation link emailed to them which they must click before 
>>>> they
>>>> can become full members"
>>>>
>>>> I think that's the only way to make sure the forum can't be used to 
>>>> send
>>>> to other people's e-mail addresses and potentially use it to spam.
>>>
>>>
>>>
> 
> 
> 
```

---
<a id="m0575"></a>
### #0575 · 2010-08-15 20:37 UTC · [bitcoin-list] ALERT - we are investigating a problem

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** bitcoin-list@lists.sourceforge.net
- **Date as recorded:** `Sun, 15 Aug 2010 21:37:28 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-231>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 231)`

```text
*** WARNING ***  We are investigating a problem.  DO NOT TRUST ANY 
TRANSACTIONS THAT HAPPENED AFTER 15.08.2010 17:05 UTC (block 74638) 
until the issue is resolved.

------------------------------------------------------------------------------
This SF.net email is sponsored by 

Make an app they can't live without
Enter the BlackBerry Developer Challenge
http://p.sf.net/sfu/RIM-dev2dev 
_______________________________________________
bitcoin-list mailing list
bitcoin-list@lists.sourceforge.net
https://lists.sourceforge.net/lists/listinfo/bitcoin-list
```

---
<a id="m0633"></a>
### #0633 · 2010-08-27 02:36 UTC · [Fwd: SweepMines now accept bitcoins]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Fri, 27 Aug 2010 03:36:43 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-232>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 232)`

```text
-------- Original Message --------
Subject: 	SweepMines now accept bitcoins
Date: 	Tue, 24 Aug 2010 19:50:47 +0600
From: 	Kirill Kisel <kisel2626@gmail.com>
To: 	satoshin@gmx.com



Dear BitCoin.

http://apps.facebook.com/sweepmines/ now accepts BitCoins.

This is single-player computer game based on Windows Minesweeper version.

Would you be so kind to add us to the http://www.bitcoin.org/trade page?

Thank you.
```

---
<a id="c-malmi-233"></a>
### Context: Martti Malmi · 2010-09-26 13:27 UTC · Bookkeeping

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 26 Sep 2010 16:27:10 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-233>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 233)`

```text
+1829€
-23,32€ August hosting bill
-24,40 September hosting bill
```

---
<a id="c-malmi-234"></a>
### Context: Martti Malmi · 2010-09-26 14:17 UTC · Re: Bookkeeping

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Sun, 26 Sep 2010 17:17:17 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-234>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 234)`

```text
> +1829€
> -23,32€ August hosting bill
> -24,40 September hosting bill

--------
+1781,28
```

---
<a id="m0687"></a>
### #0687 · 2010-10-03 20:27 UTC · SMF php code

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Sun, 03 Oct 2010 21:27:29 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-235>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 235)`

```text
I noticed my custom captcha stuff is gone.  I guess it got lost in an 
upgrade?  What are we doing for captcha now?  If we only have default 
captcha, we'd be getting flooded with spam accounts.  Do I need to 
re-integrate the custom captcha stuff or do we have another solution now?
```

---
<a id="c-malmi-236"></a>
### Context: Martti Malmi · 2010-10-04 15:41 UTC · Re: SMF php code

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 04 Oct 2010 18:41:50 +0300` · sender offset `+0300`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-236>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 236)`

```text
Sorry, I didn't notice your custom code when updating. Re-integration  
is a good idea if it's not too much work. I've removed hundreds of  
spam accounts by making a search for old accounts that have a webpage  
url and 0 posts.

> I noticed my custom captcha stuff is gone.  I guess it got lost in an
> upgrade?  What are we doing for captcha now?  If we only have default
> captcha, we'd be getting flooded with spam accounts.  Do I need to
> re-integrate the custom captcha stuff or do we have another solution
> now?
```

---
<a id="m0695"></a>
### #0695 · 2010-10-04 19:05 UTC · Re: SMF php code

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Mon, 04 Oct 2010 20:05:26 +0100` · sender offset `+0100`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-237>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 237)`

```text
I reuploaded the changes.  For future reference, the files in Sources 
with customisations are:
Register.php
PersonalMessage.php
ManageRegistration.php
Subs.php

Let me know whenever you do an upgrade so I can make sure all my changes 
survived.

Hopefully the 1.1.x line is mature and updates are infrequent.  We 
shouldn't upgrade to 2.0.  I made a ton of customisations that wouldn't 
be compatible, and I kind of prefer the look of 1.1 over 2.0 anyway.

The captcha url has mycode=4 added to it, and the register page has 
extra hidden mycode=2 through 5 images so any automated thing wouldn't 
know which one to pick.  Everything that uses captcha has to have that 
mycode=4 thing added.  Something in sending personal messages also uses 
captcha.

mmalmi@cc.hut.fi wrote:
> Sorry, I didn't notice your custom code when updating. Re-integration is 
> a good idea if it's not too much work. I've removed hundreds of spam 
> accounts by making a search for old accounts that have a webpage url and 
> 0 posts.
> 
>> I noticed my custom captcha stuff is gone.  I guess it got lost in an
>> upgrade?  What are we doing for captcha now?  If we only have default
>> captcha, we'd be getting flooded with spam accounts.  Do I need to
>> re-integrate the custom captcha stuff or do we have another solution
>> now?
> 
> 
> 
```

---
<a id="m0734"></a>
### #0734 · 2010-12-01 00:58 UTC · [Fwd: Bitcoin.org is down]

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Wed, 01 Dec 2010 00:58:37 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-238>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 238)`

```text
-------- Original Message --------
Subject: Bitcoin.org is down
Date: Tue, 30 Nov 2010 18:27:02 -0600
From: theymos <theymos@mm.st>
To: satoshin@gmx.com

Bitcoin.org has been down for several hours.
```

---
<a id="m0736"></a>
### #0736 · 2010-12-02 22:00 UTC · What was the bitcoin.org outage?

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Thu, 02 Dec 2010 22:00:56 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-239>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 239)`

```text
Do you know what caused that outage?  Did it need to be rebooted, or was 
it a DoS or something?  The IP was pingable during the outage.

Did you get back to davidonpda about his doing a mirror backup?  I think 
that's a really good idea.  Do you do any backups, or the VPS do any for 
you automatically?
```

---
<a id="c-malmi-240"></a>
### Context: Martti Malmi · 2010-12-03 10:08 UTC · Re: What was the bitcoin.org outage?

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Fri, 03 Dec 2010 12:08:53 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-240>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 240)`

> Do you know what caused that outage?  Did it need to be rebooted, or  
> was it a DoS or something?  The IP was pingable during the outage.

I don't know what it was. It started working again when I rebooted it.    
Someone suggested it might have been the heavy load from a Reddit post    
about Bitcoin. Inspecting the logs would be useful, but I don't have    
much time now.

> Did you get back to davidonpda about his doing a mirror backup?  I  
> think that's a really good idea.  Do you do any backups, or the VPS do  
> any for you automatically?

I told him to go ahead. I don't do automatic backups atm. We should    
have more server admins soon when I get bitcoinexchange.com to another    
server. I could give the root password to you and somebody else. Xunie    
has volunteered, but we might find somebody even more professional  outage was due to heavy load, he could help us move to lighttpd or    
optimize resources otherwise. Should we make a recruitment thread on    
the forum?

---
<a id="m0737"></a>
### #0737 · 2010-12-03 19:58 UTC · Re: What was the bitcoin.org outage?

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Fri, 03 Dec 2010 19:58:40 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-241>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 241)`

```text
> I told him to go ahead. I don't do automatic backups atm. We should have 
> more server admins soon when I get bitcoinexchange.com to another 
> server. I could give the root password to you and somebody else. Xunie 
> has volunteered, but we might find somebody even more professional from 
> the forum and keep the number of admins at the minimum. If the outage 
> was due to heavy load, he could help us move to lighttpd or optimize 
> resources otherwise. Should we make a recruitment thread on the forum?

It should be Gavin.  I trust him, he's responsible, professional, and 
technically much more linux capable than me.

(I don't know Xunie, but he hasn't posted for months and he was a goofball)
```

---
<a id="c-malmi-242"></a>
### Context: Martti Malmi · 2010-12-06 11:33 UTC · Re: What was the bitcoin.org outage?

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 06 Dec 2010 13:33:01 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-242>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 242)`

```text
I'm ready to send you the password. Can you send me your PGP key so I  
don't have to send it in plaintext?

> It should be Gavin.  I trust him, he's responsible, professional, and
> technically much more linux capable than me.

Ok, I'll ask him.
```

---
<a id="m0739"></a>
### #0739 · 2010-12-06 16:08 UTC · Re: What was the bitcoin.org outage?

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** mmalmi@cc.hut.fi
- **Date as recorded:** `Mon, 06 Dec 2010 16:08:56 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-243>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 243)`

```text
mmalmi@cc.hut.fi wrote:
> I'm ready to send you the password. Can you send me your PGP key so I 
> don't have to send it in plaintext?
> 
>> It should be Gavin.  I trust him, he's responsible, professional, and
>> technically much more linux capable than me.
> 
> Ok, I'll ask him.

Thanks, did you finish moving bitcoinexchange to another server?


-----BEGIN PGP PUBLIC KEY BLOCK-----
Version: GnuPG v1.4.7 (MingW32)

mQGiBEkJ+qcRBADKDTcZlYDRtP1Q7/ShuzBJzUh9hoVVowogf2W07U6G9BqKW24r
piOxYmErjMFfvNtozNk+33cd/sq3gi05O1IMmZzg2rbF4ne5t3iplXnNuzNh+j+6
VxxA16GPhBRprvnng8r9GYALLUpo9Xk17KE429YYKFgVvtTPtEGUlpO1EwCg7FmW
dBbRp4mn5GfxQNT1hzp9WgkD/3pZ0cB5m4enzfylOHXmRfJKBMF02ZDnsY1GqeHv
/LjkhCusTp2qz4thLycYOFKGmAddpVnMsE/TYZLgpsxjrJsrEPNSdoXk3IgEStow
mXjTfr9xNOrB20Qk0ZOO1mipOWMgse4PmIu02X24OapWtyhdHsX3oBLcwDdke8aE
gAh8A/sHlK7fL1Bi8rFzx6hb+2yIlD/fazMBVZUe0r2uo7ldqEz5+GeEiBFignd5
HHhqjJw8rUJkfeZBoTKYlDKo7XDrTRxfyzNuZZPxBLTj+keY8WgYhQ5MWsSC2MX7
FZHaJddYa0pzUmFZmQh0ydulVUQnLKzRSunsjGOnmxiWBZwb6bQjU2F0b3NoaSBO
YWthbW90byA8c2F0b3NoaW5AZ214LmNvbT6IYAQTEQIAIAUCSQn6pwIbAwYLCQgH
AwIEFQIIAwQWAgMBAh4BAheAAAoJEBjAnoZeyUihXGMAnjiWJ0fvmSgSM3o6Tu3q
RME9GN7QAKCGrFw9SUD0e9/YDcqhX1aPMrYue7kCDQRJCfqnEAgA9OTCjLa6Sj7t
dZcQxNufsDSCSB+yznIGzFGXXpJk7GgKmX3H9Zl4E6zJTQGXL2GAV4klkSfNtvgs
SGJKqCnebuZVwutyq1vXRNVFPQFvLVVo2jJCBHWjb03fmXmavIUtRCHoc8xgVJMQ
LrwvS943GgsqSbdoKZWdTnfnEq+UaGo+Qfv66NpT3Yl0CXUiNBITZOJcJdjHDTBO
XRqomX2WSguv+btYdhQGGQiaEx73XMftXNCxbOpqwsODQns7xTcl2ENru9BNIQME
I7L9FYBQUiKHm1k6RrBy1as8XElS2jEos7GAmlfF1wShFUX+NF1VOPdbN3ZdFoWq
sUjKk+QbrwADBQgA9DiD4+uuRhwk2B1TmtrXnwwhcdkE7ZbLHjxBfCsLPAZiPh8c
ICfV3S418i4H1YCz2ItcnC8KAPoS6mipyS28AU1B7zJYPODBn8E7aPSPzHJfudMK
MqiCHljVJrE23xsKTC0sIhhSKcr2G+6ARoG5lwuoqJqEyDrblVQQFpVxBNPHSTqu
O5PoLXQc7PKgC5SyQuZbEALEkItl2SL2yBRRGOlVJLnvZ6eaovkAlgsbGdlieOr0
UwWuJCwzZuBDruMYAfyQBvYfXZun3Zm84rW7Jclp18mXITwGCVHg/P5n7QMbBfZQ
A25ymkuj636Nqh+c4zRnSINfyrDcID7AcqEb6IhJBBgRAgAJBQJJCfqnAhsMAAoJ
EBjAnoZeyUihPrcAniVWl5M44RuGctJe+IMNX4eVkC08AJ9v7cXsp5uDdQNo8q3R
8RHwN4Gk8w==
=3FTe
-----END PGP PUBLIC KEY BLOCK-----


It's also at
http://www.bitcoin.org/Satoshi_Nakamoto.asc
```

---
<a id="c-malmi-244"></a>
### Context: Martti Malmi · 2010-12-07 02:37 UTC · Re: What was the bitcoin.org outage?

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 07 Dec 2010 04:37:38 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-244>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 244)`

```text
Attached is the root password encrypted.

> Thanks, did you finish moving bitcoinexchange to another server?

I moved all the files, database and bitcoind, but still some work  
needed to get it running. The old site is down atm anyway, so feel  
free to reboot if needed.
```

---
<a id="m0740"></a>
### #0740 · 2010-12-07 15:38 UTC · Project Developers

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Martti Malmi \<mmalmi@cc.hut.fi>
- **Date as recorded:** `Tue, 07 Dec 2010 15:38:28 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-245>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 245)`

```text
Mind if I add you to the Project Developers list on the Contact page? 
You wrote some code before so you should be there.  It would have to be 
your real name for consistency.  If you want to have an e-mail address 
listed, I'll make an image out of it so it doesn't attract spam.
```

---
<a id="c-malmi-246"></a>
### Context: Martti Malmi · 2010-12-07 16:12 UTC · Re: Project Developers

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 07 Dec 2010 18:12:58 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-246>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 246)`

```text
Ok. You can include the e-mail address.

> Mind if I add you to the Project Developers list on the Contact page?
> You wrote some code before so you should be there.  It would have to be
> your real name for consistency.  If you want to have an e-mail address
> listed, I'll make an image out of it so it doesn't attract spam.
```

---
<a id="m0743"></a>
### #0743 · 2010-12-08 23:09 UTC · [bitcoin-list] Bitcoin 0.3.18 is released

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** bitcoin-list@lists.sourceforge.net
- **Date as recorded:** `Wed, 08 Dec 2010 23:09:45 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-247>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 247)`

```text
Version 0.3.18 is now available.

Changes:
- Fixed a wallet.dat compatibility problem if you downgraded from 0.3.17 
and then upgraded again
- IsStandard() check to only include known transaction types in blocks
- Jgarzik's optimisation to speed up the initial block download a little

The main addition in this release is the Accounts-based JSON-RPC 
commands that Gavin's been working on (more details at 
http://www.bitcoin.org/smf/index.php?topic=1886.0).
- getaccountaddress
- sendfrom
- move
- getbalance
- listtransactions

Download:
http://sourceforge.net/projects/bitcoin/files/Bitcoin/bitcoin-0.3.18/




------------------------------------------------------------------------------
This SF Dev2Dev email is sponsored by:

WikiLeaks The End of the Free Internet
http://p.sf.net/sfu/therealnews-com
_______________________________________________
bitcoin-list mailing list
bitcoin-list@lists.sourceforge.net
https://lists.sourceforge.net/lists/listinfo/bitcoin-list
```

---
<a id="c-malmi-248"></a>
### Context: Martti Malmi · 2010-12-11 18:36 UTC · Resizing Bitcoin server

- **From:** mmalmi@cc.hut.fi
- **To:** Gavin Andresen \<gavinandresen@gmail.com>
- **Date as recorded:** `Sat, 11 Dec 2010 20:36:32 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-248>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 248)`

```text
Bitcoin.org was down again today for some time. It responded to ping  
but not ssh or http. I rebooted it and found out it was an out of  
memory error and mysqld got killed. It was the same error last time,  
but with apache getting killed. I couldn't think of anything better,  
so I resized the server from 512MB to 1024MB of memory.
```

---
<a id="m0763"></a>
### #0763 · 2010-12-13 16:11 UTC · [bitcoin-list] Bitcoin 0.3.19 is released

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** bitcoin-list@lists.sourceforge.net
- **Date as recorded:** `Mon, 13 Dec 2010 16:11:53 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-249>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 249)`

```text
This is a minor release to add some DoS protection.

Changes:
- Added some DoS limits, though it's still far from DoS resistant.
- Removed "safe mode" alerts.

http://www.bitcoin.org/smf/index.php?topic=2228.0

Download:
http://sourceforge.net/projects/bitcoin/files/Bitcoin/bitcoin-0.3.19/

------------------------------------------------------------------------------
Oracle to DB2 Conversion Guide: Learn learn about native support for PL/SQL,
new data types, scalar functions, improved concurrency, built-in packages, 
OCI, SQL*Plus, data movement tools, best practices and more.
http://p.sf.net/sfu/oracle-sfdev2dev 
_______________________________________________
bitcoin-list mailing list
bitcoin-list@lists.sourceforge.net
https://lists.sourceforge.net/lists/listinfo/bitcoin-list
```

---
<a id="c-malmi-250"></a>
### Context: Martti Malmi · 2010-12-20 15:55 UTC · Bitcoin.org backups

- **From:** mmalmi@cc.hut.fi
- **To:** Gavin Andresen \<gavinandresen@gmail.com>, Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 20 Dec 2010 17:55:04 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-250>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 250)`

```text
ShadowOfHarbringer described a way of mirroring the bitcoin.org  
website and forum here:  
http://www.bitcoin.org/smf/index.php?topic=2026.msg30043#msg30043

Should we go by it and trust the database along with its password  
hashes to some reliable community members who have servers? Another  
option is to encrypt the backups with pgp and store them in multiple  
places.
```

---
<a id="m0765"></a>
### #0765 · 2010-12-20 18:10 UTC · Re: Bitcoin.org backups

- **From:** Satoshi Nakamoto \<satoshin@gmx.com>
- **To:** Gavin Andresen \<gavinandresen@gmail.com>
- **Date as recorded:** `Mon, 20 Dec 2010 18:10:06 +0000` · sender offset `+0000`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-251>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 251)`

```text
Gavin Andresen wrote:
> On Mon, Dec 20, 2010 at 10:55 AM,  <mmalmi@cc.hut.fi> wrote:
>> ShadowOfHarbringer described a way of mirroring the bitcoin.org website and
>> forum here:
>> http://www.bitcoin.org/smf/index.php?topic=2026.msg30043#msg30043
>>
>> Should we go by it and trust the database along with its password hashes to
>> some reliable community members who have servers?
> 
> That seems like asking for trouble, and I think it would violate the
> implicit trust of everybody who's registered for the forums.

I agree, don't let the database out of your hands.  There's private PM 
in there, e-mail addresses, passwords.

BTW, password hashes = passwords.  It's easy to break the hash of short 
passwords people use on forums.
6 chars = 3 difficulty
7 chars = 410 difficulty
8 chars = 25418 difficulty


>> Another option is to
>> > encrypt the backups with pgp and store them in multiple places.
> 
> That seems wiser.  Daily backups copied ... somewhere ... seems like
> the right thing to do.  If they're reasonably small (less than a
> gigabyte), I'd be happy to pay for Amazon S3 storage/bandwidth for
> them.

+1

Even with encryption, a trusted storage place is better.
```

---
<a id="c-malmi-252"></a>
### Context: Martti Malmi · 2010-12-20 21:21 UTC · Re: Bitcoin.org backups

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Mon, 20 Dec 2010 23:21:27 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-252>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 252)`

```text
Ok. I'll start backing up to another server I'm using. I'll send you  
the SSH key when I've set it up, so you can start backing up to any  
server you want. The backup file size is about 50 MB atm.

Here's my pgp key btw: http://www.bitcoin.org/mmalmi.asc

> Gavin Andresen wrote:
>> On Mon, Dec 20, 2010 at 10:55 AM,  <mmalmi@cc.hut.fi> wrote:
>>> ShadowOfHarbringer described a way of mirroring the bitcoin.org website and
>>> forum here:
>>> http://www.bitcoin.org/smf/index.php?topic=2026.msg30043#msg30043
>>>
>>> Should we go by it and trust the database along with its password hashes to
>>> some reliable community members who have servers?
>>
>> That seems like asking for trouble, and I think it would violate the
>> implicit trust of everybody who's registered for the forums.
>
> I agree, don't let the database out of your hands.  There's private PM
> in there, e-mail addresses, passwords.
>
> BTW, password hashes = passwords.  It's easy to break the hash of short
> passwords people use on forums.
> 6 chars = 3 difficulty
> 7 chars = 410 difficulty
> 8 chars = 25418 difficulty
>
>
>>> Another option is to
>>>> encrypt the backups with pgp and store them in multiple places.
>>
>> That seems wiser.  Daily backups copied ... somewhere ... seems like
>> the right thing to do.  If they're reasonably small (less than a
>> gigabyte), I'd be happy to pay for Amazon S3 storage/bandwidth for
>> them.
>
> +1
>
> Even with encryption, a trusted storage place is better.
```

---
<a id="c-malmi-253"></a>
### Context: Martti Malmi · 2010-12-21 13:44 UTC · Re: Bitcoin.org backups

- **From:** mmalmi@cc.hut.fi
- **To:** Satoshi Nakamoto \<satoshin@gmx.com>
- **Date as recorded:** `Tue, 21 Dec 2010 15:44:02 +0200` · sender offset `+0200`
- **Published at:** <https://mmalmi.github.io/satoshi/#email-253>
- **Local source:** `raw/lugaxker-nakamoto-archive/src/mmalmi-satoshi.html (email 253)`

```text
You can fetch the backup with:
wget --no-check-certificate  
https://backup:cAr26Ram@www.bitcoin.org/backup/bitcoinsite.tar.bz2.gpg

It's updated every day 11:00 GMT.
```

---
