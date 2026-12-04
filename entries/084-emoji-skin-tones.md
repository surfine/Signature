# No.084 表情符號的膚色

首次出貨：2015-04-08，iOS 8.3[^2][^3]

> 表情符號裡的人物，長久以來只有一種膚色，常是黃色或淺色。iOS 8.3 讓人物表情符號可以選膚色。這靠 Unicode（全球通用的文字編碼標準）裡的膚色修飾符：一組特殊字元，接在人物字元後面，告訴系統用哪一種膚色顯示。膚色依 Fitzpatrick 量表，這是皮膚科用來區分膚色的標準。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2008-11-19　Apple 申請專利〈Portable touch screen device, method, and graphical user interface for using emoji characters〉，申請號 12/274,346。2013-11-12　US 8,584,031 核准。發明人：Bradford Allen Moore、Bas Ording、Elizabeth Caroline Furches、Stephen J. Chick、Kenneth L. Kocienda。說明書寫道：「emoji characters refer to still and animated picture characters that are not text characters in written human languages.」[^1]
- 2015-04-08　Apple 的安全公告寫道：「iOS 8.3 is now available」，郵件日期是 2015-04-08。[^2]
- 2015-04-08　Apple 的 iOS 8 更新說明，iOS 8.3 一節寫道：「Introduces a redesigned Emoji keyboard with over 300 new characters」。[^3]
- 2015-06-09　Unicode 技術報告 #51〈Unicode Emoji〉1.0 版（第 3 次修訂）是第一個核准發表的版本。編輯：Mark Davis（Google Inc.）、Peter Edberg（Apple Inc.）。文件寫道，五個膚色修飾字元預定在 Unicode 8.0 推出，依 Fitzpatrick 量表的六種膚色。[^4]
- 2015-06-17　Unicode 8.0 發布，版本頁列出「symbol modifiers for implementing skin tone diversity」。[^5]

## 那時候

- 1999　Unicode 技術報告 #51 寫道，表情符號出現在日本的行動電話上。2000 年有人提議把 NTT DoCoMo 的表情符號放進 Unicode。各家電信業者的版本不同，手機廠商各用自己的編碼，互相不相容。[^4]
- 2006　Google 開始把日本的表情符號轉成 Unicode 的私有區字元。2007 年 5 月，Unicode 通過把表情符號納入範圍的提案；2007 年 8 月，技術委員會同意編碼表情符號。[^4]
- 2010-10-11　Unicode 6.0 發布，版本頁寫道，新增的 1,000 多個符號中，最主要的是表情符號。[^6]
- 2015-06-09　Unicode 技術報告 #51 寫道，Unicode 的人物表情符號本意是通用的，但沿襲日本電信業者的圖案，常以淺膚色顯示。[^4]

## 同一個問題

- 2015-04-08　Apple｜iOS 8.3：MacRumors 的報導寫道，iOS 8.3 帶來表情符號膚色修飾。[^7]
- 2015-06-17　Unicode｜Unicode 8.0：新增膚色修飾字元。[^5]
- 2016-08-04　Microsoft｜Windows 10 Anniversary Update：Windows 部落格寫道，這次更新釋出 1700 多個新圖形，人物表情符號有五種膚色可選。[^8]
- 2016　Google｜Android 7.0：開發者文件寫道，Android 7.0 帶來包括膚色表情符號在內的新表情符號功能（該頁沒有標示日期）。[^9]

## 說法

- Juli Clover（MacRumors），2015-04-08：iOS 8.3 有很多表情符號的改進，包括依類別排列的新選擇器、有更多家庭組合的新人物表情符號，以及可以改變人物樣貌的膚色修飾。[^7]
- Signature，2026-12-04：US 8,584,031 是 2008 年申請的表情符號鍵盤專利，圖 5A、5B 畫出表情符號分類鍵與鍵盤上的表情符號。它沒有談膚色。Apple 沒有說明這件專利與 iOS 8.3 的膚色功能的關係。

## 未解

- Apple 的 iOS 8.3 更新說明只寫到「redesigned Emoji keyboard with over 300 new characters」，沒有寫膚色。iOS 8.3 內含膚色這一點，本條的出處是 MacRumors 的報導；目前沒有找到 Apple 當年的文件寫明。
- 本條沒有找到描述膚色修飾符的 Apple 專利。代表圖用的是 2008 年的表情符號鍵盤專利。
- iOS 8.3 在 2015-04-08 提供，Unicode 技術報告 #51 的第一個核准版本是 2015-06-09，Unicode 8.0 是 2015-06-17。原件沒有說明 Apple 在 Unicode 8.0 發布前如何實作。
- 膚色修飾符是誰向 Unicode 提出的，目前查到的原件只列出報告的編輯，沒有列出提案者。
- 數量：Unicode 的文件寫五個修飾字元、依六種膚色；Microsoft 的部落格寫五種膚色。這是不同的算法（預設色加五種修飾色），原件沒有逐項對照。

## 原件

[^1]: US 8,584,031 B2，2008-11-19 申請，2013-11-12 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8584031
[^2]: Apple Product Security〈APPLE-SA-2015-04-08-3 iOS 8.3〉，Apple security-announce 郵件列表，Internet Archive 2024-07-03 快照。http://web.archive.org/web/20240703005210/https://lists.apple.com/archives/security-announce/2015/Apr/msg00002.html
[^3]: Apple Support〈About iOS 8 Updates〉（2026-12-04 取得，該頁沒有標示 iOS 8.3 的發布日期）。https://support.apple.com/en-us/102782
[^4]: Unicode Technical Report #51〈Unicode Emoji〉Version 1.0（Revision 3），2015-06-09。https://www.unicode.org/reports/tr51/tr51-3-archive.html
[^5]: Unicode Consortium〈Unicode 8.0.0〉版本頁。https://www.unicode.org/versions/Unicode8.0.0/
[^6]: Unicode Consortium〈Unicode 6.0.0〉版本頁。https://www.unicode.org/versions/Unicode6.0.0/
[^7]: Juli Clover〈Apple Releases iOS 8.3 With Emoji Updates, Wireless CarPlay, Space Bar UI Fix〉，MacRumors，2015-04-08。https://www.macrumors.com/2015/04/08/apple-releases-ios-8-3/
[^8]: Microsoft〈Project Emoji: The Complete Redesign〉，Windows Experience Blog，2016-08-04。https://blogs.windows.com/windowsexperience/2016/08/04/project-emoji-the-complete-redesign/
[^9]: Google〈Android 7.0 for Developers〉，Android 開發者文件（2026-12-04 取得）。https://developer.android.com/about/versions/nougat/android-7.0
