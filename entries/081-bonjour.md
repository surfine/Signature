# No.081 Bonjour

首次出貨：2002-08-23，Mac OS X 10.2 Jaguar（當時名稱 Rendezvous）[^2][^3][^4]

> 把印表機接上網路，電腦要知道它在哪裡、叫什麼。以前要自己輸入位址，或靠 AppleTalk（Apple 在 1984 年的 Macintosh 上用的區域網路協定）。Mac OS X 10.2 的 Rendezvous 讓裝置接上網路後自己宣告「我在這裡，我能做什麼」，電腦自動列出來。後來這項技術改名 Bonjour。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2002-07-17　Apple 在紐約的 Macworld 展發表 Mac OS X 10.2 Jaguar，新聞稿寫道：「Rendezvous, Apple’s revolutionary home networking technology」，並說它讓使用者不用設定，就能經由乙太網路、AirPort、FireWire、USB 或藍牙連接電腦與裝置。同一份新聞稿寫明 Jaguar 預定 8 月 24 日公開發售。[^9]
- 2002-08-23　Apple 新聞稿寫道：Jaguar「will be available on August 23 starting at 10:20 p.m.」。Steve Jobs 在同一份新聞稿說，Jaguar 的新功能包括「Rendezvous networking technology」。[^2]
- 2002-10-14　Apple 的 Rendezvous 網頁（網頁快照）寫道：「Printer manufacturers Epson, HP, and Lexmark are integrating Rendezvous into new printers to enable them to be added and removed from networks without configuration.」同一頁寫道：「When you add your Mac to a network, Mac OS X will then automatically discover and connect to the available Rendezvous-enabled printers and you’re ready to print.」[^3]
- 2003-08-20　Apple 提出臨時申請 60/496,842。2003-09-30　Apple 申請專利〈Method and apparatus for implementing a sleep proxy for services on a network〉，申請號 10/676,573。2006-09-12　US 7,107,442 核准。發明人：Stuart D. Cheshire。說明書寫道：「the devices on network 100 adhere to a plug-and-play protocol, such as Apple Computer, Inc.'s Rendezvous technology.」[^1]
- 2013-02-20　RFC 6762〈Multicast DNS〉與 RFC 6763〈DNS-Based Service Discovery〉發表（IETF 的標準文件）。作者：Stuart Cheshire、Marc Krochmal。兩位的單位都是 Apple Inc.。[^4][^5][^11]

## 演變

- 2002-08-23　Rendezvous 隨 Mac OS X 10.2 出貨。[^2]
- 2004-06　Apple 推出 Rendezvous for Windows，讓 Windows 電腦也能用。[^4]
- 2006-01-03　Apple 的功能網頁（網頁快照）已使用 Bonjour 這個名稱，說明文字和 2002 年的 Rendezvous 頁相同：「Bonjour lets you create an instant network of computers and smart devices just by getting them connected to each other.」[^10]

## 那時候

- 2001　Mac OS 9 的一次更新，讓名稱查詢可以用 Multicast DNS（在同一個區域網路上，用多點傳送詢問名稱）。使用者輸入「MyPrinter.local.」這類名稱，就能開啟印表機的設定網頁。[^4]
- 2002　印表機廠商原本在網路印表機上支援 AppleTalk，RFC 6763 寫道，這些廠商在 Jaguar 之後不久開始採用 Multicast DNS。[^4]
- 2002-09　Apple 以 Apple Public Source License 公開 mDNSResponder（執行這項技術的背景程式）的原始碼。[^4]
- 2002　Apple 的 Rendezvous 網頁寫道，Rendezvous 的技術「open and part of the standards creation process of the IETF」。[^3]

## 同一個問題

- 1984　Apple｜Macintosh：LocalTalk 是低成本的連接方式，AppleTalk 協定讓多台電腦與一台共用的 LaserWriter 印表機溝通。[^8]
- 1999-09　IETF｜Zeroconf：工作小組成立（RFC 6763 的記載）。[^4]
- 2000-09-14　Microsoft｜Windows Me：新聞稿寫道，這是 Microsoft 產品中 Universal Plug and Play 技術的第一次實作。[^6]
- 2002-08-23　Apple｜Mac OS X 10.2：Rendezvous 出貨。[^2]
- 2007-01　Microsoft｜LLMNR：全名 Link-Local Multicast Name Resolution，發表為 RFC 4795，目的是在傳統 DNS 用不了的環境中解析名稱。作者：Bernard Aboba、Dave Thaler、Levon Esibov。[^7]

