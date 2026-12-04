# No.082 Happy Eyeballs

首次出貨：2011-07-20，Mac OS X Lion[^3][^4]

> 一個網站常同時有兩種網路位址：IPv4（舊格式，新的位址已經發完）和 IPv6（新格式）。如果其中一種壞了或很慢，電腦可能乾等很久才換另一種，網頁就卡住。Mac OS X Lion 讓系統同時準備兩條路，先連上的就用。這類做法叫 Happy Eyeballs。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2011-01-14　Apple 申請專利〈System and method for collecting and evaluating statistics to establish network connections〉，申請號 13/007,461。2015-07-28　US 9,094,483 核准。發明人：Joshua Verweyst Graessley。說明書寫道，網路統計值「can subsequently be evaluated, either alone or in combination, to determine a "quality level" associated with the TCP socket」。[^2]
- 2011-07-20　Apple 新聞稿寫道：Mac OS X Lion「is available today as a download」（線上下載）。[^3]
- 2012-04-07　RFC 6555〈Happy Eyeballs: Success with Dual-Stack Hosts〉發表。作者：Dan Wing、Andrew Yourtchenko。兩位的單位是 Cisco。[^6][^13]
- 2012-12-14　Apple 申請專利〈Address family preference in multiple network interface environments〉，申請號 13/715,737。2016-08-02　US 9,407,701 核准。發明人：Joshua V. Graessley、Stuart Cheshire。說明書寫道：「processing logic may wait for a predetermined period of time hopefully to receive a second IP address that is supported by the preferred network interface」。[^1]
- 2015-09-09　Apple 新聞稿寫道：iOS 9「will be available on Wednesday, September 16」。[^11]
- 2015-09-29　Apple 新聞稿寫道：OS X El Capitan「is available as a free update starting Wednesday, September 30」。[^12]
- 2016-05-04　Apple 開發者網站寫道：「At WWDC 2015 we announced the transition to IPv6-only network services in iOS 9. Starting June 1, 2016 all apps submitted to the App Store must support IPv6-only networking.」[^10]
- 2017-12-21　RFC 8305〈Happy Eyeballs Version 2: Better Connectivity Using Concurrency〉發表，並寫明它取代 RFC 6555 的演算法描述。作者：David Schinazi、Tommy Pauly。兩位的單位是 Apple Inc.。致謝名單列出 Josh Graessley、Stuart Cheshire 與 Apple 的團隊。[^7][^13]

## 演變

- 2011-07-20　Mac OS X Lion：依 Apple 工程師隔天的說明，系統同時發出 IPv4 與 IPv6 位址的查詢，先收到的先排序，再依路由統計算出的時間，逐個啟動連線。[^3][^4]
- 2015-09-16　iOS 9；2015-09-30　OS X El Capitan：Apple 工程師在 2015-07-09 說，這兩個系統的測試版含有改良版本，收到 IPv6 的答案就立刻連線；先收到的是 IPv4 答案，則等 25 毫秒。[^5][^11][^12]
- 2017-12-21　RFC 8305：第二版，Apple 兩位作者署名。[^7][^13]

## 那時候

- 2011-02-03　Number Resource Organization 發布新聞稿：可分配的 IPv4 位址池已經完全用完。[^8]
- 2012-04　RFC 6555 寫道：因為 IPv4 位址用完，用戶的電腦很可能和別的用戶共用一個 IPv4 位址。[^6]
- 2015-06　Apple 在 WWDC 2015 宣布 iOS 9 轉向只用 IPv6 的網路服務（Apple 2016 年網頁的記載）。[^10]
- 2015-09-24　American Registry for Internet Numbers（ARIN，管理北美地區位址的機構）發布新聞稿：已發出自己位址池裡最後的 IPv4 位址。[^9]
- 2016-06-01　送上 App Store 的 App，必須能在只用 IPv6 的網路上運作。[^10]

## 同一個問題

- 2008　IETF 72｜IAB 全體會議：Stuart Cheshire 的討論，是 RFC 6555 所述機制的靈感來源之一。[^6]
- 2011-07-20　Apple｜Mac OS X Lion：同時查詢 IPv4 與 IPv6，依統計逐個啟動連線。[^4]
- 2012-04-07　IETF｜RFC 6555：描述 Google Chrome 與 Mozilla Firefox 實作的演算法，IPv6 沒有回應時等 300 毫秒，就開始 IPv4 連線。作者：Dan Wing、Andrew Yourtchenko（Cisco）。[^6][^13]
- 2015-07-09　Apple｜iOS 9 與 OS X El Capitan 測試版：偏向 IPv6，25 毫秒的計時器。[^5]
- 2017-12-21　IETF｜RFC 8305：把 RFC 6555 的做法更新為同時處理多個位址與多種位址類型。作者：David Schinazi、Tommy Pauly（Apple Inc.）。[^7][^13]

## 說法

