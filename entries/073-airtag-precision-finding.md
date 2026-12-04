# No.073 AirTag 的精確尋找箭頭

首次出貨：不晚於 2021-05-01，AirTag[^3]

> 鑰匙掉在家裡某個角落，只知道「在附近」還不夠。精確尋找讓 iPhone 的螢幕指出 AirTag 在哪個方向、有多遠。你一邊走，iPhone 一邊用超寬頻（一種量距離和方向的無線電技術）、相機和動作感測器修正指引。Apple 的新聞稿說，iPhone 11 和 iPhone 12 可以使用。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2019-04-17　Apple 提出臨時申請 62/835,494；2019-06-01 再提出臨時申請 62/855,963。[^1]
- 2020-04-15　Apple 提出國際專利申請 PCT/US2020/028326，後以公開號 WO 2020/214708 公開；2021-10-13 進入美國國家階段，申請號 17/603,580，〈Proximity enhanced location query〉。摘要寫道：「generate an augmented reality view that includes a target position estimate for the wireless device」。說明書寫道，有些介面像二維羅盤，有「a two-dimensional arrow guiding the user to the target item or device to be found」，另一些是帶有三維箭頭的擴增實境畫面。發明人：Tunc Ertan、Brent M. Ledvina、Mads N. Paulin。[^1]
- 2021-04-20　Apple 發表 AirTag，新聞稿寫道：「Each AirTag is equipped with the Apple-designed U1 chip using Ultra Wideband technology, enabling Precision Finding for iPhone 11 and iPhone 12 users.」說 AirTag「available beginning Friday, April 30」，並說 iOS 14.5 與 iPadOS 14.5「will be available starting next week」。[^2]
- 2021-04-30　Apple 官網 AirTag 頁面在 00:59:53 UTC 的快照，頁面上寫著「Available 4.30」。[^3]
- 2021-05-01　同一頁在 00:33:55 UTC 的快照已沒有「Available 4.30」，按鈕為「Buy」，並寫道：「If your AirTag is nearby, your iPhone can lead you straight to it with Precision Finding.」[^3] Apple 的 iOS 14.5 更新說明列出「Precision Finding uses visual, audible, and haptic feedback to guide you directly to your nearby AirTag」（該頁沒有標示發布日期）。[^4]
- 2025-03-25　US 12,262,278 核准。[^1]

## 說法

- Signature，2026-12-04：US 12,262,278 的申請專利範圍第 1 項，把無線測距得到的距離與方向，加上裝置的姿態，算出目標位置，再顯示成擴增實境畫面；說明書另有箭頭導引的介面。這和 2021 年 Apple 所述 Precision Finding 結合 U1 的距離與方向、相機、ARKit 與動作感測器的做法相符。Apple 沒有說明專利與產品的關係。
- Apple，2026-12-04：現行〈iPhone User Guide〉頁面寫道：「You may see an arrow pointing in the direction of the AirTag, an approximate distance telling you how far away it is, and a note if it’s located on a different floor.」[^5]

## 未解

- AirTag 實際開賣的當日公告：2021-04-20 的新聞稿說 2021-04-30 開賣；目前查到最早顯示已開賣的 Apple 書面佐證，是 2021-05-01 00:33:55 UTC（美國太平洋時間 2021-04-30 17:33）的官網快照，沒有找到 Apple 的開賣當日公告。
- iOS 14.5 的實際發布日：新聞稿只說「starting next week」，Apple 的更新說明頁沒有標日期。
- 專利說明書沒有出現「AirTag」；專利與 Precision Finding 的對應，Apple 沒說。

## 原件

[^1]: US 12,262,278 B2，國際申請 PCT/US2020/028326（2020-04-15），2021-10-13 進入美國國家階段，申請號 17/603,580（臨時申請 62/835,494，2019-04-17；62/855,963，2019-06-01），2025-03-25 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12262278
[^2]: Apple Newsroom〈Apple introduces AirTag〉，2021-04-20。https://www.apple.com/newsroom/2021/04/apple-introduces-airtag/
[^3]: Apple 官網〈AirTag〉頁面，Internet Archive 2021-04-30 00:59:53 UTC 與 2021-05-01 00:33:55 UTC 的快照。https://web.archive.org/web/20210501003355/https://www.apple.com/airtag/
[^4]: Apple 支援文件〈About iOS 14 Updates〉的 iOS 14.5 條目（2026-12-04 取得）。https://support.apple.com/en-us/118390
[^5]: Apple〈iPhone User Guide〉〈Locate an AirTag or other item in Find My on iPhone〉（2026-12-04 取得）。https://support.apple.com/guide/iphone/locate-an-item-ipha779f0c10/ios