## 說法

- Stuart Cheshire、Marc Krochmal，2013-02-20：RFC 6763 附錄 G 寫道，1997 年 7 月，Stuart Cheshire 在一個郵件列表上首次提出把 AppleTalk Name Binding Protocol 搬到 IP 上執行；IETF 的 Zeroconf 工作小組在 1999 年 9 月成立；2000 年 4 月，Stuart Cheshire 向 IANA 登記多點傳送位址 224.0.0.251，開始寫程式測試用 Multicast DNS 做服務探索。[^4]
- Stuart Cheshire、Marc Krochmal，2013-02-20：RFC 6763 附錄 G 寫道，具備完整服務探索的 Multicast DNS 回應程式，隨 2002 年 8 月的 Mac OS X 10.2 Jaguar 開始大量送到使用者手上。[^4]
- Signature，2026-12-04：US 7,107,442 談的是睡眠代理（sleep proxy，讓休眠中的裝置仍能被找到的代理）。它的申請日在 Jaguar 出貨之後，說明書只把 Rendezvous 當作印表機自動設定的背景。Apple 沒有說明專利與 Rendezvous 的關係。

## 未解

- 圖頁的代表專利 US 7,107,442 是 2003 年的睡眠代理。本條查過 Stuart D. Cheshire 為發明人、2007 年前申請的 Apple 專利，沒有找到描述 Multicast DNS 服務探索本身的一件。
- 出貨日：2002-07-17 的新聞稿寫 8 月 24 日公開發售，2002-08-23 的新聞稿寫 8 月 23 日晚上 10 點 20 分在零售店開賣。本條採用後者。
- 改名日期：2002-10-14 的網頁寫 Rendezvous，2006-01-03 的網頁寫 Bonjour。目前沒有在 Apple 的原件裡找到宣布改名的那一天。
- Apple、Microsoft 與 IETF 的原件各自只寫自己的做法。目前沒有找到具名的人公開說過這些做法之間的來源關係。
- AppleTalk 協定的發表日期：目前的出處是電腦歷史博物館的館藏說明，只寫到 1984 年的 Macintosh；沒有找到 Apple 當年的原件。

## 原件

[^1]: US 7,107,442 B2，2003-09-30 申請（臨時申請 60/496,842，2003-08-20），2006-09-12 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7107442
[^2]: Apple〈Jaguar “Unleashed” at 10:20 p.m. Tonight〉新聞稿，2002-08-23，Internet Archive 2011-05-15 快照。http://web.archive.org/web/20110515081247/http://www.apple.com/pr/library/2002/aug/23jaguar.html
[^3]: Apple〈Mac OS X - Feature - Rendezvous〉，Internet Archive 2002-10-14 快照。http://web.archive.org/web/20021014085204/http://www.apple.com:80/macosx/jaguar/rendezvous.html
[^4]: RFC 6763〈DNS-Based Service Discovery〉，2013-02，Appendix G。https://www.rfc-editor.org/rfc/rfc6763
[^5]: RFC 6762〈Multicast DNS〉，2013-02。https://www.rfc-editor.org/rfc/rfc6762
[^6]: Microsoft〈Microsoft Announces Immediate Availability Of Windows Millennium Edition (Windows Me)〉，2000-09-14。https://news.microsoft.com/source/2000/09/14/microsoft-announces-immediate-availability-of-windows-millennium-edition-windows-me/
[^7]: RFC 4795〈Link-Local Multicast Name Resolution (LLMNR)〉，2007-01。https://www.rfc-editor.org/rfc/rfc4795
[^8]: Computer History Museum〈LocalTalk local area networking cable〉館藏說明（2026-12-04 取得）。https://www.computerhistory.org/revolution/networking/19/384/2106
[^9]: Apple〈Apple Introduces Mac OS X Jaguar〉新聞稿，2002-07-17，Internet Archive 2009-01-06 快照。http://web.archive.org/web/20090106034604/http://www.apple.com:80/pr/library/2002/jul/17jaguar.html
[^10]: Apple〈Mac OS X - Bonjour〉，Internet Archive 2006-01-03 快照。http://web.archive.org/web/20060103092122/http://www.apple.com:80/macosx/features/bonjour/
[^11]: IETF Datatracker 文件事件記錄，RFC 6762 與 RFC 6763 的 published_rfc 事件，時間 2013-02-20。https://datatracker.ietf.org/api/v1/doc/docevent/?doc__name=rfc6763&type=published_rfc&format=json
