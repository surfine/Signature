# No.085 通行密鑰 Passkeys

首次出貨：2022-09-12，iOS 16[^2][^3][^4]

> 密碼會被偷、被猜、被騙走。通行密鑰（passkey）是另一種登入方式：你的裝置替每個帳號產生一對密鑰，私鑰留在裝置裡，網站只拿到公鑰。登入時，你用 Face ID 或 Touch ID 確認，就不用打密碼。通行密鑰會透過 iCloud 鑰匙圈同步到你其他的 Apple 裝置。它是 W3C 與 FIDO 聯盟的標準，Apple、Google、Microsoft 各自在自己的系統裡實作。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2019-03-04　W3C 發表 Web Authentication（Level 1），狀態是 Recommendation（推薦標準）。作者：Dirk Balfanz、Alexei Czeskis、Jeff Hodges、J.C. Jones、Michael B. Jones、Akshay Kumar、Angelo Liao、Rolf Lindemann、Emil Lundberg。以上在原件列為 Editors，單位依序是 Google、Google、Google、Mozilla、Microsoft、Microsoft、Microsoft、Nok Nok Labs、Yubico。[^7]
- 2021-04-08　W3C 發表 Web Authentication（Level 2）。作者：Jeff Hodges、J.C. Jones、Michael B. Jones、Akshay Kumar、Emil Lundberg。原件的 Contributors 欄列有 Jiewen Tan，單位是 Apple。[^8]
- 2021-06-09　WWDC21 影片〈Move beyond passwords〉發布。講者：Garrett Davidson。他說明 Apple 要在每台 iPhone、iPad、Mac 上內建 WebAuthn 的安全性，功能名稱是「passkeys in iCloud Keychain」；影片說明寫明這是 iOS 15 與 macOS Monterey 的技術預覽。[^5]
- 2022-05-05　FIDO 聯盟的新聞稿寫道，Apple、Google、Microsoft 宣布擴大支援 FIDO 聯盟與 W3C 制定的免密碼登入標準，新功能預計在接下來一年內出現在三家的平台上。新聞稿寫道，FIDO 登入憑證「referred to by some as a "passkey"」。[^6]
- 2022-06-02　Apple 提出臨時專利申請 63/348,249。[^1]
- 2022-06-07　WWDC22 影片〈Meet passkeys〉發布。講者說：「In macOS Ventura and iOS 16, we're excited to make passkeys available to everyone.」並示範用 AirDrop 與另一個人分享通行密鑰。[^4]
- 2022-09-12　Apple 新聞稿〈iOS 16 is available today〉寫道，iOS 16 今天提供；內容包括 Safari 的通行密鑰。Apple 支援文件的 iOS 16 安全性內容頁標示 iOS 16 的發行日是 2022-09-12。[^2][^3]
- 2023-06-01　Apple 提出專利申請〈Passkey management and sharing〉，申請號 18/204,535，主張 2022-06-02 的臨時申請（另有 2023-05-16 的臨時申請 63/502,528）。2025-09-23　US 12,425,394 核准。發明人：Jay S. Mulani、Elizabeth C. Cranfill、Ryan D. Shelby、Peter W. Roman、Richard J. Mondello、Patrick L. Coffman。說明書寫道：「managing and sharing passkeys, generated with a private key associated with a first device, between devices associated with a user for the user to access remote services which require authentication.」[^1]

## 那時候

- 2021-06-09　Apple 在 WWDC21 引用 2020 年 Verizon 資料外洩調查報告：超過 80% 與駭入有關的資料外洩，牽涉暴力破解或使用遺失、被盜的帳號憑證。[^5]
- 2021-06-09　Apple 在同一支影片說，WebAuthn 的支援正在作業系統、App 平台、瀏覽器與網站之間增加。[^5]
- 2022-05-05　FIDO 聯盟的新聞稿寫道，當時各家平台已支援 FIDO 標準，但使用者必須用每一台裝置，各自登入每一個網站或 App，才能使用免密碼功能。[^6]

## 同一個問題

- 2019-03-04　W3C｜Web Authentication（Level 1）：網頁登入用公開金鑰憑證的 API 標準，編輯來自 Google、Mozilla、Microsoft 等。[^7]
- 2021-06-09　Apple｜iOS 15 與 macOS Monterey：「passkeys in iCloud Keychain」技術預覽。[^5]
- 2022-09-12　Apple｜iOS 16：通行密鑰隨系統提供。[^2]
- 2022-10-12　Google｜Android 與 Chrome：Google 寫道「Starting today」開始提供通行密鑰支援；Chrome Canary 與 Google Play 服務測試版可試用，穩定版預計當年稍後提供。[^9]
- 2023-06-22　Microsoft｜Windows 11 Insider 預覽版 23486（Dev Channel）：測試者可用 Windows Hello 建立並使用通行密鑰。這是測試版，不是正式版。[^10]

