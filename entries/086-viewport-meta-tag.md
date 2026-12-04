# No.086 網頁的 viewport 標籤

首次出貨：2007-06-29，iPhone 的 Safari[^2][^3]

> 2007 年的網頁，大多是為電腦螢幕做的，寬度約 980 像素；iPhone 的螢幕只有 320 像素寬。所以 iPhone 的 Safari 先把網頁排成 980 像素寬，再整個縮小到螢幕裡，你用兩指拉開來放大。這對電腦版網頁很好用。但如果網站專門為手機做了窄版，縮小反而讓字變得太小。viewport 標籤是網頁開頭的一行字，讓網頁自己告訴 Safari：用多寬來排版、一開始放大幾倍。viewport 是「可視區域」的意思。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2007-01-09　Apple 新聞稿寫道：「Users can see any web page the way it was designed to be seen, and then easily zoom in to expand any section」，也就是在觸控螢幕上點一下，就能放大某一塊。[^4]
- 2007-06-28　Apple 新聞稿寫道：iPhone 在 2007-06-29 下午 6 點（當地時間）開賣。[^2]
- 2007-07-02　Christopher Allen 在 iPhoneWebDev 郵件群組發文，寫道：「we have to carefully set viewport tags, as a site without them can actually look worse then an ordinary website when viewed on the iPhone.」並貼出一行 `<meta name="viewport" content="width=320; user-scalable=false" />`。[^7]
- 2007-07-05　Apple 的開發者網頁〈Optimizing Web Applications and Content for iPhone〉（網頁快照）寫道：「When Safari first loads a webpage, it sets the initial scale to fit the webpage completely width-wise on the iPhone screen. Safari on iPhone also sets the viewport width to 980 pixels, the width of most webpages.」並列出兩個範例：`<meta name="viewport" content="width = 320" />` 與 `<meta name="viewport" content="initial-scale=2.3, user-scalable=no" />`。[^3]
- 2007-09-27　Apple 的〈Safari Web Content Guide〉修訂紀錄寫道，這一版「Completely revised to describe how to create web content for Safari on the desktop and Safari on iPhone using Web 2.0 technologies」。[^6]
- 2008-02-05　Apple 的〈Safari Web Content Guide for iPhone〉寫道：viewport 寬度的預設值是 980 像素；常數 device-width 與 device-height（裝置本身的寬與高）「are available in iPhone 1.1.1 and later」。[^5]
- 2008-03-04　Apple 申請專利〈Touch event model for web pages〉，申請號 12/042,067。發明人：Richard Williamson、Gregory Dennis Bolsinga、Tim Omernick。[^1]
- 2014-05-06　US 8,717,305 核准。說明書寫道：「The browser may be hosted on a portable device, such as the multi-touch capable device 400 of FIG. 4.」說明書的範例網頁裡有一行 `<meta name="viewport" content="initial-scale=1.0" />`。[^1]

## 那時候

- 1998-04-30　WAP Forum 的架構規格寫道：手持的無線裝置「present a more constrained computing environment compared to desktop computers」，其中一項限制是「Smaller displays」。WAP 是手機上網的標準，當時的網頁要改寫成另一種格式（WML）才能在手機上看。[^10]
- 2005-08-10　Opera Software 新聞稿寫道：「Mobile Web surfing has until now been limited to more advanced phones that are capable of running a browser」，並寫道，這包括「the vast majority of today’s WAP-enabled phones」。[^9]
- 2008-02-05　Apple 的〈Safari Web Content Guide for iPhone〉寫道：「Safari on iPhone is not a miniature web browser—it is a full web browser that renders pages as designed—therefore, there is no need for Safari on iPhone to support Wireless Markup Language (WML).」[^5]

## 同一個問題

- 2005-08-10　Opera Software｜Opera Mini：手機只跑一個小的 Java 程式，網頁由 Opera 的伺服器先處理，再送到手機。新聞稿說它當時是由挪威的 TV2 試辦，較廣的供應日期另行公布。[^9]
- 2007-06-29　Apple｜iPhone Safari：把網頁排成 980 像素寬再縮小，用 viewport 標籤讓網頁改寫寬度與縮放。[^3]
- 2011-09-15　W3C｜CSS Device Adaptation 第一份工作草案：把視窗的大小、縮放與方向，改用 CSS 規則來指定。[^8]

