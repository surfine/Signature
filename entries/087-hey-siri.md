# No.087 「嘿 Siri」

首次出貨：2014-09-17，iOS 8（iPhone 要接電源）[^3][^4][^5]。不接電源也能用：2015-09-25，iPhone 6s[^6]

> 對手機說一聲「嘿 Siri」，不用碰它，Siri 就醒來。這表示手機的麥克風要一直開著聽。但是一直聽很耗電。Apple 的做法是分工：一個很省電的小偵測器先聽，聽到像「嘿 Siri」的聲音，才叫醒比較耗電、比較準的偵測器。iPhone 6 的 iOS 8 只在接著電源時這樣聽。iPhone 6s 加了一顆省電的小處理器專門聽，所以不用插電也能用。
>
> 編者：[Aaron Lau](https://aaronlau.me/)，2026-12

## 記錄

- 2013-02-07　Apple 提出臨時申請 61/762,260。[^1]
- 2014-02-07　Apple 申請專利〈Voice trigger for a digital assistant〉，申請號 14/175,864。發明人：Justin Binder、Samuel D. Post、Onur Tackin、Thomas R. Gruber。[^1]
- 2014-08-07　申請案公開為 US 2014/0222436 A1。[^1]
- 2014-09-09　Apple 新聞稿寫道：「iOS 8 will be available as a free software update starting on Wednesday, September 17.」[^4]
- 2014-09-17　iOS 8 開始提供（依上一則的預告日期）。Apple 的〈iPhone User Guide For iOS 8 Software〉草稿寫道：「Hands-free Siri. With iPhone connected to a power source, you can use Siri hands free.」[^5] Apple 在 2018-04-16 寫道：「Apple introduced the “Hey Siri” feature with the iPhone 6 (iOS 8).」並寫道，iPhone 6 上這項功能只在手機充電時能用。[^3]
- 2015-09-09　Apple 新聞稿寫道，iPhone 6s 的 M9 動態協同處理器（motion coprocessor，一顆專門處理感測資料的小晶片）「allowing more features to run all the time at lower power, including “Hey Siri,” without iPhone needing to be plugged in」，並寫道，兩款新機從 2015-09-25 起在美國等地開賣。[^6]
- 2017-10-01　Apple 機器學習研究網站刊出〈Hey Siri: An On-device DNN-powered Voice Trigger for Apple’s Personal Assistant〉，署名「Siri Team」。文中寫道：iPhone 的 Always On Processor（一顆省電的小處理器，就是內嵌的動態協同處理器）可以取得麥克風訊號（6S 以後）；分數超過門檻時，它叫醒主處理器，由較大的神經網路再分析一次。[^2]
- 2019-02-05　US 10,199,051 核准。說明書寫道：「By cascading sound detectors as described above, where the detectors that require more power are invoked only when necessary by detectors that require lower power, power efficient voice triggering functionality can be provided.」[^1]

## 那時候

- 2011-10-04　Apple 發表 iPhone 4S。新聞稿寫道：「iPhone 4S also introduces Siri, an intelligent assistant that helps you get things done just by asking.」[^9]
- 2013-09-10　Apple 發表 iPhone 5s。新聞稿寫道，M7 動態協同處理器「continuously measures your motion data, even when the device is asleep」，並省電。[^10]
- 2014　Google 的研究者在論文裡寫道，現有的語音產品「allow a user to tap a device and then speak a query or a command」，他們想做的是「a fully hands-free experience」，並寫道：「This could be especially useful in situations like driving.」[^7]

## 同一個問題

- 2013-08-01　Motorola｜Moto X：《MIT Technology Review》報導，說「Okay Google Now」就能下指令，不用先打開手機；Motorola 加了兩顆很省電的小處理器，避免感測器全天運作耗光電池。[^8]
- 2014　Google｜論文〈Small-Footprint Keyword Spotting using Deep Neural Networks〉：作者是 Guoguo Chen、Carolina Parada、Georg Heigold，發表於 ICASSP（國際聲學、語音與訊號處理研討會），評估用的關鍵詞裡有「ok google」。[^7]
- 2014-09-17　Apple｜iOS 8「嘿 Siri」：iPhone 接著電源時，用聲音叫醒 Siri。[^5]
- 2015-09-25　Apple｜iPhone 6s：不用接電源。[^6]

## 說法

- Siri Team（Apple），2017-10-01：第一個偵測器用 5 層、每層 32 個單元的小神經網路，第二個用 5 層、每層 192 個單元；前者分數超過門檻，才叫醒主處理器。[^2]
- Tim Carmody（《MIT Technology Review》），2013-08-01：「Since it could be a huge drain on battery life to have sensitive sensors running around the clock」，Motorola 才加了兩顆小處理器。[^8]
- Signature，2026-12-04：US 10,199,051 的申請日是 2014-02-07，比 iOS 8 開始提供早 7 個多月。說明書描述的流程，是先由雜訊偵測器、聲音類型偵測器把關，最後才由辨識觸發聲音的偵測器判斷，越耗電的越晚啟動。這和 Apple 在 2017-10-01 所述「小偵測器先聽，超過門檻再叫醒大偵測器」相符；Apple 沒有說明專利與「嘿 Siri」的關係。

## 未解

- iOS 8 的出貨日目前只有 Apple 2014-09-09 的預告；2014-09-17 當天的 Apple 原件沒有找到。「嘿 Siri」隨 iOS 8 推出，目前的出處是 Apple 2018 年的文章，與一份沒有標示日期、標明「APPLE CONFIDENTIAL Draft」的使用手冊草稿；這份草稿是 FCC 申報檔，不是 Apple 公開發布的版本。Apple 2014 年的公開支援文件或網頁快照，目前沒有取得。
- Apple 2014-06-02 的 iOS 8 新聞稿，目前找到的文字沒有提到「嘿 Siri」。
- 2017 年文章與專利都沒有交代：專利裡的三層偵測器，和實際出貨的兩段偵測器，細節差多少。Apple 沒有說這件專利對應哪一代機型。
- 論文署名只有「Siri Team」，沒有個人姓名；專利的四位發明人與這個團隊的關係，Apple 沒有說明。
- Moto X 的日期是 2013-08-01 的發表報導；開賣日期目前沒有查證。Motorola 的指令詞是「Okay Google Now」，Google 論文的關鍵詞是「ok google」，兩份原件寫法不同。
- Google 論文的發表月份：Google 的頁面只標示 ICASSP 2014，本條只寫年份。

## 原件

[^1]: US 10,199,051 B2，2014-02-07 申請（臨時申請 61/762,260，2013-02-07），2019-02-05 核准。USPTO：https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10199051
[^2]: Apple Machine Learning Research〈Hey Siri: An On-device DNN-powered Voice Trigger for Apple’s Personal Assistant〉，2017-10-01，署名 Siri Team。https://machinelearning.apple.com/research/hey-siri
[^3]: Apple Machine Learning Research〈Personalized Hey Siri〉，2018-04-16，署名 Siri Team。https://machinelearning.apple.com/research/personalized-hey-siri
[^4]: Apple Newsroom〈Apple Announces iPhone 6 & iPhone 6 Plus〉，2014-09-09。https://www.apple.com/newsroom/2014/09/09Apple-Announces-iPhone-6-iPhone-6-Plus-The-Biggest-Advancements-in-iPhone-History/
[^5]: Apple〈iPhone User Guide For iOS 8 Software〉草稿（標示 APPLE CONFIDENTIAL Draft，無日期），FCC 申報檔，第 43 頁，經 fccid.io 提供（2026-12-04 取得）。https://fccid.io/m/f83f2406eff62f2646ba2237c8a8fe013c89e8fb49ceaf99cf733b1549cc1f31.pdf
[^6]: Apple Newsroom〈Apple Introduces iPhone 6s & iPhone 6s Plus〉，2015-09-09。https://www.apple.com/newsroom/2015/09/09Apple-Introduces-iPhone-6s-iPhone-6s-Plus/
[^7]: Google Research〈Small-Footprint Keyword Spotting using Deep Neural Networks〉，Guoguo Chen、Carolina Parada、Georg Heigold，ICASSP, IEEE (2014)。https://research.google/pubs/small-footprint-keyword-spotting-using-deep-neural-networks/
[^8]: MIT Technology Review〈Motorola Reveals First Google-Era Phone, the Moto X〉，Tim Carmody，2013-08-01。https://www.technologyreview.com/s/517676/motorola-reveals-first-google-era-phone-the-moto-x/
[^9]: Apple Newsroom〈Apple Launches iPhone 4S, iOS 5 & iCloud〉，2011-10-04。https://www.apple.com/newsroom/2011/10/04Apple-Launches-iPhone-4S-iOS-5-iCloud/
[^10]: Apple Newsroom〈Apple Announces iPhone 5s—The Most Forward-Thinking Smartphone in the World〉，2013-09-10。https://www.apple.com/newsroom/2013/09/10Apple-Announces-iPhone-5s-The-Most-Forward-Thinking-Smartphone-in-the-World/