## 說法

- Garrett，2022-06-07：「Apple's passkey implementation is built on open standards. We've been working with other platform vendors within the FIDO Alliance to make sure that passkey implementations are compatible cross-platform and can work on as many devices as possible.」[^4]
- Kurt Knight，2022-05-05：Apple 平台產品行銷資深總監。他在 FIDO 聯盟的新聞稿中說，與業界合作建立更安全的登入方式，是 Apple 打造產品的核心承諾，目的是保護使用者的個人資訊。[^6]
- Signature，2026-12-04：US 12,425,394 的臨時申請日 2022-06-02 早於 WWDC22（2022-06-06 開幕，影片 2022-06-07 發布）與 iOS 16 出貨；說明書的主題是管理與分享通行密鑰，WWDC22 影片也示範用 AirDrop 分享通行密鑰。Apple 沒有說明這件專利和 iOS 16 功能的對應關係。

## 未解

- 首次出貨日 2022-09-12 取自 Apple 新聞稿（寫明 iOS 16 當天提供，內容含通行密鑰）與 Apple Support 的 iOS 16 發行日；Apple Support 那一頁只標示發行日，沒有提到通行密鑰。
- 通行密鑰的名稱最早出現在 2021-06-09 的 WWDC21 影片（iOS 15 的技術預覽）；那次預覽的哪些部分在 iOS 15 可用，本條沒有核對。
- FIDO 聯盟新聞稿取自 PR Newswire 的複本；沒有取得 Apple 自己的新聞室頁面。
- WWDC22 影片的逐字稿只寫「Garrett」，沒有姓；姓名取自 WWDC21 影片的逐字稿，兩支影片是否同一人，原件沒有明說。
- 這件專利的正式申請日 2023-06-01 晚於出貨，臨時申請日 2022-06-02 早於出貨。它的主題是管理與分享，本條沒有找到對應通行密鑰同步（iCloud 鑰匙圈）基本設計的 Apple 專利。
- Microsoft 的日期只有一則第三方報導（Thurrott，引用 Windows Insider 團隊的說明），沒有取得 Microsoft 自己的公告；正式版的日期沒有核對。Google 的穩定版日期也沒有核對。
- Apple Support〈About the security of passkeys〉是現行版本，不是 2022 年當時的版本。

## 原件

[^1]: US 12,425,394 B2，2023-06-01 申請（臨時申請 63/348,249，2022-06-02），2025-09-23 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12425394
[^2]: Apple 新聞稿〈iOS 16 is available today〉，2022-09-12。https://www.apple.com/newsroom/2022/09/ios-16-is-available-today/
[^3]: Apple Support〈About the security content of iOS 16〉（2026-12-04 取得）。https://support.apple.com/HT213446
[^4]: Apple Developer〈Meet passkeys〉，WWDC22，頁面標示 2022-06-07。https://developer.apple.com/videos/play/wwdc2022/10092/
[^5]: Apple Developer〈Move beyond passwords〉，WWDC21，頁面標示 2021-06-09。https://developer.apple.com/videos/play/wwdc2021/10106/
[^6]: FIDO Alliance 新聞稿〈Apple, Google and Microsoft commit to expanded support for FIDO standard to accelerate availability of passwordless sign-ins〉，2022-05-05，PR Newswire。https://www.prnewswire.com/news-releases/apple-google-and-microsoft-commit-to-expanded-support-for-fido-standard-to-accelerate-availability-of-passwordless-sign-ins-301540737.html
[^7]: W3C〈Web Authentication: An API for accessing Public Key Credentials Level 1〉，2019-03-04。https://www.w3.org/TR/2019/REC-webauthn-1-20190304/
[^8]: W3C〈Web Authentication: An API for accessing Public Key Credentials - Level 2〉，2021-04-08。https://www.w3.org/TR/2021/REC-webauthn-2-20210408/
[^9]: Android Developers Blog〈Bringing passkeys to Android & Chrome〉，Google，2022-10-12。https://android-developers.googleblog.com/2022/10/bringing-passkeys-to-android-and-chrome.html
[^10]: Thurrott.com〈Windows 11 Insider Build 23486 Improves Passwordless Experience〉，Laurent Giret，2023-06-22。https://www.thurrott.com/windows/284672/windows-11-insider-build-23486-improves-passwordless-experience
