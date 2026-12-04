# No.099 剪貼簿貼上提示

首次出貨：2020-09-16，iOS 14[^2][^10]

> 在 iPhone 上複製的文字，會放在一個叫剪貼簿的暫存處。以前，任何 App 都能偷看裡面有什麼，使用者不會知道。iOS 14 改了：App 一讀別的 App 複製的內容，螢幕上方就跳出一條提示，寫著「某某 App 貼上自某某 App」。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2020-03-10　安全研究者 Talal Haj Bakry 與 Tommy Mysk 在 Mysk 部落格發表文章，寫道：「We found that many apps quietly read any text found in the pasteboard every time the app is opened.」[^4]
- 2020-06-19　Apple 提出臨時申請 63/041,797。[^1]
- 2020-06-22　Apple 在 WWDC20 的影片〈Build trust through better privacy〉說：「In iOS 14, we're making it clear to developers and users when apps access pasteboard items from another app.」[^3]
- 2020-06-23　MacRumors 的 Joe Rossignol 寫道，iOS 14 第一個開發者測試版，會在 App 或小工具貼上剪貼簿的文字時通知使用者。[^5]
- 2020-09-16　Apple 新聞稿〈iOS 14 is available today〉，頁面的更新日期是 2020 年 9 月 16 日。[^2]
- 2021-01-29　Apple 申請專利〈Authenticated interface element interactions〉，申請號 17/162,955。發明人：James R. Montgomerie、Jessica Aranda、Patrick Coffman、Julien Freudiger、Matthew Hansen Gamble、Ron Huang、Anant Jain、Glen S. Low、Andrey Pokrovskiy、Stephen J. Rhee、Matthew E. Shepherd、Ansh Shukla、Katherine Skinner、Kyle Martin Sluder、Christopher Soli、Christopher K. Thomas、Guy L. Tribble、John Wilander。[^1]
- 2024-02-06　US 11,895,105 核准。說明書寫道：「FIG. 10 illustrates a system to display a transparency notification associated with a paste operation performed between applications」。[^1]

## 那時候

- 2020-03-10　Mysk 部落格的文章，題目是〈Popular iPhone and iPad Apps Snooping on the Pasteboard〉：研究者發現，許多熱門 App 每次開啟時，都會讀剪貼簿裡的文字。[^4]
- 2020-06-22　Apple 在 WWDC20 把這項改變放進隱私的場次，同一段話說明用意：讓使用者在貼上時得到確認，也讓人看出哪些 App 過度讀取剪貼簿。[^3]

## 同一個問題

- 2019-09-03　Google｜Android 10：Google 發表 Android 10。開發文件寫道，除非 App 是預設輸入法，或是目前在前景的 App，否則在 Android 10 以上不能讀剪貼簿資料。[^6][^7]
- 2020-09-16　Apple｜iOS 14：App 讀別的 App 複製的內容時，螢幕上方跳出提示。[^2][^10]
- 2021-10-04　Google｜Android 12：Google 釋出 Android 12 的 AOSP 原始碼。開發文件寫道，App 第一次讀別的 App 的剪貼簿時，使用者會看到一則短訊息，格式是「APP pasted from your clipboard」。[^8][^9]

## 說法

- Signature，2026-12-04：US 11,895,105 的圖 10 畫出「貼上」之後出現的透明度通知，文字是「Notes pasted from Safari」；iOS 14 的提示也是「某 App 貼上自某 App」的格式。兩者相近；Apple 沒有說明專利與產品的關係。專利的主要內容是另一件事：用經過驗證的介面元件（例如貼上按鈕）讓 App 不經提示讀取剪貼簿。

## 未解

- 首次出貨日 2020-09-16 取自 Apple 的 iOS 14 新聞稿；新聞稿沒有提到剪貼簿。提示本身的來源，是 WWDC20 的影片，與 iOS 14 第一個測試版的報導。目前沒有找到 Apple 在正式版發布後、直接寫「提示已提供」的原件。
- 專利的臨時申請提出於 2020-06-19，比 WWDC20 早 3 天，比 iOS 14 正式版早近 3 個月。專利範圍比提示更廣，Apple 沒有說明 iOS 14 的提示與哪一項請求項對應。
- Android 12 的日期取自 AOSP 發布文章（2021-10-04）；Android 12 在手機上的出貨日，目前沒有找到附日期的原件。

## 原件

[^1]: US 11,895,105 B2，2021-01-29 申請（臨時申請 63/041,797，2020-06-19），2024-02-06 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11895105
[^2]: Apple Newsroom〈iOS 14 is available today〉，更新日期 2020-09-16。https://www.apple.com/newsroom/2020/09/ios-14-is-available-today/
[^3]: Apple Developer〈Build trust through better privacy〉，WWDC20 影片 10676。https://developer.apple.com/videos/play/wwdc2020/10676/
[^4]: Mysk Blog〈Popular iPhone and iPad Apps Snooping on the Pasteboard〉，2020-03-10，Talal Haj Bakry、Tommy Mysk。https://www.mysk.blog/2020/03/10/popular-iphone-and-ipad-apps-snooping-on-the-pasteboard/
[^5]: MacRumors〈iOS 14 Notifies Users When an App or Widget Reads Your Clipboard〉，2020-06-23，Joe Rossignol。https://www.macrumors.com/2020/06/23/ios-14-clipboard-pasted-notifications/
[^6]: Android Developers〈Privacy changes in Android 10〉（2026-12-04 取得，該頁沒有標示發布日期）。https://developer.android.com/about/versions/10/privacy/changes
[^7]: Google〈10 things to know about Android 10〉，2019-09-03，Dave Burke。https://blog.google/products/android/android-10/
[^8]: Android Developers〈Behavior changes: all apps〉Android 12 版（2026-12-04 取得，該頁沒有標示發布日期）。https://developer.android.com/about/versions/12/behavior-changes-all
[^9]: Android Developers Blog〈Android 12 is live in AOSP!〉，2021-10-04。https://android-developers.googleblog.com/2021/10/android-12-is-live-in-aosp.html
[^10]: Apple 開發者文件〈UIPasteboard〉，寫道：「Starting in iOS 14, the system notifies the user when an app gets general pasteboard content that originates in a different app without user intent.」2026-12-04 讀取。https://developer.apple.com/documentation/uikit/uipasteboard