## 說法

- Rune Lillesveen（Opera Software），2011-09-15：他是這份 W3C 草案的編輯。他寫道，這個標籤「was first implemented by Apple for the Safari/iPhone browser, but has since been implemented for the Opera, Android, and Fennec browsers」。他也寫道：這些實作不完全相容，這份規格要把 viewport 標籤提供的功能，用 CSS 標準化。[^8]
- Signature，2026-12-04：US 8,717,305 的申請日（2008-03-04）晚於 iPhone 開賣；它談的是觸控事件，不是 viewport。專利的範例網頁寫了一行 viewport 標籤，並說這個瀏覽器可以放在觸控裝置上。這顯示 Apple 在 2008 年的文件裡，把這個標籤當成網頁在觸控裝置上的一般寫法；Apple 沒有說明專利與這個標籤的關係。

## 未解

- 2007-06-29 當天、說明 viewport 標籤的 Apple 原件，目前沒有找到。Apple 最早的原件是 2007-07-05 的網頁快照（開賣後 6 天），與 2007-09-27 的指南修訂紀錄；開賣 3 天後的郵件群組貼文已經在用這個標籤。「這個標籤隨 iPhone 開賣就有」是根據這三份原件推出，不是 Apple 的明文說法。
- device-width 與 device-height 從 iPhone 1.1.1 才有。iPhone 1.1.1 的發布日期，Apple 的原件目前沒有取得；2007-07-05 的網頁範例用的是數字 320，不是 device-width。
- 誰在 Apple 設計了這個標籤，Apple 的原件沒有寫。US 8,717,305 的三位發明人談的是觸控事件；他們與 viewport 標籤的關係，目前沒有找到說明。
- 「980 像素是多數網頁的寬度」是 Apple 文件裡的說法，Apple 沒有附上資料。
- 2005-08-10 的 Opera Mini 是試辦；它後來的供應日期，目前沒有取得原件。
- Microsoft 的 IE 與 Mozilla 的做法，目前沒有找到原件，這條沒有列。

## 原件

[^1]: US 8,717,305 B2，2008-03-04 申請，2014-05-06 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8717305
[^2]: Apple Newsroom〈iPhone Premieres This Friday Night at Apple Retail Stores〉，2007-06-28。https://www.apple.com/newsroom/2007/06/28iPhone-Premieres-This-Friday-Night-at-Apple-Retail-Stores/
[^3]: Apple Developer Connection〈Optimizing Web Applications and Content for iPhone〉，Internet Archive 2007-07-05 02:28:57 UTC 的快照。http://web.archive.org/web/20070705022857/http://developer.apple.com/iphone/designingcontent.html
[^4]: Apple Newsroom〈Apple Reinvents the Phone with iPhone〉，2007-01-09。https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/
[^5]: Apple〈Safari Web Content Guide for iPhone〉PDF，版次 2008-02-05，Internet Archive 2008-02-23 23:31:30 UTC 的快照。http://web.archive.org/web/20080223233130/http://developer.apple.com/documentation/AppleApplications/Reference/SafariWebContent/SafariWebContent.pdf
[^6]: Apple〈Safari Web Content Guide〉Document Revision History（2026-12-04 取得）。https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/RevisionHistory.html
[^7]: iPhoneWebDev 郵件群組〈More on meta viewports tag〉，Christopher Allen，2007-07-02。https://groups.google.com/g/iphonewebdev/c/9DSTqCjf_bM
[^8]: W3C〈CSS Device Adaptation〉Working Draft，2011-09-15，編輯 Rune Lillesveen（Opera Software）。https://www.w3.org/TR/2011/WD-css-device-adapt-20110915/
[^9]: Opera Software 新聞稿〈Have WAP but want WEB? Introducing Opera Mini for mobile phones〉，2005-08-10。https://press.opera.com/2005/08/10/have-wap-but-want-web-introducing-opera-minia%c2%a2-for-mobile-phones/
[^10]: WAP Forum〈Wireless Application Protocol Architecture Specification〉，Version 30-Apr-1998。http://www.wapforum.org/what/technical/arch-30-apr-98.pdf
