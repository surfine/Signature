# No.101 車輛動態提示（Vehicle Motion Cues）

首次出貨：2024-09-16，iOS 18[^2][^3]

> 坐在行駛的車上看手機，眼睛看到的畫面是靜止的，身體卻感覺到車子在轉彎、加速、煞車。兩邊的訊息對不上，有些人就會暈車。iOS 18 在螢幕邊緣放幾顆會動的圓點。圓點會跟著車子的動作移動。眼睛看得到車子的動作，兩邊就比較對得上。圓點不會擋住畫面中央的內容。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2022-09-24　Apple 提出臨時申請 63/409,741，標題〈METHODS AND USER INTERFACES BASED ON MOTION〉。[^1]
- 2023-09-22　Apple 申請專利〈Methods and user interfaces based on motion〉，申請號 18/372,032。發明人：Ronak J. Shah、Matthew J. Allen、Felipe Bacim De Araujo E. Silva、Karlin Y. Bark、Daniel K. Boothe、Daniel De Rocha Rosario、Avi S. Khemani、Jean-Pierre M. Mouilleseaux、Samuel B. Schaevitz、Kurt R. Stiehl、Stuart J. Wood。[^1]
- 2024-05-15　Apple 新聞稿宣布新的無障礙功能，寫道：「Vehicle Motion Cues is a new experience for iPhone and iPad that can help reduce motion sickness for passengers in moving vehicles.」並寫道：「animated dots on the edges of the screen represent changes in vehicle motion」。同一篇寫道，裝置用內建的感測器判斷使用者是否在行駛的車輛裡，可以設成自動顯示，也可以在控制中心開關。[^4]
- 2024-09-16　Apple 新聞稿寫道：「Available today, iOS 18」，新的無障礙功能包括「Vehicle Motion Cues, which helps reduce motion sickness for passengers using iPhone in a moving vehicle」。[^2] Apple 支援文件〈About iOS 18 Updates〉寫道：「by placing dots on the screen that move with the vehicle without interfering with content」。[^3]
- 2025-09-23　US 12,423,900 B1 核准。[^1]

## 那時候

- 1978-11-01　Reason JT. 在 Journal of the Royal Society of Medicine 發表論文〈Motion sickness adaptation: a neural mismatch model〉。[^6]
- 2007-01-09　Apple 發表 iPhone。新聞稿寫道，iPhone 內建加速度計，能偵測使用者把裝置從直的轉成橫的。[^10]
- 2010-06-07　Apple 發表 iPhone 4。新聞稿寫道，每支 iPhone 4 內建 3 軸陀螺儀，和加速度計合在一起成為 6 軸動作感測。[^5]
- 2015-10-09　Diels C 與 Bos JE 的論文〈Self-driving carsickness〉上線。摘要預測，自駕車乘客暈車的機會會增加，並寫道自駕車「cannot simply be thought of as living rooms, offices, or entertainment venues on wheels」。[^7]

## 同一個問題

- 2024-09-16　Apple｜iOS 18：螢幕邊緣的圓點隨車子的動作移動；可以自動顯示，也可以在控制中心開關。[^2][^3][^4]
- 2026-09-01　Google｜Android Drop（九月）：Motion Assist 在螢幕上顯示會隨車輛移動的氣泡，要用 Android 17；可以設成在行駛的車輛裡自動開啟，也可以放進快速設定。[^8][^9]

## 說法

- Signature，2026-12-05：US 12,423,900 說明書寫道，動態元素「moves in a direction opposite of the direction of motion」，也寫道裝置判斷自己在車輛裡才顯示動態元素。這和 Apple 在 2024-05-15 所述（偵測到在行駛的車輛裡就回應，圓點代表車子的動作變化）相符。圖 2A 至 2C 畫的是一格一格的圓點，分布在整個網頁畫面上，不只在邊緣；Apple 的新聞稿寫的是螢幕邊緣。Apple 沒有說明專利與產品的關係。

## 未解

- Apple 在 2024-05-15 寫「Research shows」動作暈眩常由視覺與身體感覺的衝突造成，沒有列出是哪些研究。本條「那時候」列的 1978 年論文，Europe PMC 沒有摘要，目前只存到書目，沒有確認它的內容。
- US 12,423,900 的圖 2A 至 2C 與 Apple 所述的「邊緣圓點」畫法不同；說明書沒有說明哪個實施方式對應出貨的畫面。
- Google 的 Motion Assist 說明頁沒有標示發布日期；本條的 2026-09-01 是 Google 部落格文章的日期，各裝置實際開放的日期不同，目前沒有逐一核對。
- 第三方報導提到 2018 年就有 Android App 在螢幕上畫會動的圓點，也提到 Audi 與 holoride 的車內虛擬實境；這兩項目前都沒有取得官方原件，所以沒有列入「同一個問題」。
- Apple 的 2024-09-16 新聞稿與支援文件都沒有說明支援哪些機型；本條沒有查機型限制。

## 原件

[^1]: US 12,423,900 B1，2023-09-22 申請（臨時申請 63/409,741，2022-09-24），2025-09-23 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12423900
[^2]: Apple Newsroom〈iOS 18 is available today, making iPhone more personal and capable than ever〉，2024-09-16。https://www.apple.com/newsroom/2024/09/ios-18-is-available-today-making-iphone-more-personal-and-capable-than-ever/
[^3]: Apple Support〈About iOS 18 Updates〉，Internet Archive 2024-12-30 05:34:24 UTC 的快照（快照中的頁面發布日期為 2024-12-12；該頁沒有標示 iOS 18.0 的發布日期）。https://web.archive.org/web/20241230053424/https://support.apple.com/en-us/121161
[^4]: Apple Newsroom〈Apple announces new accessibility features, including Eye Tracking, Music Haptics, and Vocal Shortcuts〉，2024-05-15。https://www.apple.com/newsroom/2024/05/apple-announces-new-accessibility-features-including-eye-tracking/
[^5]: Apple Newsroom〈Apple Presents iPhone 4〉，2010-06-07。https://www.apple.com/newsroom/2010/06/07Apple-Presents-iPhone-4/
[^6]: Reason JT.〈Motion sickness adaptation: a neural mismatch model〉，Journal of the Royal Society of Medicine 71(11)：819–829，1978。Europe PMC 書目：https://europepmc.org/article/MED/731645
[^7]: Diels C、Bos JE〈Self-driving carsickness〉，Applied Ergonomics 53 Pt B：374–382，2015-10-09 上線。Europe PMC：https://europepmc.org/article/MED/26446454
[^8]: Google The Keyword〈September Android Drop: Remember where you put things, ease motion sickness, and more〉，2026-09-01。https://blog.google/products-and-platforms/platforms/android/android-drop-september-2026/
[^9]: Android Help〈Use motion assist to help reduce motion sickness〉（2026-12-05 取得，該頁沒有標示發布日期）。https://support.google.com/android/answer/18105165?hl=en
[^10]: Apple Newsroom〈Apple Reinvents the Phone with iPhone〉，2007-01-09。https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/
