# No.083 HTTP Live Streaming

首次出貨：2009-06-17，iPhone OS 3.0[^2][^9][^4]

> 用手機看影片，網路時快時慢。如果一支影片只有一種畫質，網路慢時就停下來緩衝。HTTP Live Streaming 把影片切成幾秒一段的小檔，同一支影片準備好幾種畫質。播放器邊看邊量網速，網速變慢就換到畫質較低的那一份，網速變快再換回來。它從 iPhone OS 3.0 開始內建。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2009-03-15　Apple 開發者文件〈iPhone Streaming Media Guide for Web Developers〉（後來改了標題）的修訂記錄寫道：「New document that describes live streaming of audio and video over HTTP for iPhone.」[^3]
- 2009-06-04　同一份文件的修訂記錄寫道：「Added sample code, QuickTime X support.」[^3]
- 2009-06-08　Apple 新聞稿寫道：「iPhone OS 3.0 software will be available on June 17 as a free software update via iTunes 8.2 or later for all iPhone customers.」[^2]
- 2010-02-05　同一份文件的修訂記錄寫道：「Defines requirement for apps to use HTTP Live Streaming for video over cellular networks and requirement for 64 Kbps streams.」[^3]
- 2017-08-31　RFC 8216〈HTTP Live Streaming〉發表，類別是 Informational（供參考，不是網際網路標準）。作者：Roger Pantos、William May, Jr.。Roger Pantos 是編輯，單位是 Apple, Inc.；William May, Jr. 的單位是 Major League Baseball Advanced Media。RFC 寫道，這份規格的 Internet-Draft（網際網路草案）在 2009 年第一次發表。[^4][^5]
- 2022-10-17　Apple 申請專利〈Systems and methods of using a media bit rate curve for streaming bit rate adaption〉，申請號 18/046,985（臨時申請 63/257,711，2021-10-20）。2025-06-24　US 12,341,841 核准。發明人：Roger N. Pantos。說明書寫道：「While playing, the player can switch to a different bit rate tier that is better matched to the current network download speed to optimize the user experience.」[^1]

## 演變

- 2009-06-17　iPhone OS 3.0：iPhone 內建播放 HTTP Live Streaming 的程式；Apple 文件寫明 iOS 3.0 以後的裝置都內建。[^9][^4]
- 2009-06-04　QuickTime X 支援（Apple 文件的修訂記錄）；RFC 8216 寫明 Mac OS X 10.6 的 QuickTime Player 使用這個格式。[^3][^4]
- 2010-02-05　Apple 要求：在行動網路上傳送大量音訊或影片的 iPhone 與 iPad App，必須使用 HTTP Live Streaming。[^9]
- 2017-08-31　RFC 8216：規格以 RFC 公開，版本 7。[^4]

## 那時候

- 2009-03-15　Apple 開發者文件的第一版寫的是給 iPhone 用的影片串流。[^3]
- 2010-02-05　Apple 的要求寫明「64 Kbps」的串流（每秒 64 千位元，比一般寬頻慢得多）。[^3]
- 2010-04　Steve Jobs 在 Apple 網站的公開信〈Thoughts on Flash〉寫道，Adobe 一再說 Apple 的行動裝置看不到「the full web」，因為網路上 75% 的影片是 Flash 格式。[^10]

## 同一個問題

- 2008-10-28　Microsoft｜IIS 7.0 Smooth Streaming：新聞稿寫道，這項新的網頁伺服器技術依連線速度的變化，即時調整影片串流的畫質。[^6]
- 2009-06-17　Apple｜iPhone OS 3.0：HTTP Live Streaming 內建於 iPhone。[^2][^9]
- 2010-08-04　Adobe｜HTTP Dynamic Streaming：Adobe 的 Flash Media Server 網頁（網頁快照）已列出這項技術，支援「adaptive bitrate streaming」，用於 Flash Player 10.1 與 Adobe AIR 2。[^7]
- 2012-04　ISO 與 IEC｜ISO/IEC 23009-1：Dynamic adaptive streaming over HTTP（DASH）第 1 部分，第一版出版。[^8]
- 2017-08-31　IETF 的獨立投稿｜RFC 8216：描述 HTTP Live Streaming。[^4][^5]

