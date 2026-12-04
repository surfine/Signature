# No.002 回彈捲動

首次出貨：2008-07-11，iPhone 2.0 軟體（最早可查的官方記錄；2007 年的第一代 iPhone 是否已有，見「未解」）[^6][^7]

> 捲到盡頭時，畫面不會突然停住。它會像撞上牆的彈性球，往回彈一下。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2007-01-07　Apple 申請專利〈Application programming interfaces for scrolling operations〉：程式透過「set bounce call」設定回彈的上下限；捲動結束時，若內容邊緣之外的區域還露在畫面上，被捲動的區域就往反方向彈回。發明人：Andrew Platzer、Scott Herz。[^1]
- 2007-01-07　Apple 提出臨時申請 60/883,801〈List Scrolling and Document Translation on a Touch-Screen Display〉。[^2]
- 2007-01-09　Apple 發表 iPhone，新聞稿寫：手指一撥，就能捲動整份歌曲、演出者與專輯清單。[^4]
- 2007-06-29　iPhone 在美國的 Apple 直營店開賣。[^5]
- 2007-12-14　Apple 以上述臨時申請為基礎，正式申請〈List scrolling and document translation, scaling, and rotation on a touch-screen display〉；2008-12-23 核准為 US 7,469,381。發明人：Bas Ording。[^2]
- 2008-07-11　iPhone 2.0 軟體推出，所有 iPhone 可免費更新。[^6] 開發者介面 UIScrollView 的 `bounces` 屬性從 iOS 2.0 起提供，文件說明它控制捲動視圖是否越過內容邊緣再彈回。[^7]
- 2010-11-30　US 7,844,915 核准。首頁列出的參考文獻包括 1995 年的論文〈Elastic Graphical Interfaces for Precise Data Manipulation〉，標有審查委員引用的記號。作者：Toshiyuki Masui。[^1]
- 2011-01-28　WebKit 開源專案的程式碼庫收錄提交〈Add basic rubber banding support〉：為 Mac 版的捲動動畫程式（ScrollAnimatorMac）加入基本的回彈捲動。作者：Sam Weinig。審查：Maciej Stachowiak。[^9]
- 2011-11-02　同一發明的歐洲專利 EP 2 126 678 B1 核准。說明書寫到：清單捲到開頭或結尾時，畫面像是從視窗邊界彈開，模擬一顆有黏性或彈性的球撞上牆；放手後清單往反方向捲回，讓清單盡頭看起來像是用彈性連在螢幕邊緣上。發明人：ORDING, Bas。[^3]
- 2014-03-12　中國的對應案核准為 CN 101542424 B〈触摸屏显示器上的列表滚动和文档平移、缩放和旋转〉，2009-09-23 先行公開。發明人：B·奥丁。[^8]

## 說法

- Signature，2026-12-02：US 7,844,915 的 set bounce call 與 UIScrollView 的 `bounces` 屬性描述相符；Apple 沒有說明兩者的關係。

## 未解

- 2007-06-29 開賣的第一代 iPhone 已經會回彈嗎？目前找到的官方文件，最早只到 iPhone 2.0 軟體。
- Bas Ording 的介面專利，和 Andrew Platzer、Scott Herz 的 API 專利，在 Apple 內部是怎麼分工的？
- WebKit 2011 年的回彈捲動提交寫的是 Mac 版的實作；iPhone 上的回彈用的是不是同一套程式，提交記錄沒有說明。
- Apple 與 Samsung 在美國加州北區聯邦地方法院的訴訟（案號 5:11-cv-01846）涉及 US 7,469,381。判決書與證詞還沒取得：CourtListener 和 Justia 都拒絕自動抓取，需要從 PACER 或人工取得。

## 原件

[^1]: US 7,844,915，2007-01-07 申請，2010-11-30 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7844915
[^2]: US 7,469,381，2007-12-14 申請，2008-12-23 核准；臨時申請 60/883,801 等六件。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7469381
[^3]: EP 2 126 678 B1，2011-11-02 公告，說明書第 [0119]、[0136] 段。EPO：https://data.epo.org/publication-server/rest/v1.2/patents/EP2126678NWB1/document.pdf
[^4]: Apple Newsroom〈Apple Reinvents the Phone with iPhone〉，2007-01-09。https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/
[^5]: Apple Newsroom〈iPhone Premieres This Friday Night at Apple Retail Stores〉，2007-06-28。https://www.apple.com/newsroom/2007/06/28iPhone-Premieres-This-Friday-Night-at-Apple-Retail-Stores/
[^6]: Apple Newsroom〈Apple Introduces the New iPhone 3G〉，2008-06-09。https://www.apple.com/newsroom/2008/06/09Apple-Introduces-the-New-iPhone-3G/
[^7]: Apple 開發者文件〈bounces〉（UIScrollView），2026-12-02 讀取。https://developer.apple.com/documentation/uikit/uiscrollview/bounces
[^8]: CN 101542424 B，2008-01-04 申請，2009-09-23 公開，2014-03-12 核准。中國國家知識產權局公告，經 Google Patents 收錄：https://patents.google.com/patent/CN101542424B/zh
[^9]: WebKit 提交 a6324378c60b，2011-01-28。WebKit 程式碼庫（GitHub）：https://github.com/WebKit/WebKit/commit/a6324378c60beaeef49f20e778751ef7c6e5692f
