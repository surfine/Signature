# No.089 離線也找得到：「尋找」網路

首次出貨：2019-09-19，iOS 13；Mac 版 2019-10-07，macOS Catalina[^2][^3][^7]

> 手機掉了，又沒有網路，地圖上就看不到它。iOS 13 的「尋找」讓附近的 Apple 裝置幫忙。遺失的裝置用藍牙（短距離無線訊號）廣播一把公鑰（加密用的一把鎖，只有主人手上有對應的鑰匙）。路過的 iPhone、iPad、Mac 收到後，用這把公鑰把自己看到的位置加密，傳給 Apple。Apple 讀不到內容，也不知道是誰找到了誰的裝置。主人用自己的私鑰解開，才看得到位置。公鑰大約每 15 分鐘換一把，旁人不能靠同一個識別碼追蹤它。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2019-04-17　US 12,581,268 的相關申請資料，最早的日期是這一天；另有 2019-06-01 與 2019-09-09。[^1]
- 2019-06-03　Apple 預覽 macOS Catalina 的新聞稿寫道：「with the new Find My app, the location of a lost or stolen Mac can be securely and anonymously relayed back to its owner by other Apple devices, even when it is offline.」[^6]
- 2019-09-19　Apple 發布 iOS 13。〈About iOS 13 Updates〉寫道：「Find My iPhone and Find My Friends combined into a single app with the ability to locate a missing device even if it can't connect to a Wi-Fi or cellular network」。〈About the security content of iOS 13〉寫明 Released September 19, 2019。[^2][^3]
- 2019-10-07　Apple 新聞稿〈macOS Catalina is available today〉寫道：「Find My can help users locate a missing Mac even if it’s offline and sleeping by sending out Bluetooth signals that can be detected by Apple devices in use nearby」。[^7]
- 2020-04-15　Apple 申請專利〈Location data harvesting and pruning for wireless accessory devices〉，申請號 17/603,892。[^1]
- 2021-02-18　Apple 平台安全性指南的〈Find My security〉頁面寫道：離線的裝置會用藍牙廣播公鑰，附近的裝置把位置加密後交給 Apple，「Approximately every 15 minutes, the public key is replaced by a new one」。同一頁也寫道：「Apple doesn’t know who the finder is or whose device has been found.」〈Using Find My to locate missing Apple devices〉一頁寫道：「Apple never has the decryption key, so Apple can’t read the location encrypted by the finder.」，並寫明已開啟「尋找我的 iPhone」的裝置，升級到 iOS 13、iPadOS 13.1、macOS 10.15 或更新版本時，離線尋找預設開啟。[^4][^5]
- 2026-03-17　US 12,581,268 核准。說明書寫道：「Embodiments described herein provide techniques to enable secure crowdsourced locator services for lost or misplaced devices that cannot communicate with a wide area network.」發明人：Jonathan R. Schoenberg、Adam M. Driscoll、E. Thomas Erdmann, IV、Emmanuel Lalande、Michael C. Laster、Scott Lopatin、Robert W. Mayor、Siva Ganesh Movva、Munish K. Poonia、Tommy Rochette、Christina Selle、Langford M. Wasada、Swadesh Bhattacharya、Raghunandan K. Pai、Brent M. Ledvina。[^1]

## 那時候

- 2019-06-03　Apple 預覽 macOS Catalina 的新聞稿寫道，所有裝有 T2 安全晶片的 Mac 都支援啟用鎖定（Activation Lock），「to make them less attractive to thieves」。[^6]
- 2019-09-19　在 iOS 13 之前，找裝置與找朋友是兩個 App；iOS 13 的更新說明把「Find My iPhone」與「Find My Friends」合成一個 App。[^2]
- 2021-02-18　Apple 平台安全性指南寫道，「尋找」使用「the hundreds of millions of iPad, iPhone, and Mac devices in active use around the world」。[^4]

## 同一個問題

- 2015-03-31　Tile｜社群協尋：Tile 新聞稿寫道，使用者把 Tile 標成遺失，「the entire community」都能幫忙找；並稱自己建立了「the world's largest lost and found network」。[^8]
- 2019-09-19　Apple｜iOS 13：離線的裝置廣播公鑰，附近的 Apple 裝置把加密後的位置交給 Apple，主人用私鑰解開。[^2][^4]
- 2020-10　Samsung｜SmartThings Find：Samsung 德國新聞室 2021-02-02 的文章寫道，Samsung 在 2020 年 10 月推出這項服務，Galaxy 裝置離線時也能找。2021-02-03 的英文文章說明，SmartTag 離開手機範圍時，「it uses other nearby Galaxy smartphones to detect the SmartTag signal」。[^9][^10]
- 2023-05-02　Apple 與 Google｜共同規格草案：兩家共同向 IETF 提交「Detecting Unwanted Location Trackers」規格草案，目的是讓藍牙追蹤裝置在 iOS 與 Android 上都能被偵測到不當追蹤；Samsung、Tile、Chipolo、eufy Security、Pebblebee 表示支持。[^12]
- 2023-12-20　IETF｜草案 draft-detecting-unwanted-location-trackers-01 列出的作者：B. Ledvina（Apple）、Z. Eddinger（Google）、B. Detwiler（Apple）、S. P. Polatkan（Google）。[^14]
- 2024-04-08　Google｜新版 Find My Device：Google 部落格寫道，它在全球 Android 裝置上推出，從美國與加拿大開始，網路由「over a billion Android devices」組成，離線的手機與平板也能找。[^11]
- 2024-05-13　Apple 與 Google｜不明追蹤器警示：Apple 在 iOS 17.5 提供這項功能，Google 在 Android 6.0 以上的裝置推出；兩家說明，會繼續和 IETF 合作，把規格做成正式標準。[^13]