- Josh Graessley（Apple），2011-07-21：Lion 的 CF 與 NS 層框架「Those APIs use something similar to happy eyeballs」，IPv4 與 IPv6 的查詢同時開始，答案到了就處理。他說，多數使用者不在乎走 IPv4 或 IPv6，只在乎連得上；程式碼的目標是讓使用者很快連線。[^4]
- David Schinazi（Apple），2015-07-09：Apple 四年前的實作，目標是不論如何選延遲最低的連線；他們同意網際網路已經變了，現在偏向 IPv6 對使用者有利。他寫道，測試中這讓 IPv4 與 IPv6 的比例，從 iOS 8 與 Yosemite 的大約對半，變成 iOS 9 與 El Capitan 測試版的約 99% IPv6。[^5]
- Dan Wing、Andrew Yourtchenko（Cisco），2012-04-07：RFC 6555 寫道，這個機制的靈感來自 Stuart Cheshire 在 IETF 72 的 IAB 全體會議上的討論、Safari 處理 SRV 記錄的方式，以及 Google Chrome 與 Mozilla Firefox 的實作。[^6][^13]
- Signature，2026-12-04：US 9,407,701 說明書描述，第一個位址不被偏好的網路介面支援時，先等一段時間，期待收到另一個位址；US 9,094,483 說明書描述，依網路統計值替位址排優先順序。這和 Josh Graessley 在 2011-07-21 所述「依路由統計排序、用計時器啟動下一個連線」相符；Apple 沒有說明專利與 Lion 的關係。

## 未解

- 首次出貨日只有兩種出處：Apple 的 Lion 新聞稿，以及 Apple 工程師 2011-07-21 在郵件列表的說明。目前沒有找到 Apple 在 2011 年的文件，直接寫明哪一版 OS 內含這項功能。
- Josh Graessley 的 2011-07-21 說明寫的是 Lion 的 CFSocketStream 一類框架與 getaddrinfo；他說 getaddrinfo 不做同時連線，只依路由統計排序。「系統同時準備兩條路」只適用於前者。
- 「Happy Eyeballs」這個名字是誰取的，目前沒有找到原件。RFC 6555 只說靈感來自 Stuart Cheshire 在 IETF 72 的討論；Graessley 在 2011 年已使用這個詞。
- Apple 工程師 2015-07-09 描述的改良版，寫的是測試版；iOS 9 與 El Capitan 正式版是否相同，目前沒有找到原件。
- 兩件專利的申請日（2011-01-14、2012-12-14）一件早於 Lion 出貨、一件晚於出貨；Apple 沒有說明哪件專利對應哪一版系統。

## 原件

[^1]: US 9,407,701 B2，2012-12-14 申請，2016-08-02 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9407701
[^2]: US 9,094,483 B2，2011-01-14 申請，2015-07-28 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9094483
[^3]: Apple〈Mac OS X Lion Available Today From the Mac App Store〉，2011-07-20（Apple Newsroom 香港英文版）。https://www.apple.com/hk/en/newsroom/2011/07/20Mac-OS-X-Lion-Available-Today-From-the-Mac-App-Store/
[^4]: Josh Graessley〈Re: Lion and IPv6〉，Apple ipv6-dev 郵件列表，2011-07-21，Internet Archive 2017-07-11 快照。http://web.archive.org/web/20170711225936/https://lists.apple.com/archives/ipv6-dev/2011/Jul/msg00009.html
[^5]: David Schinazi〈[v6ops] Apple and IPv6 - Happy Eyeballs〉，IETF v6ops 郵件列表，2015-07-09。https://mailarchive.ietf.org/arch/msg/v6ops/DYiI9v_O66RNbMJsx0NsatFkubQ/
[^6]: RFC 6555〈Happy Eyeballs: Success with Dual-Stack Hosts〉，2012-04。https://www.rfc-editor.org/rfc/rfc6555
[^7]: RFC 8305〈Happy Eyeballs Version 2: Better Connectivity Using Concurrency〉，2017-12。https://www.rfc-editor.org/rfc/rfc8305
[^8]: Number Resource Organization〈Free Pool of IPv4 Address Space Depleted〉，2011-02-03。https://www.nro.net/ipv4-free-pool-depleted
[^9]: ARIN〈ARIN IPv4 Free Pool Runs Dry〉新聞稿，2015-09-24。https://www.arin.net/vault/about/media/releases/20150924
[^10]: Apple Developer News〈Supporting IPv6-only Networks〉，2016-05-04，Internet Archive 快照。http://web.archive.org/web/20260718234535/https://developer.apple.com/news/?id=05042016a
[^11]: Apple Newsroom〈iOS 9 Available as a Free Update for iPhone, iPad & iPod touch Users September 16〉，2015-09-09。https://www.apple.com/newsroom/2015/09/09iOS-9-Available-as-a-Free-Update-for-iPhone-iPad-iPod-touch-Users-September-16/
[^12]: Apple Newsroom〈OS X El Capitan Available as a Free Update Tomorrow〉，2015-09-29。https://www.apple.com/newsroom/2015/09/29OS-X-El-Capitan-Available-as-a-Free-Update-Tomorrow/
[^13]: IETF Datatracker 文件事件記錄，RFC 6555（2012-04-07）與 RFC 8305（2017-12-21）的 published_rfc 事件。https://datatracker.ietf.org/api/v1/doc/docevent/?doc__name=rfc6555&type=published_rfc&format=json
