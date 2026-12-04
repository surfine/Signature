# No.080 視窗平鋪

首次出貨：2024-09-16，macOS Sequoia 15[^2]

> 同時開著兩個視窗，想左右對照。一個一個拉邊緣調大小，很花時間。macOS Sequoia 讓你把視窗拖到螢幕邊緣，系統會先顯示它建議的位置，放開手，視窗就停在那裡。這叫平鋪（把視窗排成一格一格，不互相重疊）。也可以排進螢幕的角落。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2015-06-07　Apple 提出臨時申請 62/172,160。[^1]
- 2016-06-02　Apple 申請專利〈Device, method, and graphical user interface for manipulating application windows of virtual desktops〉，申請號 15/171,192。發明人：Kristin Marie Forster、Raymond S. Sepulveda、Eric Lance Wilson、John O. Louch。[^1]
- 2024-08-06　US 12,056,325 核准。[^1]
- 2024-09-16　Apple 新聞稿寫道：「macOS Sequoia, the latest version of the world's most advanced desktop operating system, is available today as a free software update for Mac.」並寫道：「By simply dragging a window to the edge of the screen, macOS Sequoia automatically suggests a tiled position on the user's desktop.」[^2] Apple 的 macOS Sequoia 15 版 Mac 使用手冊寫道：「Window tiling is available in macOS Sequoia 15 or later.」（該頁沒有標示發布日期）[^3]

## 演變

- 2015-09-30　OS X El Capitan 的 Split View：兩個 App 視窗自動並排，各占半個全螢幕。[^4]
- 2022-10-24　macOS Ventura 的幕前調度（Stage Manager）：正在用的視窗放在中間，其他視窗排在左邊。[^17]
- 2024-09-16　macOS Sequoia 15 的視窗平鋪：把視窗拖到螢幕邊緣，放開就定位。[^2]

## 那時候

- 1999-08-31　Apple 發表 22 吋 Cinema Display。它是液晶螢幕，畫面比例像電影一樣寬，1600 × 1024 像素。新聞稿說，它是當時市面上最大的液晶螢幕。[^12]
- 2001-01-09　Apple 發表 Titanium PowerBook G4，螢幕是 15.2 吋的寬螢幕。[^13]
- 2002-01-07　Apple 發表液晶螢幕的 iMac。Steve Jobs 說：「The CRT display is now officially dead.」（映像管螢幕正式退場。）[^14]
- 2008-10-01　Microsoft 在 Windows 7 的開發部落格寫道：解析度的資料顯示，寬螢幕會成為常態。[^15]

## 同一個問題

- 1985-11-20　Microsoft｜Windows 1.0：視窗只能平鋪，不能互相重疊；跳出的對話框與選單除外。[^18][^19]
- 2009-10-22　Microsoft｜Windows 7：把視窗拖到螢幕邊緣，視窗自動調整大小；兩個視窗分別貼到左右邊緣，可以並排對照。[^5][^6]
- 2010-02-09　KDE｜KDE SC 4.4：視窗可以貼齊螢幕的一側，也可以用拖曳來最大化。[^9]
- 2011-04-06　GNOME｜GNOME 3.0：兩個視窗並排平鋪，方便同時使用。[^10][^11]
- 2021-10-05　Microsoft｜Windows 11：滑鼠停在視窗的最大化按鈕上，會顯示幾種版面；選一種，視窗就放進那個位置。[^7][^8]
- 2024-09-16　Apple｜macOS Sequoia 15：把視窗拖到螢幕邊緣，系統顯示建議的平鋪位置，放開手就定位；也能排到角落。[^2]

## 說法

- Dave Matthews（Microsoft），2008-10-01：在寬螢幕上把電子郵件放到最大，一行字會拉到 20 多吋寬。讀文字時，4 到 5 吋寬比較舒服。[^15]
- Stephan Hoefnagels（Microsoft），2009-03-17：螢幕解析度越來越高，寬螢幕越來越普遍，把視窗放到最大，有時反而不好用。Aero Snap 讓視窗拖到螢幕邊緣，就占滿半個螢幕。[^16]
- Signature，2026-12-04：US 12,056,325 說明書寫道，視窗被拖動時會「Display a selection overlay within a first portion of the display that indicates where the corresponding tiled window will be displayed when the window movement input is completed.」圖 7B、7C 畫出視窗被拖到左半或右半時，該半邊出現選取覆蓋層。這和 Apple 在 2024-09-16 所述「系統先建議平鋪位置，放開即定位」相符；Apple 沒有說明專利與產品的關係。

## 未解

