# Code commit messages (SourceForge SVN)

159 commits by `s_nakamoto` out of 239 in the SourceForge repository, r15 (2009-10-21 01:08:05 UTC) to r202 (2010-12-15 22:43:51 UTC). Commit times are server timestamps in UTC, so they are exact. Source: `raw/lugaxker-nakamoto-archive/src/sourceforge-bitcoin-code-revisions.tgz` (`all_rev_summary.txt`). All commits by every author are in `data/commits.csv`.

[Back to the messages overview](README.md)

| Rev | Date (UTC) | Files | Message |
|---|---|---|---|
| r15 | 2009-10-21 01:08:05 | 20 | flush wallet.dat, multi-proc, reorg options, revert to startup folder shortcut |
| r17 | 2009-10-25 04:35:01 | 4 | fix display of new generated coins, fix assertion in bitcoinminer |
| r18 | 2009-10-29 02:52:48 | 19 | addr relaying fixes, proxy option and privacy patches, detect connect to self, non-final tx locktime changes, fix hide unconfirmed generated |
| r19 | 2009-10-29 05:55:56 | 3 | CCriticalSection using wxWidgets instead of Windows OS calls |
| r20 | 2009-10-29 20:10:46 | 10 | better wallet.dat flush, consolidated QueryPerformanceCounter, PRI64d printf portability |
| r22 | 2009-10-30 00:57:05 | 1 | make CheckDiskSpace portable |
| r25 | 2009-11-01 01:16:51 | 12 | move debug.log and db.log to data dir, portable GetDataDir, optimize GetBalance, fix repaint bogdown, -addnode and -? switches |
| r28 | 2009-11-04 04:58:46 | 1 | renamed build.txt to build-msw.txt |
| r32 | 2009-11-05 04:41:36 | 24 | unix build merged in, bitmap resources from xpm instead of rc, better addr relay, better selection of addrs by time last seen for faster connect |
| r33 | 2009-11-06 05:50:05 | 12 | got rid of CheckForShutdown, replaced some thread-unsafe wxWidgets calls, Linux fixes, socket send MSG_NOSIGNAL, bind INADDR_ANY, works reliably on Linux now except if wxMessageBox is used in a thread other than the GUI thread |
| r34 | 2009-11-06 18:53:26 | 7 | UIThreadCall, ThreadSafeMessageBox |
| r35 | 2009-11-07 05:05:03 | 11 | UI tweaks, use BindListenPort to detect instance already running, setsockopt(SO_REUSEADDR) so can bind during TIME_WAIT after exit and restart |
| r36 | 2009-11-07 18:51:41 | 8 | ui tweaks, multiple xpm icon sizes |
| r37 | 2009-11-08 04:24:52 | 5 | Get local host IP on Linux, Shutdown() a little cleaner -- linux-0.1.6-test1 waypoint |
| r38 | 2009-11-13 01:23:08 | 16 | monitor ThreadSocketHandler and terminate and restart if hung, convert _beginthread to CreateThread wrapper, disconnect inactive connections, ping, break up long messages to speed up initial download, better priorities for initiating connections, track how many nodes have requested our blocks and transactions, status #/offline and warning message on unsent blocks, minimize on close as separate option -- linux-test5 |
| r39 | 2009-11-14 18:04:08 | 1 | misc compile error |
| r40 | 2009-11-18 19:19:41 | 23 | bugfix Db::open/close and zombie sockets bugs fix double-close of socket handle,<br>keep databases open,<br>close db cursors,<br>initial block download in batches of 500 blocks,<br>fix misc warnings,<br>subver linux-test8 |
| r41 | 2009-11-24 21:04:50 | 3 | minor fix to batched initial download in case requester has more than 500 block non-main branch |
| r42 | 2009-12-06 00:29:09 | 3 | fix transaction fee bug in CreateTransaction, higher size cutoff for free transactions in GetMinFee |
| r43 | 2009-12-06 00:38:11 | 1 | misc |
| r44 | 2009-12-11 16:49:21 | 13 | retry IRC if name in use, <br>resize to fit ubuntu's giant default font, <br>scroll debug.log, <br>pause gen during initial block download |
| r45 | 2009-12-11 17:19:51 | 1 | misc |
| r46 | 2009-12-13 00:13:16 | 5 | misc exit code, updated setup.nsi |
| r47 | 2009-12-13 02:13:43 | 2 | restrict file permissions on linux to the user only |
| r48 | 2009-12-13 02:34:45 | 1 | misc |
| r49 | 2009-12-14 02:12:01 | 5 | filter out duplicate getblocks and don't relay inv messages during initial block download -- 0.2 rc2 |
| r51 | 2009-12-17 18:15:50 | 1 | a few header changes for freebsd from madhatter |
| r52 | 2009-12-17 23:16:27 | 1 | command line switch -noui |
| r53 | 2010-01-28 00:31:00 | 11 | simplify AddAddress, <br>readcompactsize limit, <br>fixed a 64-bit compile error in serialize.h, <br>change status "# blocks" to "# confirmations" and widen the column. |
| r54 | 2010-01-28 21:49:20 | 8 | now compiles on 64-bit Ubuntu Karmic with wxWidgets-2.9.0,<br>fixes for wxWidgets-2.9.0, <br>added superfluous GetEventHandler()'s, <br>there's still a bug on wx2.9.0 that the status number is mashed up for some reason otherwise seems to run fine |
| r55 | 2010-02-03 22:58:40 | 12 | update fSpent flag on wallet transactions if they're seen spent in case copy of wallet.dat was used elsewhere or restored from backup, <br>better error dialog box if try to spend already spent coins, <br>got rid of unused notebook with only one tab on main dialog, <br>nicer looking About dialog, <br>resize About dialog better on linux |
| r57 | 2010-02-10 19:33:04 | 7 | revert revision 56, going in different direction with boost::asio and JSON-RPC |
| r58 | 2010-02-10 19:41:22 | 14 | JSON Spirit library from http://www.codeproject.com/KB/recipes/JSON_Spirit.aspx, MIT license |
| r59 | 2010-02-10 19:46:04 | 1 | better error message in check_type(), tell the types by name instead of by number |
| r60 | 2010-02-12 20:38:44 | 23 | command line and JSON-RPC first draft, requires Boost 1.35 or higher for boost::asio, <br>added SetBitcoinAddress and GetBitcoinAddress methods on CScript, <br>critsect interlocks around mapAddressBook, <br>added some random delays in tx broadcast to improve privacy, <br>now compiles with MSVC 8.0 |
| r61 | 2010-02-13 02:09:07 | 1 | updated build-unix.txt |
| r62 | 2010-02-14 00:08:27 | 6 | Workaround for bug on wxWidgets 2.9.0 Ubuntu 9.10 64-bit where first character of the hidden columns were displayed so status column had three numbers overprinted.  Fixed by adding a leading space to the hidden columns.  64-bit compile with wxWidgets 2.9.0 seems to be fully working normally now. |
| r63 | 2010-02-14 22:27:13 | 5 | renamed a few rpc methods |
| r64 | 2010-02-15 04:03:07 | 18 | strip out unfinished product, review and market stuff, <br>enable _() instead of wxT() in uiproject.fbp so it uses wxGetTranslation for the wxFormBuilder generated part of the UI |
| r65 | 2010-02-15 20:36:55 | 1 | fix mingw makefile to use correct wxWidgets include, <br>this is the last version of makefile and makefile.vc for wxWidgets-2.8 |
| r66 | 2010-02-17 17:22:01 | 19 | all builds are now with wxWidgets-2.9.0, we are now using UTF-8, <br>added support for language translation file locale/<lang>/LC_MESSAGES/bitcoin.mo <br>-- version 0.2.2 |
| r67 | 2010-02-17 23:55:43 | 3 | safer wxGetTranslation wrapper |
| r68 | 2010-02-20 21:59:59 | 10 | Address Book with tabs instead of separate Your Address book, <br>with live update of default address in main window, <br>New... button on main window for creating new receiving address, <br>made receiving address labels more visible, <br>ask user before paying transaction fee, <br>when sending to bitcoin address also use a bitcoin address for the change, <br>added some event.Skip() to fix UI glitches <br>-- version 0.2.4 |
| r69 | 2010-02-21 21:42:01 | 9 | transaction filter tabs instead of view->show generated <br>-- version 0.2.5 |
| r70 | 2010-02-23 22:01:39 | 7 | run as daemon without GUI,<br>hooked wxApp::Initialize to ignore gtk-init-check failure if no GUI,<br>fork to daemonize,<br>rpc getinfo, getconnectioncount, getbalance, getgenerate, setgenerate,<br>-- version 0.2.6 |
| r71 | 2010-02-25 21:55:27 | 14 | GUI-less build target bitcoind that links to wxBase and shouldn't need GTK,<br>split init and shutdown from ui.cpp into init.cpp,<br>support wxUSE_GUI=0<br>-- version 0.2.7 |
| r72 | 2010-02-26 16:09:43 | 1 | wx/utils.h and wx/clipbrd.h not needed on bitcoind wxbase build |
| r73 | 2010-02-28 15:00:32 | 3 | fix unsafe string handling in wxGetTranslation |
| r74 | 2010-03-05 01:13:27 | 1 | fixed runaway memory alloc bug on 64-bit in ParseString found by sirius-m |
| r75 | 2010-03-05 02:55:09 | 1 | misc |
| r76 | 2010-05-19 00:26:56 | 12 | Mac OS build fixes by laszlo<br>-- version 0.2.8 |
| r77 | 2010-05-25 23:58:27 | 2 | build-osx.txt build instructions and makefile.osx from Laszlo |
| r78 | 2010-05-26 00:05:26 | 13 | better prevention of inventory relaying during initial download,<br>message checksum between nodes with 0.2.9 or higher,<br>optimization level up from -O0 to -O2,<br>rpc functions: setlabel, getlabel, getaddressesbylabel, getreceivedbyaddress, getreceivedbylabel, listreceivedbyaddress, listreceivedbylabel<br> -- version 0.2.9 |
| r79 | 2010-05-27 14:11:03 | 4 | Italian translation by Joozero |
| r80 | 2010-06-02 22:10:06 | 4 | Dutch translation by Xunie (93% complete) |
| r81 | 2010-06-10 23:10:30 | 16 | automatically change displayed address whenever it receives anything,<br>added help and -? for daemon command line rpc commands,<br>only relay addr messages to 5 random nodes to save bandwidth,<br>started setting wtx.fFromMe flag,<br>trickle out tx inventory messages to protect privacy<br> -- version 0.2.10 |
| r82 | 2010-06-14 22:34:33 | 1 | revert makefile.unix from -02 back to -00 to fix compile on linux, -02 doesn't really help on linux anyway |
| r83 | 2010-06-15 18:26:32 | 4 | more addr message error checking<br>-- version 0.2.11 |
| r84 | 2010-06-16 16:35:34 | 4 | German translation by DataWraith |
| r85 | 2010-06-18 03:14:24 | 4 | use seed nodes as fallback if IRC fails or with TOR<br>-- version 0.2.12 |
| r86 | 2010-06-21 01:33:44 | 23 | fixed colors on ubuntu lucid,<br>enabled -O2 in makefile.unix,<br>boost removed -mt from their library names in 1.40,<br>updated bitcoin icon,<br>hashmeter,<br>generated and hashmeter log entries<br>-- version 0.2.13 |
| r87 | 2010-06-21 17:11:26 | 3 | 80x80 xpm icon for ubuntu, alignment tweaked to scale nicely to 20x20 and 16x16 |
| r88 | 2010-06-21 18:41:34 | 2 | fix system tray icon on windows |
| r89 | 2010-06-22 03:45:37 | 2 | re-enable hiding taskbar button on minimize on linux, though it doesn't work cleanly |
| r90 | 2010-06-22 16:28:15 | 7 | added new files to setup.nsi, updated version numbers |
| r91 | 2010-06-22 17:59:00 | 1 | version 0.3 rc1 |
| r92 | 2010-06-23 22:51:31 | 1 | added instructions to build-unix.txt for building wxBase, which is needed to compile bitcoind |
| r93 | 2010-06-24 16:07:51 | 1 | updated build-unix.txt instructions: sudo apt-get install libboost-all-dev |
| r94 | 2010-06-26 00:23:16 | 1 | build-unix.txt: updated a few version numbers |
| r95 | 2010-06-26 15:47:45 | 3 | version 0.3 rc2 |
| r96 | 2010-07-02 23:43:29 | 6 | reduced max outbound connections from 15 to 8 --version 0.3 rc4 |
| r97 | 2010-07-04 06:15:06 | 2 | version 0.3 release |
| r99 | 2010-07-08 16:14:56 | 17 | Laszlo's fix to make generate threads idle priority on Linux,<br>replaced some wxBase dependencies: wxMutex, wxFileExists, wxStandardPaths, wxGetLocalTimeMillis |
| r100 | 2010-07-08 18:07:14 | 4 | Portuguese translation by Tiago Faria |
| r101 | 2010-07-09 02:11:50 | 5 | Gavin Andresen: implementation of autostart on system startup option on Linux |
| r102 | 2010-07-09 15:29:48 | 4 | switched from wxStandardPaths to GetDefaultDataDir, fixes bug reported by m0mchil when username contains non-lower-ASCII characters<br>-- version 0.3.1 |
| r103 | 2010-07-15 00:18:45 | 7 | fix openssl linkage problems,<br>disable minimize to tray on Linux because it has too many problems including a CPU peg bug |
| r104 | 2010-07-15 16:46:46 | 3 | version 0.3.1 rc1 |
| r105 | 2010-07-15 19:11:51 | 8 | Spanish translation by milkiway,<br>French translation by aidos |
| r106 | 2010-07-16 23:12:58 | 1 | version 0.3.1 release |
| r107 | 2010-07-17 23:51:16 | 3 | security safeguards,<br>limited addr messages<br>-- version 0.3.2 |
| r108 | 2010-07-18 20:47:29 | 19 | minor UI tweaks, removed some outdated txt files, <br>(and json-rpc password -rpcpw= switch, which we're going to revert) |
| r109 | 2010-07-25 16:45:21 | 18 | Gavin Andresen's JSON-RPC HTTP authentication,<br>faster initial block download<br>-- version 0.3.3 |
| r110 | 2010-07-25 21:29:07 | 1 | Lachesis: remove newlines every 64 characters in EncodeBase64 |
| r111 | 2010-07-25 21:49:21 | 1 | Gavin: BIO_FLAGS_BASE64_NO_NL |
| r112 | 2010-07-26 17:15:18 | 18 | bitcoind now compiles without wxWidgets or wxBase |
| r113 | 2010-07-27 01:14:33 | 1 | tcatm's cached SHA256 state idea, about 70% faster generating |
| r114 | 2010-07-27 18:14:32 | 25 | added a subset of Crypto++ 5.6.0 with 48% faster ASM SHA-256, combined speedup 2.5x faster vs 0.3.3, thanks BlackEye for figuring out the alignment problem |
| r115 | 2010-07-27 19:43:04 | 1 | better IsInitialBlockDownload |
| r116 | 2010-07-28 21:11:09 | 1 | fixed makefile.vc |
| r117 | 2010-07-28 21:17:35 | 1 | fixed makefile.osx |
| r118 | 2010-07-29 15:34:48 | 4 | Fredrik Roubert: simplified makefile.unix with wx-config,<br>misc |
| r119 | 2010-07-29 20:27:12 | 6 | reverted makefile.unix wx-config -- version 0.3.6 |
| r120 | 2010-07-30 23:22:55 | 2 | simplified makefile.unix, updated build-unix.txt instructions to include boost 1.37 |
| r121 | 2010-07-31 19:15:48 | 6 | fixed segfault in bignum.h,<br>additional security limits,<br>refactoring<br>-- version 0.3.7 |
| r122 | 2010-08-03 18:25:05 | 8 | new safety feature displays a warning message and locks down RPC if it detects a problem that may require an upgrade<br>-- version 0.3.8 |
| r124 | 2010-08-09 19:54:40 | 5 | enable SSE2 in all builds to fix crypto++ SHA-256 on 64-bit |
| r125 | 2010-08-09 20:00:17 | 4 | always make 8 outbound connections even if have inbound,<br>limit one outbound connection per a.b.?.? range,<br>switch -maxconnections=# |
| r126 | 2010-08-10 19:21:17 | 4 | json-spirit print reals with 8 decimal places,<br>bitcoind help <command> instead of bitcoind <command> -? |
| r127 | 2010-08-10 22:55:23 | 4 | gethashespersec and added version and hashespersec to getinfo |
| r128 | 2010-08-10 23:43:37 | 1 | disable SSE2 on 32-bit |
| r129 | 2010-08-11 01:38:24 | 1 | fix build, thanks jgarzik |
| r130 | 2010-08-12 21:13:43 | 20 | fix -datadir=./subdir relative path,<br>autostart off by default except on windows,<br>fix occasional "vector iterator not dereferencable" assertion with msvc,<br>fix readlink compile warning on linux build,<br>use sys/param.h and BSD define instead of __BSD__,<br>-paytxfee switch |
| r131 | 2010-08-15 21:05:16 | 8 | misc changes |
| r132 | 2010-08-15 21:35:24 | 3 | fix for block 74638 overflow output transaction |
| r133 | 2010-08-15 22:21:03 | 2 | scanback check to prevent adding to the 74638 overflow chain |
| r134 | 2010-08-15 22:46:58 | 2 | makefile.unix to build with option to enable tcatm's 4-way SSE2 SHA-256 with -4way switch on Linux<br>-- version 0.3.10 release |
| r135 | 2010-08-16 13:11:32 | 1 | added -march=amdfam10 to sha256.cpp in makefile.unix |
| r136 | 2010-08-16 13:37:00 | 1 | wrap sha256.cpp in FOURWAYSSE2 #ifdef |
| r137 | 2010-08-16 17:05:50 | 6 | blocks-1,<br>verify block chain on load, so wouldn't have needed to delete blk*.dat, it would have done a reorg automatically |
| r138 | 2010-08-16 17:51:10 | 1 | erase the bad chain after disconnecting it |
| r139 | 2010-08-16 18:46:02 | 3 | do an extra CheckBlock in ConnectBlock |
| r140 | 2010-08-19 22:43:19 | 5 | block index checking on load, extra redundant checks, misc refactoring |
| r141 | 2010-08-20 16:55:14 | 6 | warning message if clock is too far off |
| r142 | 2010-08-25 00:05:37 | 8 | alert system<br>-- version 0.3.11 |
| r143 | 2010-08-25 14:18:56 | 1 | more rpc methods allowed in safe mode |
| r144 | 2010-08-25 16:33:38 | 1 | change switch name to -disablesafemode |
| r145 | 2010-08-25 17:53:09 | 1 | added -testsafemode switch<br>-- version 0.3.11 release |
| r146 | 2010-08-29 16:58:15 | 65 | propset svn:eol-style native |
| r147 | 2010-09-06 21:03:04 | 4 | Gavin Andresen: json-rpc return standard error objects with error code numbers,<br>json-rpc command line client return exit code,<br>added rpc backupwallet command |
| r148 | 2010-09-07 01:12:53 | 18 | cleanup,<br>catch some recoverable exceptions and continue<br>-- version 0.3.12 release |
| r149 | 2010-09-08 19:24:32 | 5 | Gavin Andresen: clean shutdown on SIGTERM |
| r150 | 2010-09-09 01:00:40 | 4 | try to auto-detect whether to use 128-bit 4-way SSE2 |
| r151 | 2010-09-10 16:58:59 | 3 | fix problem sending the last cent with sub-cent fractional change |
| r152 | 2010-09-10 18:07:48 | 1 | fix build on non-intel architectures, thanks teknohog |
| r153 | 2010-09-12 17:30:15 | 2 | dropped DB_PRIVATE from dbenv.open |
| r154 | 2010-09-13 22:14:24 | 4 | reorganize BitcoinMiner to make it easier to add different SHA256 routines |
| r155 | 2010-09-15 22:10:13 | 5 | config option -rpcallowip= to accept json-rpc connections from another machine |
| r156 | 2010-09-19 21:20:34 | 3 | only accept transactions sent by IP address if -allowreceivebyip is specified |
| r157 | 2010-09-23 16:01:44 | 3 | changed free transactions per block threshold |
| r158 | 2010-09-30 16:23:07 | 22 | don't count or spend payments until they have 1 confirmation,<br>misc cleanup,<br>changed internal version number from 312 to 31300<br>-- version 0.3.13 |
| r159 | 2010-09-30 23:54:15 | 2 | fixed linux build,<br>dkaparis: _WIN32_WINNT 0x500<br>-- version 0.3.13 release |
| r160 | 2010-10-04 01:40:50 | 5 | Russian translation by eurekafag |
| r161 | 2010-10-06 02:19:47 | 4 | recursive function to determine if own unconfirmed transaction can be spent |
| r162 | 2010-10-06 15:43:04 | 2 | updated Russian translation |
| r163 | 2010-10-09 19:33:35 | 8 | key pool for safer wallet backup |
| r164 | 2010-10-11 15:12:17 | 2 | dkaparis: boost::bind build fix for c++0x |
| r168 | 2010-10-19 17:16:51 | 14 | Gavin's TEST network as -testnet switch, misc fixes |
| r170 | 2010-10-20 16:12:23 | 5 | Gavin Andresen: multiple instance check, -testnet use port 18333 |
| r171 | 2010-10-21 16:47:16 | 3 | -- version 0.3.14 release |
| r173 | 2010-10-23 17:43:53 | 8 | bugfixes from Dean Gores,<br>addr system changes,<br>make sure no gen before block 74000 |
| r176 | 2010-11-08 22:06:07 | 6 | -paytxfee is now per KB,<br>BitcoinMiner prioritise transactions by how old their dependencies are |
| r177 | 2010-11-09 19:47:07 | 2 | SelectCoins first pass tries not to use coins with less than 6 confirmations |
| r179 | 2010-11-14 00:06:10 | 2 | -- version 0.3.15 release |
| r184 | 2010-11-19 20:22:46 | 3 | efficiently sort transaction dependencies in one pass |
| r185 | 2010-11-19 23:37:05 | 3 | require some minimal priority for free transactions to slow down transaction spam |
| r186 | 2010-11-20 02:12:03 | 2 | small bugfix |
| r187 | 2010-11-21 22:46:19 | 6 | added transaction fee setting in UI options menu,<br>cut free transaction area from 50KB to 26KB |
| r189 | 2010-11-23 19:16:36 | 10 | new getwork |
| r190 | 2010-11-25 16:40:25 | 2 | still working on account-based commands getbalance, move and sendfrom, they're only for testing for now |
| r191 | 2010-11-25 20:41:57 | 5 | -- version 0.3.17 release |
| r192 | 2010-11-27 23:12:41 | 2 | added boost tuples to serialize.h |
| r195 | 2010-12-05 09:29:30 | 6 | preps for future client-only mode,<br>jgarzik's initial download speedup |
| r196 | 2010-12-06 15:59:28 | 3 | fix wallet.dat compatibility problem if you downgrade from 0.3.17 and then upgrade again |
| r198 | 2010-12-08 23:23:48 | 5 | -- version 0.3.18 release |
| r199 | 2010-12-12 18:20:36 | 3 | added some DoS limits, removed safe mode |
| r200 | 2010-12-12 18:38:02 | 3 | correction |
| r201 | 2010-12-13 16:26:14 | 22 | -- version 0.3.19 release |
| r202 | 2010-12-15 22:43:51 | 5 | get external ip from irc |
