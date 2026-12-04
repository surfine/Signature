# No.070 Apple Watch 雙指互點

首次出貨：2023-10-25，Apple Watch Series 9 與 Apple Watch Ultra 2，watchOS 10.1[^2]

> 手上拿著咖啡或牽著狗，就沒辦法點手錶的螢幕。雙指互點讓你用戴錶那隻手，把食指和拇指互點兩下，就能接電話、停掉計時器。螢幕不用碰。手錶靠加速度計和光學心率感測器（用光照皮膚、量血流的感測器），感覺手腕的細微動作和血流變化。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2019-11-08　Apple 提出臨時申請 62/933,232。[^1]
- 2022-07-20　Apple 提出分割申請 17/869,740（母案 16/937,481，2020-07-23 申請），〈Machine-learning based gesture recognition using multiple sensors〉。摘要寫道：「provide the first sensor output and the second sensor output as inputs to a machine learning model」。申請專利範圍第 2 項寫到「photoplethysmography (PPG) sensor」，第 4 項寫到「the first sensor output indicates a change in blood flow」，第 5 項寫到「an accelerometer or a microphone」；說明書列出「finger pinch gesture」與「double pinch」。發明人：Charles Maalouf、Shawn R. Scully、Christopher B. Fleizach、Tu K. Nguyen、Lilian H. Liang、Warren J. Seto、Julian Quintana、Michael J. Beyhs、Hojjat Seyed Mousavi、Behrooz Shahsavari。[^1]
- 2023-07-11　US 11,699,104 核准。[^1]
- 2023-09-12　Apple 發表 Apple Watch Series 9，新聞稿寫道：「The algorithm detects the unique signature of tiny wrist movements and changes in blood flow when the index finger and thumb perform a double tap.」並說：「The double tap gesture will be available in a software update next month.」[^3]
- 2023-10-25　Apple 新聞稿宣布，雙指互點隨 watchOS 10.1 在 Apple Watch Series 9 與 Apple Watch Ultra 2 上推出，標題寫「now available with watchOS 10.1」，內文寫「starting today with the release of watchOS 10.1」。[^2] 同一版本的更新說明寫道：「Double tap gesture can be used to perform the primary action in notifications and most apps」（該頁沒有標示發布日期）。[^4]

## 說法

- Signature，2026-12-04：US 11,699,104 的申請專利範圍把光學心率感測器（PPG）的血流變化輸出，連同加速度計或麥克風的輸出，交給機器學習模型判斷手勢，和 2023-09-12 新聞稿所述 double tap 的偵測原理相符；Apple 沒有說明兩者的關係。

## 未解

- 專利說明書寫的手勢是「pinch」與「double pinch」，產品名稱是 double tap。兩者是否出自同一套演算法，Apple 沒有說。
- 功能的出貨日是軟體更新日。Apple Watch Series 9 硬體的開賣日期，本條沒有查。2023-09-12 的新聞稿只說功能在「next month」的軟體更新提供。

## 原件

[^1]: US 11,699,104 B2，2022-07-20 申請（分割自 16/937,481；臨時申請 62/933,232，2019-11-08），2023-07-11 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11699104
[^2]: Apple Newsroom〈Apple Watch double tap gesture now available with watchOS 10.1〉，2023-10-25。https://www.apple.com/newsroom/2023/10/apple-watch-double-tap-gesture-now-available-with-watchos-10-1/
[^3]: Apple Newsroom〈Apple introduces the advanced new Apple Watch Series 9〉，2023-09-12。https://www.apple.com/newsroom/2023/09/apple-introduces-the-advanced-new-apple-watch-series-9/
[^4]: Apple 支援文件〈About watchOS 10 Updates〉的 watchOS 10.1 條目（2026-12-04 取得）。https://support.apple.com/en-us/119065
