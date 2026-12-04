# No.002 回彈捲動

首次出貨：2008-07-11，iPhone 2.0 軟體（最早可查的官方記錄；2007 年的第一代 iPhone 是否已有，見「未解」）[^6][^7]

> 捲到盡頭時，畫面不會突然停住。它會像撞上牆的彈性球，往回彈一下。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 演變

- 2008-07-11　iPhone 2.0 軟體：開發者可以用 UIScrollView 的 `bounces` 屬性，讓清單捲過邊緣再彈回。[^6][^7]
- 2011-07-20　Mac OS X Lion：Mac 的捲動視圖加入「彈性」（elasticity）設定，觸控板捲到盡頭也會彈回。新聞稿只寫「new Multi-Touch gestures」。[^19][^20]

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

## 法庭

- 2011-04-26　美國專利商標局｜US 7,469,381 再審查：有人請專利局重新審查這件專利。專利局發出第一份再審查證書（C1）。[^14]
- 2011-08-05　美國國際貿易委員會｜337-TA-797：Apple 告 HTC 與 Exedea，說它們侵害 US 7,469,381 的請求項 1 至 20 等專利。委員會開始調查。[^17]
- 2012-08-24　美國加州北區聯邦地方法院｜Apple v. Samsung（5:11-cv-01846）：陪審團認定，表上每一款 Samsung 產品都侵害 US 7,469,381 的請求項 19，而且是故意的。陪審團也認定，Samsung 沒有證明這一項無效。[^10]
- 2012-12-17　美國加州北區聯邦地方法院｜Apple v. Samsung（5:11-cv-01846）：法院不准 Apple 禁止這些產品販售。[^11]
- 2013-01-29　美國加州北區聯邦地方法院｜Apple v. Samsung（5:11-cv-01846）：法院維持「侵權」與「有效」的認定，但改判侵權不是故意的。[^12]
- 2013-03-01　美國加州北區聯邦地方法院｜Apple v. Samsung（5:11-cv-01846）：法院計算賠償時，認定 Samsung 最早在 2010-08-04 知道這件專利。[^13]
- 2013-07-17　美國專利商標局｜US 7,469,381 再審查：專利局發出第二份再審查證書（C2）。[^14]
- 2013-11-18　美國聯邦巡迴上訴法院｜Apple v. Samsung（2013-1129）：上訴法院要地方法院重新考慮，是否為 US 7,469,381 等三件專利禁止產品販售。[^15]
- 2014-03-06　美國加州北區聯邦地方法院｜Apple v. Samsung（5:11-cv-01846）：法院作出最終判決，Apple 勝訴。[^16]
- 2015-05-18　美國聯邦巡迴上訴法院｜Apple v. Samsung（2014-1335、2015-1029）：上訴法院維持 US 7,469,381 等專利的侵權賠償。[^16]

## 說法

- Signature，2026-12-04：同一個動作有三個名字。2007 年的專利叫它 bounce（彈回），2011 年的 WebKit 提交叫它 rubber banding（橡皮筋），Mac 的開發者文件叫它 elasticity（彈性）。
- Signature，2026-12-02：US 7,844,915 的 set bounce call 與 UIScrollView 的 `bounces` 屬性描述相符；Apple 沒有說明兩者的關係。
- MacRumors，2013-06-13：報導 Apple 剛接獲通知，USPTO 將發出再審查證書，確認 US 7,469,381 的請求項 19；報導並引述 FOSS Patents 的消息。[^18]

## 未解

- 2007-06-29 開賣的第一代 iPhone 已經會回彈嗎？目前找到的官方文件，最早只到 iPhone 2.0 軟體。
- Bas Ording 的介面專利，和 Andrew Platzer、Scott Herz 的 API 專利，在 Apple 內部是怎麼分工的？
- WebKit 2011 年的回彈捲動提交寫的是 Mac 版的實作；iPhone 上的回彈用的是不是同一套程式，提交記錄沒有說明。
- 2011-04-26 與 2013-07-17 的兩份再審查證書（C1、C2）寫了什麼？USPTO 的清單只列公布日與種類碼；證書本文取不到：USPTO 全文庫（ppubs）沒有收，下載網址只回傳原始專利。哪些請求項被確認或取消，目前只有新聞報導，且各家報導的項數不一致。
- ITC 337-TA-797（Apple 對 HTC）怎麼結束的？目前只取得立案公告，終結文件還沒找到。
- 2014-03-06 的最終判決本身、2013-11-21 的損害賠償重審裁決，原文還沒取得；US 7,469,381 在其中各占多少金額，目前沒有原件可答。
- Samsung 在上訴中有沒有就 US 7,469,381 提出主張？2015-05-18 的意見書寫到的專利有效性爭點只有另外兩件專利的請求項，沒提到這一件。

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
[^10]: Apple Inc. v. Samsung Electronics Co., Ltd.，N.D. Cal. 11-CV-01846-LHK，文件 1931「Amended Verdict Form」，2012-08-24。法院網站（改取 Wayback 快照 20241104230954）：https://cand.uscourts.gov/filelibrary/1079/Amended%20Jury%20Verdict.pdf
[^11]: 同案文件 2197「Order Denying Motion for Permanent Injunction」，2012-12-17。https://cand.uscourts.gov/filelibrary/1171/2197.pdf
[^12]: 同案文件 2220「Order Granting in Part and Denying in Part Motion for Judgment as a Matter of Law」，2013-01-29。https://cand.uscourts.gov/filelibrary/1166/2220.pdf
[^13]: 同案文件 2271「Order Re: Damages」，2013-03-01。https://cand.uscourts.gov/filelibrary/1164/03511029601874d5c7781.pdf
[^14]: USPTO「Reexamination Certificates File」（再審查證書清單），2026-11-28 更新，2026-12-04 讀取；列有 US 7,469,381 的 C1（2011-04-26）與 C2（2013-07-17）。https://www.uspto.gov/patents/apply/rexamination/reexamination-certificate
[^15]: Apple Inc. v. Samsung Electronics Co., Ltd.，Federal Circuit 2013-1129，意見書，2013-11-18。https://www.cafc.uscourts.gov/opinions-orders/13-1129.opinion.11-14-2013.1.pdf
[^16]: Apple Inc. v. Samsung Electronics Co., Ltd.，Federal Circuit 2014-1335、2015-1029，意見書，2015-05-18；內文說明 2014-03-06 的最終判決。https://www.cafc.uscourts.gov/opinions-orders/14-1335.opinion.5-14-2015.1.pdf
[^17]: USITC〈Certain Portable Electronic Devices and Related Software; Notice of Institution of Investigation〉，Inv. No. 337-TA-797，Federal Register 76 FR 50253，2011-08-12。govinfo：https://www.govinfo.gov/content/pkg/FR-2011-08-12/pdf/2011-20467.pdf
[^18]: MacRumors〈Key Claim of Apple's 'Rubber Banding' Patent Used Against Samsung Confirmed〉，2013-06-13。https://www.macrumors.com/2013/06/13/key-claim-of-apples-rubber-banding-patent-used-against-samsung-confirmed/
[^19]: Apple Newsroom〈Mac OS X Lion Available Today From the Mac App Store〉，2011-07-20。https://www.apple.com/newsroom/2011/07/20Mac-OS-X-Lion-Available-Today-From-the-Mac-App-Store/
[^20]: Apple 開發者文件〈NSScrollView.Elasticity〉與〈verticalScrollElasticity〉，標示自 macOS 10.7 起提供，2026-12-04 讀取。https://developer.apple.com/documentation/appkit/nsscrollview/elasticity
