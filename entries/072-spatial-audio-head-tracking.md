# No.072 空間音訊的頭部追蹤

首次出貨：2020-09-16，AirPods Pro，iOS 14[^2]

> 用 iPhone 看電影，聲音如果只是固定在耳機裡，頭一轉，人聲還是從正前方來，但螢幕已經在你的側面了。空間音訊（把環繞聲放進耳機的做法）加上頭部追蹤：轉頭或移動 iPhone，環繞聲道仍留在對的位置。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2020-06-20　Apple 提出臨時申請 63/041,898。[^1]
- 2020-09-16　Apple 新聞稿寫道：「iOS 14 is available as a free software update starting today for iPhone 6s and later.」並寫道：「Spatial audio with dynamic head tracking brings a theater-like experience to AirPods Pro.」[^2] 同日 20:32 UTC 的 Apple 官網 iOS 14 頁面快照寫道：「Spatial audio with dynamic head tracking puts surround sound channels in exactly the right place, even as you turn your head or move your device.」[^3] Apple 的 iOS 14 更新說明列出「Spatial audio with dynamic head tracking on AirPods Pro places sounds anywhere in space」（該頁沒有標示發布日期）。[^4]
- 2021-06-17　Apple 申請專利〈Inertially stable virtual auditory space for spatial audio applications〉，申請號 17/351,199。摘要寫道：「The boresight is computed using source device motion data and headset motion data.」發明人：Xiaoyuan Tu、Margaret H. Tam、Alexander Singh Alvarado、Johahn Leung、Simon Woollard。[^1]
- 2023-02-21　US 11,589,183 核准。[^1]

## 說法

- Signature，2026-12-04：US 11,589,183 說明書寫道，估計出的相對動作「is used by a head tracker to track the user's head pose and keep the spatial audio centered and inertially stable」，所用的動作資料來自來源裝置（source device）與耳機兩邊；這和 2020-09-16 Apple 所述「轉頭或移動裝置時，環繞聲道留在原處」相符。臨時申請提出於 iOS 14 發布前三個月；Apple 沒有說明專利與產品的關係。

## 未解

- AirPods Pro 要使用空間音訊，需要哪一版韌體、何時發布：iOS 14 的 Apple 文件沒有說明，也沒有找到 AirPods Pro 韌體發布當日的 Apple 原件。本條以 iOS 14 的發布日作為出貨日。
- 專利的申請專利範圍寫的是「source device and a headset」的頭部姿態追蹤初始化，Apple 的產品文件沒有描述這套演算法；兩者是否相同，無法從原件判斷。

## 原件

[^1]: US 11,589,183 B2，2021-06-17 申請（臨時申請 63/041,898，2020-06-20），2023-02-21 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11589183
[^2]: Apple Newsroom〈iOS 14 is available today〉，2020-09-16。https://www.apple.com/newsroom/2020/09/ios-14-is-available-today/
[^3]: Apple 官網〈iOS 14〉頁面，Internet Archive 2020-09-16 20:32:00 UTC 的快照。https://web.archive.org/web/20200916203200/https://www.apple.com/ios/ios-14/
[^4]: Apple 支援文件〈About iOS 14 Updates〉的 iOS 14 條目（2026-12-04 取得）。https://support.apple.com/en-us/118390