## 說法

- Roger Pantos，2017-08-31：RFC 8216 的作者是 Roger Pantos 與 William May, Jr.，內文寫道，HTTP Live Streaming 讓接收端依目前的網路狀況調整媒體的位元率，以便在最好的畫質下不中斷地播放；Internet-Draft 在 2009 年第一次發表後，已由許多內容製作者、工具廠商、發行者與裝置廠商實作與部署。[^4][^5]
- Signature，2026-12-04：US 12,341,841 說明書寫到，在 HTTP Live Streaming 這類系統中，播放清單列出每一檔畫質的最高位元率，播放器依網路速度換檔。這和 Apple 文件所述「播放軟體隨網路頻寬變化，聰明地切換串流」相符；Apple 沒有說明這件 2022 年的專利與 2009 年的出貨之間的關係。

## 未解

- 首次出貨日 2009-06-17 取自 Apple 新聞稿的預告（2009-06-08）與 Apple 文件寫明 iOS 3.0 內建；目前沒有找到 Apple 在 2009-06-17 當天、寫明 HTTP Live Streaming 已提供的文件。
- 說明文件的第一版（2009-03-15）比 iPhone OS 3.0 的預定提供日早約三個月；Apple 的原件沒有寫那段期間誰能用這項功能。
- 這件專利的申請日是 2022-10-17，晚於出貨十三年多。它描述位元率換檔，沒有對應 2009 年的第一代設計。
- RFC 8216 是獨立投稿的參考文件，不是 IETF 的標準。DASH 是 ISO 與 IEC 的標準。各家的原件只寫自己的做法；目前沒有找到具名的人公開說過這些做法之間的來源關係。
- Microsoft 的新聞稿是 2008-10-28 的「introducing」；Adobe 的網頁快照日期是 2010-08-04。兩家各自的出貨日，本條沒有核對。

## 原件

[^1]: US 12,341,841 B2，2022-10-17 申請（臨時申請 63/257,711，2021-10-20），2025-06-24 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12341841
[^2]: Apple〈Apple Announces the New iPhone 3GS—The Fastest, Most Powerful iPhone Yet〉新聞稿，2009-06-08，Internet Archive 2011-06-08 快照。http://web.archive.org/web/20110608072244/http://www.apple.com/pr/library/2009/06/08iphone.html
[^3]: Apple〈HTTP Live Streaming Overview〉Document Revision History（2026-12-04 取得）。https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/StreamingMediaGuide/RevisionHistory.html
[^4]: RFC 8216〈HTTP Live Streaming〉，2017-08。https://www.rfc-editor.org/rfc/rfc8216
[^5]: IETF Datatracker 文件事件記錄，RFC 8216 的 published_rfc 事件，時間 2017-08-31。https://datatracker.ietf.org/api/v1/doc/docevent/?doc__name=rfc8216&type=published_rfc&format=json
[^6]: Microsoft〈Microsoft and Akamai Innovate on Consumer Video Experiences Using Silverlight〉，2008-10-28。https://news.microsoft.com/source/2008/10/28/microsoft-and-akamai-innovate-on-consumer-video-experiences-using-silverlight/
[^7]: Adobe〈Flash Media Server Products〉網頁，Internet Archive 2010-08-04 快照。http://web.archive.org/web/20100804060734/http://www.adobe.com/products/flashmediaserver/
[^8]: ISO〈ISO/IEC 23009-1:2012〉標準目錄頁，Internet Archive 2026-11-20 快照。http://web.archive.org/web/20261120205711/https://www.iso.org/standard/57623.html
[^9]: Apple〈HTTP Live Streaming Overview〉Introduction（2026-12-04 取得）。https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/StreamingMediaGuide/Introduction/Introduction.html
[^10]: Steve Jobs〈Thoughts on Flash〉，Apple，2010-04，Internet Archive 2010-05-02 快照。http://web.archive.org/web/20100502021750/http://www.apple.com:80/hotnews/thoughts-on-flash/