- US 12,056,325 的臨時申請提出於 2015-06-07，核准於 2024-08-06，早 Sequoia 發布 6 週。申請書的內容有虛擬桌面（virtual desktops）與平鋪視窗，Apple 的原件沒有說明專利裡哪些設計出現在哪一版 OS X 或 macOS。
- Windows 1.0 只能平鋪，目前的出處是電腦歷史博物館的說明；Microsoft 1985 年的新聞稿，目前找到的段落只寫到可以同時開幾個程式，沒寫視窗怎麼排。
- Apple、Microsoft、KDE、GNOME 的原件各自只寫自己的功能，沒有一份提到另一家的做法。目前沒有找到具名的人公開說過這些設計之間的來源關係。
- Windows 11 的 Snap Layouts 首次出貨日：Microsoft 在 2021-10-04 的文章說，各時區的日期變成 10 月 5 日時開始提供；本條寫 2021-10-05。

## 原件

[^1]: US 12,056,325 B2，2016-06-02 申請（臨時申請 62/172,160，2015-06-07），2024-08-06 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12056325
[^2]: Apple Newsroom〈macOS Sequoia is available today, bringing iPhone Mirroring, Apple Intelligence, and more to Mac〉，2024-09-16。https://www.apple.com/newsroom/2024/09/macos-sequoia-is-available-today/
[^3]: Apple〈Mac window tiling icons & keyboard shortcuts〉，Mac 使用手冊 macOS Sequoia 15 版（2026-12-04 取得）。https://support.apple.com/en-kg/guide/mac-help/mchl9674d0b0/15.0/mac/15.0
[^4]: Apple Newsroom〈OS X El Capitan Available as a Free Update Tomorrow〉，2015-09-29，寫明自 2015-09-30 起提供。https://www.apple.com/newsroom/2015/09/29OS-X-El-Capitan-Available-as-a-Free-Update-Tomorrow/
[^5]: Microsoft Source〈Microsoft Simplifies the PC With Windows 7〉，2009-10-22。https://news.microsoft.com/source/2009/10/22/microsoft-simplifies-the-pc-with-windows-7/
[^6]: Microsoft〈Windows 7 features - Snap〉頁面，Internet Archive 2009-12-30 12:41:00 UTC 的快照。https://web.archive.org/web/20091230124100/http://windows.microsoft.com/en-us/windows7/products/features/snap
[^7]: Windows Experience Blog〈Windows 11: A new era for the PC begins today〉，2021-10-04。https://blogs.windows.com/windowsexperience/2021/10/04/windows-11-a-new-era-for-the-pc-begins-today/
[^8]: Microsoft Support〈Snap your windows〉（2026-12-04 取得，該頁沒有標示發布日期）。https://support.microsoft.com/en-us/windows/snap-your-windows-885a9b1e-a983-a3b1-16cd-c531795e6241
[^9]: KDE〈KDE SC 4.4.0 Caikaku Release Announcement〉，2010-02-09。https://kde.org/announcements/4/4.4.0/
[^10]: GNOME Foundation〈GNOME 3.0 released: better for users, developers〉，2011-04-06。https://blogs.gnome.org/foundation/2011/04/06/gnome-3-0-released-better-for-users-developers-3/
[^11]: GNOME 3.0 Release Notes，Internet Archive 2011-04-09 09:57:01 UTC 的快照。https://web.archive.org/web/20110409095701/http://library.gnome.org/misc/release-notes/3.0/
[^12]: Apple〈Apple Introduces Cinema Display〉新聞稿，1999-08-31，Internet Archive 快照。https://web.archive.org/web/20040603230648/http://www.apple.com:80/pr/library/1999/aug/31cinemadisplay.html
[^13]: Apple〈Apple Unveils One Inch Thick Titanium PowerBook G4〉新聞稿，2001-01-09，Internet Archive 快照。https://web.archive.org/web/20081202235731/http://www.apple.com:80/pr/library/2001/jan/09pbg4.html
[^14]: Apple〈Apple Unveils the New iMac〉新聞稿，2002-01-07，Internet Archive 快照。https://web.archive.org/web/20101222205344/http://www.apple.com/pr/library/2002/jan/07imac.html
[^15]: Microsoft〈Engineering Windows 7〉部落格〈User Interface: Managing Windows windows〉，2008-10-01，Dave Matthews。https://learn.microsoft.com/en-us/archive/blogs/e7/user-interface-managing-windows-windows
[^16]: Microsoft〈Engineering Windows 7〉部落格〈Designing Aero Snap〉，2009-03-17，Stephan Hoefnagels。https://learn.microsoft.com/en-us/archive/blogs/e7/designing-aero-snap
[^17]: Apple Newsroom〈macOS Ventura is now available〉，2022-10-24。https://www.apple.com/newsroom/2022/10/macos-ventura-is-now-available/
[^18]: Microsoft 1985-11-20 新聞稿〈Microsoft Corporation announced today the retail shipment of the Microsoft Windows operating environment〉開頭段落，經 CBS News 轉載（Ray Ozzie 保存的新聞資料袋）。https://www.cbsnews.com/news/blast-from-the-past-microsoft-windows-10-press-kit
[^19]: Computer History Museum〈Microsoft Windows Operating Environment, Version 1.0〉館藏說明（2026-12-04 取得）：「supporting only tiled rather than overlapping windows」。https://www.computerhistory.org/revolution/personal-computers/17/305/1208