## 說法

- Ron Huang（Apple 感知與連接副總裁），2023-05-02：「We built AirTag and the Find My network with a set of proactive features to discourage unwanted tracking」。[^12]
- Dave Burke（Google Android 工程副總裁），2023-05-02：「Bluetooth trackers have created tremendous user benefits, but they also bring the potential of unwanted tracking, which requires industrywide action to solve」。[^12]
- Signature，2026-12-04：US 12,581,268 的說明書談到不能連上廣域網路的裝置，由「finder device」協助回報位置，圖 2 畫出 finder device、device locator server 與無線配件。這和 Apple 在 2021-02-18 所述的運作相符；Apple 沒有說明專利與「尋找」的關係。

## 未解

- 平台安全性指南的兩頁都標 2021-02-18 發布，晚於 2019-09-19；目前沒有取得 2019 年當時的版本。
- Apple 沒有公開「尋找」離線網路對應哪一件專利。US 12,581,268 的最早相關申請日是 2019-04-17。另一組專利〈System and method for locating wireless accessories〉的最早相關申請日是 2018-09-28，但說明書含版權聲明，沒有採用。
- 〈About iOS 13 Updates〉沒有標示各版的發布日期；2019-09-19 取自安全性內容頁。iPadOS 13.1 的上市日，目前沒有查到 Apple 的原件。
- Tile 的 2015-03-31 新聞稿只能證明那時已有「社群一起找」的做法，不是它的首次出貨日。
- Samsung 的 2020-10 是德國新聞室在 2021 年的說法；Samsung 2020 年當時的公告，目前沒有取得。
- IETF 草案的作者在原件裡只寫姓名縮寫；草案後來是否成為正式標準，目前沒有查到。
- 平台安全性指南寫明，「尋找」不是在每個國家或地區都能使用。

## 原件

[^1]: US 12,581,268 B2，2020-04-15 申請（最早相關申請日 2019-04-17），2026-03-17 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12581268
[^2]: Apple Support〈About iOS 13 Updates〉（2026-12-04 取得，該頁沒有標示各版發布日期）。https://support.apple.com/118392
[^3]: Apple Support〈About the security content of iOS 13〉（寫明 Released September 19, 2019）。https://support.apple.com/103106
[^4]: Apple Platform Security〈Find My security〉（Published Date: February 18, 2021）。https://support.apple.com/guide/security/sec6cbc80fd0/web
[^5]: Apple Platform Security〈Using Find My to locate missing Apple devices〉（Published Date: February 18, 2021）。https://support.apple.com/guide/security/sece994d0126/web
[^6]: Apple Newsroom〈Apple previews macOS Catalina〉，2019-06-03。https://www.apple.com/newsroom/2019/06/apple-previews-macos-catalina/
[^7]: Apple Newsroom〈macOS Catalina is available today〉，2019-10-07。https://www.apple.com/newsroom/2019/10/macos-catalina-is-available-today/
[^8]: Tile 新聞稿〈Tile Launches Shared Tiles〉，2015-03-31（PR Newswire）。https://prnewswire.com/news-releases/tile-launches-shared-tiles-allowing-couples-roommates-and-friends-to-help-each-other-find-lost-keys-wallets-and-even-the-car-300058802.html
[^9]: Samsung Newsroom Deutschland〈SmartThings Find & Galaxy SmartTag〉，2021-02-02（德文）。https://news.samsung.com/de/smartthings-find-galaxy-smarttag
[^10]: Samsung Newsroom〈[Galaxy SmartTag Review] The Smarter Way to Track Down Your Lost Belongings〉，2021-02-03。https://news.samsung.com/global/galaxy-smarttag-review-the-smarter-way-to-track-down-your-lost-belongings
[^11]: Google 部落格〈5 ways to use the new Find My Device on Android〉，2024-04-08。https://blog.google/products/android/android-find-my-device/
[^12]: Apple Newsroom〈Apple and Google lead initiative for an industry specification to address unwanted tracking〉，2023-05-02。https://www.apple.com/newsroom/2023/05/apple-google-partner-on-an-industry-specification-to-address-unwanted-tracking/
[^13]: Apple Newsroom〈Apple and Google deliver support for unwanted tracking alerts in iOS and Android〉，2024-05-13。https://www.apple.com/newsroom/2024/05/apple-and-google-deliver-support-for-unwanted-tracking-alerts-in-ios-and-android/
[^14]: IETF Internet-Draft〈Detecting Unwanted Location Trackers〉draft-detecting-unwanted-location-trackers-01，2023-12-20。https://www.ietf.org/archive/id/draft-detecting-unwanted-location-trackers-01.txt
