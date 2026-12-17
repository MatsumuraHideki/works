# Wi-Fi 7 (802.11be) MLO デバイスの試験・測定・監視・校正に関する特許 — 出願人を限定しない分類×キーワード検索(ラウンド2)

調査日: 2026-12-17(UTC)。情報源は (a) Google Patents 検索 API `https://patents.google.com/xhr/query?url=<URLエンコードした内部クエリ>&exp=`、(b) Google Patents 個別公報ページ `https://patents.google.com/patent/<公報番号>/zh|en`(要約・請求項・法的イベントを取得)、(c) USPTO Patent Public Search(`https://ppubs.uspto.gov/pubwebapp/` の検索 API、US-PGPUB+USPAT)。
以下で **K** は Google 側の共通キーワード集合 `("multi-link device" OR "multi-link operation" OR "multilink device" OR "multilink operation" OR EMLSR OR EMLMR OR "AP MLD" OR "non-AP MLD")`、**K_us** は USPTO 側の `("multi-link device" OR "multi-link operation" OR "multilink device" OR EMLSR OR EMLMR OR "AP MLD" OR "non-AP MLD" OR NSTR)` を指す。Google 側は全クエリに `after=priority:20190101`(優先日 2019-01-01 以降)、USPTO 側は `@ad>="20190101"`(出願日)を付与。
件数は Google Patents の `total_num_results`(同一出願の A/B 公報や各国ファミリーが別々に数えられる公報寄りの値)であり、厳密なファミリー数ではない。法的ステータスは Google Patents 表示(法的結論ではなく Google の推定)と同ページの法的イベント欄に基づく。

---

## 1. 試験系 CPC/IPC(H04W24/06・24/08・24/10、H04B17、H04L43/50・43/08、G01R31)× マルチリンク用語で何件ヒットし、そのうち本当に試験・測定発明なのはどれか

### Takeaway
マルチリンク用語を含む公報は約 2.9 万件あるが、試験専用クラス(H04W24/06=16 件、H04L43/50=6 件、G01R31=1 件、H04B17 全体=178 件)との交差は小さく、目視スクリーニング後に「MLO を請求項・発明の名称レベルで扱う試験/測定/キャプチャ発明」と確認できたのは 8 件(CN 6、US 2)だけで、残りはほぼ全てプロトコル特許(測定報告、センシング、チャネルサウンディング等)だった。USPTO 自身の DB でも同じ結論(H04W24/06×K_us は 6 公報、タイトルに test/sniff/capture 等を含む K_us 文献は 7 ファミリーで、MLO 試験と言えるのは Cisco・HPE・Keysight のみ)。

### Cited Findings

**(1) クエリと件数(Google Patents、すべて優先日 2019-01-01 以降)**

| # | 内部クエリ(`q=`…) | total_num_results | 取得・目視件数 |
|---|---|---|---|
| G1 | `K` | 29,413 | (母集団の把握のみ) |
| G2 | `"multi-link device"` | 21,794 | (同上) |
| G3 | `K` & `q=H04W24/06` | 16 | 16(全件) |
| G4 | `K` & `q=H04W24/08` | 423 | 先頭 100 + G20(35 件) |
| G5 | `K` & `q=H04W24/10` | 179 | 先頭 100 |
| G6 | `K` & `q=H04W24/02` | 388 | 先頭 100 |
| G7 | `K` & `q=H04W24/04` | 42 | 40 |
| G8 | `K` & `q=H04W24/00` | 2,068 | 先頭 100(※下位グループ合計 1,048 と整合しないため信頼度低) |
| G9 | `K` & `q=H04B17`(`H04B17/00` でも同数=メイングループ全体) | 178 | 177(全件) |
| G10 | `K` & `q=H04B17/15` / `H04B17/29` / `H04B17/0085` | 4 / 5 / 1 | 全件 |
| G11 | `K` & `q=H04L43/50` | 6 | 5 |
| G12 | `K` & `q=H04L43/08` | 56 | 54 |
| G13 | `K` & `q=H04L43`(メイングループ全体) | 81 | 79 |
| G14 | `K` & `q=H04L43/12` | 4 | 4 |
| G15 | `K` & `q=H04L1/24` | 5 | 5 |
| G16 | `K` & `q=H04L41/14` | 18 | 14 |
| G17 | `K` & `q=G01R31` | 1 | 1(無関係:接触器故障予測) |
| G18 | `K` & `q=G01R29` | 0 | — |
| G19 | `K TI=(test OR testing OR tester OR tested)` | 36 | 36(全件) |
| G20 | `K TI=(test OR testing OR measurement OR measuring OR monitoring)` & `q=H04W24/08` | 35 | 35 |
| G21 | `K TI=(measuring OR measurement OR measure)` | 123 | 100 |
| G22 | `K TI=(monitoring OR monitor)` | 49 | 38 |
| G23 | `K TI=(sniffer OR sniffing OR capture OR capturing)` | 6 | 6 |
| G24 | `K TI=(calibration OR calibrating OR calibrate)` | 33 | 33 |
| G25 | `K TI=(emulator OR emulation OR simulator OR simulation OR emulating)` | 12 | 6 |
| G26 | `K TI=(verification OR certification OR conformance OR compliance OR verifying)` | 57 | 55 |
| G27 | `K ("device under test" OR DUT)` | 472 | 先頭 200(ほぼ Intel 等のプロトコル特許。定型文中の語にヒット) |
| G28 | `("multi-link" OR multilink) (WLAN OR "Wi-Fi" OR WiFi OR 802.11) TI=(test OR testing OR tester)` | 201 | 先頭 100 |
| G29 | `("Wi-Fi 7" OR "WiFi 7" OR WiFi7 OR "802.11be") TI=(test OR testing OR tester)` | 75 | 75 |

- 上記の全クエリは Google Patents 検索 API に対して実行(内部クエリ文字列を URL エンコードして `url=` に渡す)。構文確認として `"multi-link device"`&`q=H04W24/06` は 10 件、`&cpc=H04W24/06` 形式でも 10 件、`(H04W24)` では 1,162 件を返し、クラス指定が絞り込みとして機能していることを確認 — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D%22multi-link%20device%22%26q%3DH04W24%2F06%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- クラス絞り込みの妥当性確認: G3 でヒットした CN118175569A の公報ページは CPC に H04W24/06・H04B17/0087・H04B17/3911/3912 を持つ — [CN118175569A](https://patents.google.com/patent/CN118175569A/zh)

**(2) クエリと件数(USPTO Patent Public Search、US-PGPUB+USPAT、出願日 2019-01-01 以降)**

| # | クエリ | 件数 |
|---|---|---|
| U1 | `K_us` | 5,463 公報 |
| U2 | `K_us AND H04W24/$.cpc.` | 463 公報 |
| U3 | `K_us AND H04W24/06.cpc.` | 6 公報(4 ファミリー) |
| U4 | `K_us AND H04W24/08.cpc.` | 155 公報(103 ファミリー) |
| U5 | `K_us AND H04W24/10.cpc.` | 163 公報(113 ファミリー) |
| U6 | `K_us AND H04B17/$.cpc.` | 137 公報(102 ファミリー) |
| U7 | `K_us AND H04L43/50.cpc.` | 5 公報(2 ファミリー:いずれも Cisco のトラブルシューティング) |
| U8 | `K_us AND H04L43/08$.cpc.` | 50 公報(36 ファミリー) |
| U9 | `K_us AND G01R31/$.cpc.` | 0 |
| U10 | `K_us AND (test OR testing OR tester OR tested OR sniffer OR sniffing OR capture OR calibration OR calibrating OR emulator OR emulation).ti.` | 12 公報(7 ファミリー) |
| U11 | `K_us AND ("device under test" OR DUT)` | 9 公報(6 ファミリー) |
| U12 | `K_us.clm. AND (test OR tester OR testing OR "under test" OR sniffer OR emulator).clm.` | 3 ファミリー(MaxLinear、Vestel、Intel — いずれもプロトコル) |
| U13 | `("multi-link" OR MLO OR EMLSR).ab. AND (test OR testing OR tester OR "under test" OR sniffer OR sniffing OR "packet capture").ab. AND (WLAN OR "Wi-Fi" OR "802.11" OR WiFi)` | 4 公報(2 ファミリー:Cisco スニッフィング、HPE パケットキャプチャのみ) |
| U14 | `(EMLSR OR EMLMR OR "multi-link device" OR "multi-link operation") AND ("test equipment" OR "test instrument" OR "signal analyzer" OR "vector signal" OR "test system" OR "tester" OR "test apparatus").clm.` | 2 公報(1 ファミリー:Keysight US 12,645,554 のみ) |

- 以上は USPTO Patent Public Search の検索 API(`/api/searches/counts`、`/api/searches/searchWithBeFamily`)の応答値 — [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)
- U10 の 7 ファミリーの内訳: Keysight「System and method for planning and executing test of electronic device」(US 12,645,554 B2)、Cisco「Wireless traffic sniffing for multi-link operation」(US 12,647,807 B2)、HPE「Packet capture for multi-link device」(US 12,598,664 B2)、Cisco「Calibrating primary and auxiliary MIMO radios」(US 12,526,062 B2)、Qualcomm「WLAN based oscillator temperature field calibration」(US 2025/0298151 A1)、Qualcomm「Composite content capture across multiple wireless devices」(US 2025/0260893 A1)、ITRI「Parameter calibration method…」(US 12,667,969 B2)— [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)

**(3) スクリーニング結果 — 試験クラスに入っていた「本物の試験発明」**

- H04W24/06 × K(16 件)のうち試験発明は CN118175569A(中国電信)、CN118317345A(賽宝)の 2 件(+ チャネルシミュレータ CN121643958A)。残りは Qualcomm「Interference reduction between … overlapping BSS」、MaxLinear「Multi-link device operation」、Sony、華中科技大学の EDCA 最適化、爱科微の CSI フィードバック等のプロトコル/最適化特許 — [CN118175569A](https://patents.google.com/patent/CN118175569A/zh)、[CN118317345A](https://patents.google.com/patent/CN118317345A/zh)、[CN121643958A](https://patents.google.com/patent/CN121643958A/zh)
- H04L43/50 × K(6 件)のうち試験発明は CN119421183A(共進電子)と CN120320875A(永諧科技)。他は Cisco「Client cooperative troubleshooting」「Troubleshooting trigger」(運用時の診断プロトコル)と無関係な航空データリンク — [CN119421183A](https://patents.google.com/patent/CN119421183A/zh)、[CN120320875A](https://patents.google.com/patent/CN120320875A/zh)、[US12574764B2](https://patents.google.com/patent/US12574764B2/en)
- H04B17 × K(178 件、177 件目視)のうち試験発明は CN118764112A(国家無線電監測中心検測中心)、CN118984204A(燦芯技術)、CN118175569A(中国電信)の 3 件のみ。残りはビームフォーミング、サウンディング、センシング測定、干渉推定、到達可能性推定などのプロトコル特許(例: Ericsson「Measurement-Based Control of Multi-Link Operation」、Cisco「Reducing leakage in multi-link devices」US11799528B2、LG「reachability」系)— [CN118764112A](https://patents.google.com/patent/CN118764112A/zh)、[CN118984204A](https://patents.google.com/patent/CN118984204A/zh)
- H04W24/08 × K は 423 件だが、タイトルに test/measurement/monitoring を含むのは 35 件、そのうち試験発明は CN119183144A(東昇射頻)、CN118764112A、CN119211973A(剣橋通信)の 3 件 — [CN119183144A](https://patents.google.com/patent/CN119183144A/zh)、[CN119211973A](https://patents.google.com/patent/CN119211973A/zh)
- G01R31 × K は 1 件(CN121524815A、接触器の故障確率予測)で無関係 — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%26q%3DG01R31%26after%3Dpriority%3A20190101%26num%3D100&exp=)

**(4) 誤検出(false positive)カテゴリ — 件数は別枠**

- 「測定報告」系プロトコル: `K TI=(measuring OR measurement OR measure)` は 123 件、`K`×H04W24/10(測定報告のスケジューリング)は 179 件。例: Ericsson「Multi-link measurement reporting」(EP4252447A1 / JP7564952B2 / KR20230113375A)、Ericsson「マルチリンク動作ベースの測定報告」(JP2024507320A)、Panasonic「マルチリンクWLAN測定のための通信装置および通信方法」(JP2025513368A / CN119054408A)、MediaTek「Service-based transmission path measurement for multi-link…」(US12634795B2)、Huawei「Method for multi-link sensing measurement」(WO2025167676A1)。いずれも AP–STA 間の測定/報告手順であり試験装置特許ではない — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%20TI%3D(measuring%20OR%20measurement%20OR%20measure)%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- 機械翻訳による誤ヒット: Huawei EP4132200(検索結果上の英題「Test method for a multilink device…」「Verification method…」)は公報ページ上の正式題名が「Probe method for multi-link device and communication apparatus」で、請求項 1 は STA MLD が Probe Request フレームを生成・送信する通信装置(プロトコル特許、優先日 2020-07-02、EP4132200B1 は 2025-09-10 登録、US11838848B2 / US12363612B2 / JP7490091B2 / KR102944468B1 など多数のファミリー)— [EP4132200A1](https://patents.google.com/patent/EP4132200A1/en)
- 同じく Huawei CN113747502A「多链路试关联方法及相关装置」(マルチリンク試行アソシエーション方法)は英訳題「Multi-link test association method」だが、請求項 1 は Non-AP MLD がローミング時に「試探性关联(tentative association)」を行うプロトコル — [CN113747502A](https://patents.google.com/patent/CN113747502A/zh)
- 「多链路」が MLO 以外を指す例: 華勤技術 CN120512702A「测试系统、方法」は説明中の「多链路」が MIMO の複数ストリーム(2×2 MIMO)を指す。龍門実験室 CN120200672A「一种微波光子测试装置及多链路性能测试系统」はマイクロ波フォトニクス光ファイバ伝送リンクの損失補償で Wi-Fi MLO ではない(2026-10-09 拒絶)— [CN120512702A](https://patents.google.com/patent/CN120512702A/zh)、[CN120200672A](https://patents.google.com/patent/CN120200672A/zh)
- 「MLO」の同綴異義: 中国語クエリに "MLO" を入れると半導体プローブカード(Multi-Layer Organic 基板)関連が大量に混入(Teradyne、MPI、Technoprobe、TSMC、強一半導体など)— [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22MLO%22%20OR%20%22EMLSR%22%20OR%20%22WiFi7%22)%20TI%3D(%E6%B5%8B%E8%AF%95)%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- "device under test"/DUT との共起(G27、472 件)は先頭 200 件のほぼ全てが Intel・Apple・Qualcomm 等のプロトコル特許で、試験発明は Keysight と Shasta Cloud(「Automated design, installation and validation of a wireless network」US12279129B2)程度 — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%20(%22device%20under%20test%22%20OR%20DUT)%26after%3Dpriority%3A20190101%26num%3D100&exp=)

### Inferences
- 「試験クラス × マルチリンク用語」という機械的な交差は再現率・適合率ともに低い。適合率が低い理由は H04W24/08・24/10・H04B17/3xx が「運用中の測定・報告」にも付与されるため。再現率が低い理由は、中国の Wi-Fi 7 試験出願の多くが MLO を背景技術でしか触れず、また一部は CPC 未付与(公報ページ上で CPC 空欄:CN119653427A、CN119675794A、CN122052934A、CN123203675A など)のため。タイトル限定(TI=测试 / test)の方が有効だった。
- 上位に出た候補が複数の独立クエリ(G3、G9、G11、G19、G28、C1、C2)で繰り返し同じ文献に収束したため、公開済み文献については母集団がほぼ飽和していると見られる。

### Gaps
- H04W24/08(423 件)、H04W24/10(179 件)、H04W24/02(388 件)、`K`×DUT(472 件)、中国語の検出/測量系クエリ(263 件)は先頭 100〜200 件とタイトル絞り込みのみ目視。2 ページ目以降にタイトルから判別できない試験発明が残る可能性はある。
- Google Patents がレート制限(HTTP 503「automated queries」)を頻発したため、クエリ数とページ取得数を絞った。PATENTSCOPE(ヘッドレスブラウザに 403)、Espacenet(403)は利用できず、J-PlatPat は時間の都合で未実施。クロスチェックは USPTO Patent Public Search のみ。
- `K`×`H04W24/00` の 2,068 件は下位グループ合計と整合せず、Google 側のクラス語の解釈が不明なため統計には使っていない。

---

## 2. 中国語・日本語・韓国語検索の結果と主要出願人(検査機関、端末・ネットワーク機器メーカー、チップメーカー、ODM)

### Takeaway
MLO を対象とする試験発明は中国出願が中心で、出願人は検査機関(国家無線電監測中心検測中心、賽宝、中検南方)、通信事業者(中国電信、中国移動)、ODM/CPE メーカー(共進電子、剣橋通信)、中小の試験ソリューション企業(燦芯技術、東昇射頻、永諧科技、極致匯儀)に分散しており、Huawei・荣耀・小米・OPPO・vivo・TP-Link・ZTE・锐捷・新華三・CAICT/泰爾やチップメーカー(Qualcomm、MediaTek、Broadcom、Intel)名義の MLO 試験発明は今回の検索では 1 件も確認できなかった。日本語・韓国語のタイトル検索は試験発明ゼロ(測定報告プロトコルのみ)。

### Cited Findings

**(1) クエリと件数**

| # | 内部クエリ | total | 目視 |
|---|---|---|---|
| C1 | `("多链路") (WiFi OR "Wi-Fi" OR WLAN OR 无线局域网 OR 802.11) TI=(测试)` | 45 | 45 |
| C2 | `("多链路设备" OR "多链路操作" OR "MLO" OR "EMLSR" OR "EMLMR" OR "Wi-Fi 7" OR "WiFi7" OR "WiFi 7" OR "802.11be") TI=(测试)` | 147 | 145 |
| C3 | `("多链路设备" OR "多链路操作" OR "EMLSR" OR "Wi-Fi 7" OR "WiFi7" OR "WiFi 7" OR "802.11be" OR ("多链路" (WiFi OR WLAN OR 无线局域网))) TI=(检测 OR 测量 OR 校准 OR 抓包 OR 嗅探 OR 监测 OR 仿真 OR 模拟)` | 263 | 先頭 100 |
| C4 | `(EMLSR OR EMLMR) ("测试")` | 16 | 16(試験発明 0) |
| C5 | `(多链路) TI=(测试)`(引用符なし=文字単位に分解され無効) | 24,710 | 参考値。引用符が必須 |
| J1 | `("マルチリンク") TI=(試験 OR 測定 OR テスト OR 検査)` | 9 | 9(試験発明 0) |
| KR1 | `("다중 링크" OR "멀티 링크" OR "멀티링크" OR "다중링크") TI=(시험 OR 테스트 OR 측정 OR 검사)` | 20 | 20(試験発明 0) |

- 上記はいずれも Google Patents 検索 API の応答値(優先日 2019-01-01 以降)— [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22)%20(WiFi%20OR%20%22Wi-Fi%22%20OR%20WLAN%20OR%20%E6%97%A0%E7%BA%BF%E5%B1%80%E5%9F%9F%E7%BD%91%20OR%20802.11)%20TI%3D(%E6%B5%8B%E8%AF%95)%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- J1 の 9 件は Panasonic「マルチリンクWLAN測定のための通信装置および通信方法」(JP2025513368A)、Ericsson「マルチリンク測定レポート」(JP7564952B2)・「マルチリンク動作ベースの測定報告」(JP2024507320A)、InterDigital「WLAN感知測定レポート」(JP2025505382A)、Huawei、NTT「無線センシングシステム…測定依頼装置」(JP7761144B2)と無関係 3 件(放射線検査装置、センサチップ外観検査など)で、試験装置の発明はなし — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22)%20TI%3D(%E8%A9%A6%E9%A8%93%20OR%20%E6%B8%AC%E5%AE%9A%20OR%20%E3%83%86%E3%82%B9%E3%83%88%20OR%20%E6%A4%9C%E6%9F%BB)%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- KR1 の 20 件は Ericsson「다중 링크 측정 보고」(KR20230113375A)、LG「멀티 AP 시스템에서 공간 재사용을 위한 측정」(WO2021172727A1)、現代自動車「협력에 기반한 채널 측정」(KR20250033998A)、Huawei、Samsung、小米の測定報告系と無関係な半導体テスト等で、試験装置の発明はなし — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22%EB%8B%A4%EC%A4%91%20%EB%A7%81%ED%81%AC%22%20OR%20%22%EB%A9%80%ED%8B%B0%20%EB%A7%81%ED%81%AC%22)%20TI%3D(%EC%8B%9C%ED%97%98%20OR%20%ED%85%8C%EC%8A%A4%ED%8A%B8%20OR%20%EC%B8%A1%EC%A0%95%20OR%20%EA%B2%80%EC%82%AC)%26after%3Dpriority%3A20190101%26num%3D100&exp=)
- C4(EMLSR/EMLMR+测试)16 件は Huawei、Canon、Intel、Apple、InterDigital、Qualcomm、Ericsson、ASUS などのプロトコル特許のみ — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(EMLSR%20OR%20EMLMR)%20(%22%E6%B5%8B%E8%AF%95%22)%26after%3Dpriority%3A20190101%26num%3D100&exp=)

**(2) 以前のヒットの検証(公報ページで要約・請求項・法的イベントを確認)**

- **US 12,647,807 B2**「Wireless traffic sniffing for multi-link operation」(マルチリンク動作のための無線トラフィック・スニッフィング)。譲受人 Cisco Technology, Inc.、発明者 Sanjay Kishore Katabathuni、Brian Hart。優先日=出願日 2024-03-04(出願番号 US 18/594,604)、公開 US 2025/0280310 A1 は 2025-09-04、登録 2026-06-02、ステータス Active(調整後満了 2044-12-19)、ファミリーは US のみ。CPC は H04W24/08、H04W84/12、H04W88/08 等。請求項 1: 無線スニッフィング装置が第 1 リンク(MLD の第 1 MAC アドレス)で第 1 フレーム、第 2 リンク(第 2 MAC アドレス)で第 2 フレームを受信し、両リンク MAC アドレスと MLD MAC アドレスのマッピングを生成し、フレームのコピーとともに MLD MAC アドレスをトラフィック解析ツールに供給する方法。従属項に radiotap ヘッダでの供給、MAC ヘッダ欄の上書き、専用の MAC アドレス相関フレームのブロードキャスト — [US12647807B2](https://patents.google.com/patent/US12647807B2/en)
- **US 12,598,664 B2**「Packet capture for multi-link device」(マルチリンクデバイスのパケットキャプチャ)。譲受人 Hewlett Packard Enterprise Development LP、発明者 Yongchang Guo、Xuguang Jia、Qiang Zhou。優先日=出願日 2023-04-28(US 18/308,838)、公開 US 2024/0365413 A1 は 2024-10-31、非最終拒絶 2025-07-11、登録 2026-04-07、Active(調整後満了 2044-05-13)、ファミリーは US のみ。CPC は H04L43/04、H04W76/15 等。請求項 1: モニタ AP が MLD の MAC アドレスを取得し、それに基づき監視すべき複数リンクを決定し、複数リンク上で MLD が送信するパケットをキャプチャし、各パケットのパケットキャプチャ・ヘッドルーム内の MLD MAC フィールドに当該 MAC アドレスを挿入する方法。従属項に統一タイムラインの TSF タイムスタンプ挿入、MLD MAC/TID/シーケンス番号/TSF によるソート — [US12598664B2](https://patents.google.com/patent/US12598664B2/en)
- **CN118764112A**「一种基于802.11be的无线设备的MLO特性的测试方法和系统」(802.11be 無線機器の MLO 特性の試験方法およびシステム)。出願人 国家无线电监测中心检测中心(State Radio Monitoring Center Testing Center)、発明者 宫剑ほか 7 名。出願日=優先日 2024-07-11(CN202410929612.2)、公開 2024-10-11、2024-10-29 実体審査請求発効(SE01)、Google 表示ステータス Pending(登録公報 B は検索結果に現れず)、ファミリーなし。CPC は H04B17/309、H04B17/318、H04W24/08、H04W76/15。請求項 1: 被試験機器と対向機器をデータ接続し、信号取得装置で送信信号を取得、第 1 測定器(従属項でスペクトラムアナライザ)でスペクトル解析して周波数別信号強度の時間変化図から動作周波数とマルチリンク同時動作能力を判定し、第 2 測定器の単一周波数掃引で MLO 特性試験要求の標準動作周波数範囲の上下限周波数における最大 EIRP を測定し、MLO 特性要求への適合を判定 — [CN118764112A](https://patents.google.com/patent/CN118764112A/zh)
- **CN118984204A** の正式名称は「用于WiFi7的多频段测试方法、装置、设备及存储介质」(WiFi7 用のマルチバンド試験方法・装置・機器・記憶媒体)、出願人は 灿芯技术(深圳)有限公司(Canxin Technology (Shenzhen))、発明者 曲雅江。出願日 2024-10-22、公開 2024-11-19、2025-09-12 に公開後拒絶(RJ01)でステータス Ceased。本文中に「多链路」51 回・「MLO」14 回が出現し、請求項 1 自体が「各試験周波数帯に対応するマルチリンクの性能試験」を含む(マルチリンクに明確に言及)。請求項 1: 予め設定した空間損失マッピングから既知帯(従属項で 2.4 GHz)に対する各試験帯(5/6 GHz)の減衰補償パラメータを決定し、総合減衰行列と補償パラメータで各帯の空間ストリーム信号を減衰補償し、補償後の信号でマルチリンクの性能試験を行う — [CN118984204A](https://patents.google.com/patent/CN118984204A/zh)
- **CN223786066U**「一种WiFi7射频测试装置」(WiFi7 RF 試験装置、実用新案)。権利者 中检集团南方测试股份有限公司、考案者 尤兴锦・王士杰・孙交辉。出願 2025-01-08、登録公告 2026-01-09、Active(満了予定 2035-01-08)。請求項 1: 信号発生器、被試験機器との間で試験信号の周波数を引き上げる「扩频模块」(周波数変換サブシステム)、受信性能を試験する第 1 試験器、試験監視装置。MLO は背景・課題の記載(マルチリンク動作時の干渉シナリオ)に 2 回出るのみで請求項には現れない — [CN223786066U](https://patents.google.com/patent/CN223786066U/zh)

**(3) 新たに確認した MLO 関連の試験発明(公報ページ確認済み)**

*Tier A — 発明の名称または請求項が MLO/マルチリンクを直接の試験対象とするもの(上記 US 2 件・CN118764112A・CN118984204A に加えて)*

- **CN118175569A**「测试装置及多链路性能测试系统」(試験装置およびマルチリンク性能試験システム)。出願人 中国电信股份有限公司技术创新中心・中国电信股份有限公司、発明者 胡磊国・洪博宇。出願 2024-04-12、公開 2024-06-11、実体審査中(SE01 2024-06-28)、Pending、ファミリーなし。CPC H04W24/06、H04B17/0087、H04B17/3911/3912。課題: MLO の RvR/性能試験でチャネルエミュレータのチャネル数が帯域数×ストリーム数だけ必要になりコスト高。請求項 1: シールド環境内の被試験機器のマルチリンク性能試験用装置で、補助機器(対向機)に接続した減衰器マトリクスが各試験帯の複数空間ストリームを個別に減衰し、複数の合波器で合波し、チャネルエミュレータで処理してシールド環境へ送る — [CN118175569A](https://patents.google.com/patent/CN118175569A/zh)
- **CN119421183A**「一种多链路测试方法、系统、计算机设备及存储介质」(マルチリンク試験方法・システム)。出願人 深圳市共进电子股份有限公司、発明者 陈小花ほか。出願 2024-11-12、公開 2025-02-11、実体審査中(SE01 2025-02-28)、Pending。CPC H04L43/50、H04L43/0811、H04W24/08。請求項 1: 主制御端末が試験端末間の ping で被試験無線機器と対向機器の疎通を確認→ネットワーク試験ツールで接続安定性を確認→無線コマンド設定を被試験機器に送り、異なる周波数帯の組合せからなるマルチリンクの切断・再接続を行わせてリンク安定性を検証(自動化・無人化)— [CN119421183A](https://patents.google.com/patent/CN119421183A/zh)
- **CN119653427A**「多链路的负载均衡测试方法、装置、设备及存储介质」(マルチリンクの負荷分散試験方法)。出願人 灿芯技术(深圳)有限公司、発明者 曲雅江。出願 2025-02-17、公開 2025-03-18、2026-01-02 公開後拒絶(RJ01)、Ceased。請求項 1: 対象 AP のマルチリンク総スループットと、試験環境変化条件下での少なくとも 2 リンクの伝送変化パラメータを取得し、AP の現在の負荷分散ポリシーから各リンクの標準パラメータを求め、一致すれば合格と判定 — [CN119653427A](https://patents.google.com/patent/CN119653427A/zh)
- **CN119183144A**「一种基于wifi7无线局域网设备的性能测试方法及装置」(WiFi7 無線 LAN 機器の性能試験方法および装置)。出願人 深圳东昇射频技术有限公司、発明者 郭星星ほか。出願 2024-08-21、公開 2024-12-24、実体審査中(SE01 2025-01-10)、Pending。CPC H04W24/08、H04W24/10。請求項 1: 試験項目ごとの校正係数を取得し、被試験機器の規則パラメータから試験ケースパラメータを設定、RF コントローラに試験項目選択を指示し、WiFi7 性能基準への適合を評価して報告書を生成。請求項 2 で「被試験機器がサポートするマルチリンク動作(多链路操作)周波数帯を決定し、校正済みスペクトラムアナライザでデータ伝送中の動作パラメータを実時間検出」する MLO 試験項目を規定(本文中「多链路」20 回・「MLO」14 回)— [CN119183144A](https://patents.google.com/patent/CN119183144A/zh)

*Tier B — Wi-Fi 7 試験発明で、MLO が課題・実施例・従属項レベルで扱われるもの*

- **CN119211973B**(公開 CN119211973A)「一种射频通用模组及wifi性能及组网测试系统」(RF 汎用モジュールおよび WiFi 性能・メッシュ組網試験システム)。出願人 浙江剑桥通信设备有限公司、発明者 朱智明。出願 2024-11-26、公開 2024-12-27、登録 2025-02-18、Active。CPC H04W24/08、H04W24/02。課題の記載: 既存の「WIFI MLO 整機性能試験」は距離を伸ばす試験か全帯同一減衰でしか行えず、帯域別の減衰制御ができない。請求項 1: 1 分 4 分配器/可変減衰器(4 路 8–107 dB)/RF MUX として構成可能な RF 汎用モジュールで、各出力経路が 2.4/5/6 GHz を個別に減衰制御(請求項に MLO の語はなし、本文で MLO 14 回)— [CN119211973A](https://patents.google.com/patent/CN119211973A/zh)
- **CN120320875A**「一种基于真实芯片的ap或sta模拟器及其测试方法」(実チップベースの AP/STA シミュレータおよび試験方法)。出願人 杭州永谐科技有限公司、発明者 张运涛ほか。出願 2025-04-29、公開 2025-07-15、実体審査中、Pending。CPC H04L43/50、H04B17/15、H04B17/29。請求項 1: シールド筐体内に Controller モジュール(トラフィック生成・制御)と、実 Wi-Fi 7 チップ搭載ハードウェアモジュールを複数持つ SimUnit モジュール 2 層以上(分配器と RF ケーブルで合波、各 SimUnit が独立 IP)、電源モジュール。請求項 3 で SimUnit が 320 MHz・4096-QAM・マルチリンク動作をサポート、本文で RadioInfo に MLO モード/単一バンドモード設定 — [CN120320875A](https://patents.google.com/patent/CN120320875A/zh)
- **CN120812632A**「无线组网设备的性能测试方法、系统、装置、设备、介质和产品」(無線組網機器の性能試験方法ほか)。出願人 中国电信股份有限公司技术创新中心・中国电信股份有限公司、発明者 胡磊国・洪博宇(CN118175569A と同一)。出願 2025-07-09、公開 2025-10-17、実体審査中、Pending。CPC H04W24/06。請求項 1: AC 1 台と互いにシールド隔離された複数 AP からなる被試験機器について、試験シナリオスクリプトから模擬クライアント数と接続方式を決定し、RF マトリクスとチャネルエミュレータで模擬クライアントを各 AP に割り当ててトラフィック試験。本文で接続方式に「WiFi7-MLO」を含み、2.4+5.2 GHz MLO モードでのスループット試験例を記載 — [CN120812632A](https://patents.google.com/patent/CN120812632A/zh)
- **CN118317345A**「性能测试系统、方法、装置和控制设备」(性能試験システム・方法・装置・制御機器)。出願人 中国电子产品可靠性与环境试验研究所(工信部電子第五研究所/中国賽宝実験室)、発明者 赵凯ほか。出願 2024-05-06、公開 2024-07-09、実体審査中、Pending。CPC H04W24/06、H04W24/02。請求項 1: 被試験無線機器、制御機器、目標無線シミュレータ、2 台以上の干渉無線シミュレータ、2 台以上の競合無線シミュレータで被試験リンク・干渉リンク・共存リンク・競合リンクを構成し、干渉・競合下での受信信号から性能データを決定。本文で Wi-Fi 7 の MLO を背景に挙げ、「被試験機器に対するマルチリンクアグリゲーションの性能試験」を実現形態として記載 — [CN118317345A](https://patents.google.com/patent/CN118317345A/zh)
- **CN117614568B**(公開 CN117614568A)「干扰性能测试系统」(干渉性能試験システム)。出願人 同上(賽宝)。出願 2023-11-28、公開 2024-02-27、登録 2026-05-12。CPC H04B17/345、H04B17/3912。上位機、被試験リンク用の第 1 模擬装置、干渉リンク用の第 2 模擬装置、複数の指向性アンテナ。「多链路」は本文 1 回のみで MLO 特化ではない — [CN117614568A](https://patents.google.com/patent/CN117614568A/zh)
- **CN223786066U**(中検南方、上記)。MLO は背景のみ — [CN223786066U](https://patents.google.com/patent/CN223786066U/zh)
- **CN123203675A**「一种综测仪生成和分析含干扰测试信号的方法」(総合試験器が干渉入り試験信号を生成・解析する方法)。出願人 深圳市极致汇仪科技有限公司(Shenzhen iTest Technology、試験器ベンダー)、発明者 张晶・郑泽。出願 2026-09-22、公開 2026-12-01、Pending。請求項 1: 総合試験器の VSG が干渉信号を試験信号に重畳して被試験チップへ出力し、VSA が受信した混合信号から干渉信号を分離してそれぞれスペクトル解析。MLO への言及は本文 1 回 — [CN123203675A](https://patents.google.com/patent/CN123203675A/zh)
- **CN122052934A**「天线辐射灵敏度测试方法、装置、终端设备及存储介质」(アンテナ放射感度試験方法)。出願人 深圳市共进电子股份有限公司。出願 2026-03-05、公開 2026-05-15、実体審査中。無線総合試験器+RF 分配器+LNA で伝導感度と等価放射感度の差を求める。MLO への言及は本文 1 回 — [CN122052934A](https://patents.google.com/patent/CN122052934A/zh)
- **CN121643958A**「无线信道仿真仪和无线信道参数预测方法」(無線チャネルエミュレータおよびチャネルパラメータ予測方法)。出願人 中国移动通信集团有限公司・中移(杭州)信息技术有限公司。出願 2025-12-17、公開 2026-03-10、実体審査中。CPC H04W24/06、H04B17/3912。LLM を訓練・校正してチャネルモデリングを行うエミュレータ。「多链路」は本文 1 回 — [CN121643958A](https://patents.google.com/patent/CN121643958A/zh)
- **US 12,526,062 B2**「Calibrating primary and auxiliary multiple input multiple output radios」(主・補助 MIMO 無線機の校正)。Cisco Technology, Inc.、発明者 Alan W. Dumdei、Malcolm M. Smith、Brian D. Hart。出願 2024-02-27、公開 US 2025/0274202 A1(2025-08-28)、登録 2026-01-13、Active。CPC H04B17/21、H04B17/22。請求項 1: 同一アンテナからの信号を帯域内受信用の第 1 受信機と帯域外受信用の第 2 受信機で同時に受信し、複素信号の差を求めて校正。マルチリンクは本文に 2 回出るのみ — [US12526062B2](https://patents.google.com/patent/US12526062B2/en)

*Tier C — 運用ネットワーク側の MLD 診断・監視(試験装置ではないが隣接領域)*

- Cisco「Client cooperative troubleshooting」US 12,574,764 B2(出願 2023-04-13、登録 2026-03-10、ファミリー WO2024215792A1・EP4695950A1、CPC H04L43/50・H04W24/04)。請求項 1: 第 1 装置がトラブルシューティング要求を受け、同一 BSS の第 3 装置に「トラブルシューティング支援メッセージ」(対象 MAC アドレス、方向など)を通知して事象の記録を依頼。請求項中に MLO/マルチリンクへの言及あり(2 回)— [US12574764B2](https://patents.google.com/patent/US12574764B2/en)
- Cisco「Troubleshooting trigger」US 12,811,848 B2(出願 2023-04-13、登録 2026-11-24、公開 US 2024/0348493 A1、継続出願 US 2026/0135753 A1、WO2024215714A1)— [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)(公報ページは未取得、書誌のみ)
- HPE「Link failure detection for multi-link device」US 2024/0147276 A1(出願 2022-10-28、公開 2024-05-02。検索結果上に DE102023126847A1「Detecting connection failures in multi-link devices」、CN117956633A「多链路设备的链路故障检测」)— [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)(書誌のみ、請求項未確認)
- Samsung「Electronic device for checking quality of plurality of links, and operating method」WO2026106407A1 / KR20260075968A(優先日 2024-11-18)— 端末自身によるリンク品質確認(タイトルのみ確認)— [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%20TI%3D(test%20OR%20testing%20OR%20tester%20OR%20tested)%26after%3Dpriority%3A20190101%26num%3D100&exp=)

**(4) Wi-Fi 7 を掲げる試験出願だが MLO への言及がゼロ(公報全文で「多链路/MLO/MLD」0 回)— MLO 試験特許には数えない**

- 共進電子 CN119675794A「一种wifi7路由器的测试方法、测试系统和测试终端」(出願 2024-11-26、伝導/放射送信性能から放射感度の線路損失補償を求める)— [CN119675794A](https://patents.google.com/patent/CN119675794A/zh)
- 共進電子 CN119696710A「一种WiFi7设备的辐射灵敏度测试系统…」(出願 2024-11-28)、CN121690436A「一种WiFi7路由器辐射灵敏度干扰测试方法…」(出願 2025-11-11)— [CN119696710A](https://patents.google.com/patent/CN119696710A/zh)、[CN121690436A](https://patents.google.com/patent/CN121690436A/zh)
- 通則康威 CN122698163A「一种多频段WiFi射频校准测试、系统…」(出願 2026-06-03)— [CN122698163A](https://patents.google.com/patent/CN122698163A/zh)
- 中科国技 CN116801294B「无线网络设备的测试系统及测试方法」(出願 2023-07-31、登録 2026-12-04、複数試験サブカードのクライアント模擬)— [CN116801294A](https://patents.google.com/patent/CN116801294A/zh)
- 博鼎実華 CN122395645A「一种基于智能终端的wlan性能测试系统及方法」(出願 2026-04-15)— [CN122395645A](https://patents.google.com/patent/CN122395645A/zh)
- 荣耀 CN118611790B「一种测试方法、测试装置、测试系统及电子设备」(出願 2024-08-07、登録 2025-02-21。複数 DUT が異なる周波数で同時送信する結合試験。マルチリンクへの言及なし)— [CN118611790A](https://patents.google.com/patent/CN118611790A/zh)
- 中移(蘇州)CN118740675A「网络支持度测试方法…」は Web サイトのネットワーク対応度試験で無関係 — [CN118740675A](https://patents.google.com/patent/CN118740675A/zh)

**(5) 出願人別の集計(Tier A+B、公報ページ確認済み 18 ファミリー)**

| 区分 | 出願人 | Tier A | Tier B |
|---|---|---|---|
| 検査・認証機関 | 国家无线电监测中心检测中心 | 1(CN118764112A) | — |
| 検査・認証機関 | 中国电子产品可靠性与环境试验研究所(賽宝) | — | 2(CN118317345A、CN117614568B) |
| 検査・認証機関 | 中检集团南方测试 | — | 1(CN223786066U) |
| 通信事業者 | 中国电信(技术创新中心) | 1(CN118175569A) | 1(CN120812632A) |
| 通信事業者 | 中国移动(杭州) | — | 1(CN121643958A) |
| ODM/CPE メーカー | 深圳市共进电子 | 1(CN119421183A) | 1(CN122052934A) |
| ODM/CPE メーカー | 浙江剑桥通信设备 | — | 1(CN119211973B) |
| 試験ソリューション系中小企業 | 灿芯技术(深圳) | 2(CN118984204A、CN119653427A、ともに拒絶) | — |
| 試験ソリューション系中小企業 | 深圳东昇射频技术 | 1(CN119183144A) | — |
| 試験ソリューション系中小企業 | 杭州永谐科技 | — | 1(CN120320875A) |
| 試験器ベンダー(中国) | 深圳市极致汇仪科技(iTest) | — | 1(CN123203675A) |
| ネットワーク機器ベンダー | Cisco Technology | 1(US 12,647,807) | 1(US 12,526,062) |
| ネットワーク機器ベンダー | Hewlett Packard Enterprise | 1(US 12,598,664) | — |

- 出願人・件数は各公報ページの記載に基づく(各行の公報 URL は上記 (2)(3) を参照)— [CN118764112A](https://patents.google.com/patent/CN118764112A/zh) ほか
- 計測器ベンダー名義の文献も出願人非限定検索に現れた(本ラウンドの対象外、書誌のみ): Rohde & Schwarz US12532199B2「Method and system for testing a performance of a multi-link communication system」(優先日 2023-07-24、公開日 2026-01-20)、Keysight US 12,645,554 B2 / US 2025/0307095 A1 / DE102025111559A1「System and method for planning and executing test of electronic device」(出願 2024-03-28、登録 2026-06-02)— [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%22%20OR%20multilink)%20(WLAN%20OR%20%22Wi-Fi%22%20OR%20WiFi%20OR%20802.11)%20TI%3D(test%20OR%20testing%20OR%20tester)%26after%3Dpriority%3A20190101%26num%3D100&exp=)、[USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)

### Inferences
- 中国の MLO 試験出願は「試験する側」(検査機関、キャリアの受入試験部門、CPE の ODM、試験治具メーカー)から出ており、「試験される側」のチップ・端末大手は MLO 試験そのものを特許化していない(少なくとも公開済み・タイトル/請求項レベルでは)。大手は試験ノウハウを社内に留めているか、計測器ベンダーに委ねていると考えられる。
- 中国出願は全件が単独の CN 出願でファミリーなし(PCT・外国出願なし)。国外での権利行使を想定しない防衛的・実績作り的な出願とみられ、日本・米国・欧州での FTO 上の影響は小さい。
- 燦芯技術の 2 件はいずれも公開後 1 年以内に拒絶されており、MLO 性能試験の一般的な方法クレーム(減衰補償して試験する、負荷分散を比較する)は進歩性のハードルが高いことを示唆する。一方、登録に至ったのは具体的なハードウェア構成(剣橋通信の RF 汎用モジュール、賽宝の干渉試験系、中検南方の実用新案)と、MLD MAC アドレスの対応付けという具体的技術課題を解く米国 2 件。

### Gaps
- Huawei、荣耀、小米、OPPO、vivo、TP-Link、ZTE、锐捷、新華三、CAICT/泰爾について「MLO 試験発明は見つからなかった」が、これはタイトル・分類ベースの検索結果であり、出願人名を指定した網羅検索は行っていない(出願人別検索は別担当)。
- 中国の法的ステータスは Google Patents 表示のみ。CNIPA 公式(中国及多国专利审查信息查询)での確認は未実施で、直近数か月の登録・拒絶が未反映の可能性がある。
- 山東信通電子 CN122120813A「Wi-Fi fault diagnosis method…」(優先日 2024-11-29)、成都西加雲杉 CN122765557A「一种无线网络的自动诊断修复方法及系统」(優先日 2026-06-25)は K との一致でヒットしたがタイトルのみ確認で、MLO との関係は未確認。
- 2023 年出願の一般的な Wi-Fi 試験出願(同維 CN117479221A、共進 CN117938724A / CN116545888B、東昇射頻 CN121099353A、長虹新網 CN123226710A、歌爾 CN119211086A、深鈦智能 CN118400048A、荣耀 CN117453472B)はレート制限のため公報ページ未取得で、MLO 言及の有無は未確認。

---

## 3. 技術テーマ別の分類 — どのテーマが多く、どこが空白か

### Takeaway
確認できた文献は「①マルチバンド減衰/チャネルエミュレーションによる MLO スループット・RvR 性能試験系」に集中し、次いで「②マルチリンク・スニファ/パケットキャプチャ」「③AP/STA 模擬器」「④規制適合(型式認定)測定」が各 1〜3 件。EMLSR/EMLMR のリンク切替遅延測定、NSTR/STR 判定、リンク毎 EVM/PER、MLD 無線の量産(ノンシグナリング)試験・校正、MLD の OTA 試験を請求項に掲げる文献は、出願人非限定の検索では 1 件も見つからなかった。

### Cited Findings
- **テーマ① MLO 性能(スループット/RvR/安定性/負荷分散)試験系 — 最多(Tier A 5 件+Tier B 3 件)**: 中国電信 CN118175569A(減衰器マトリクス+合波器+チャネルエミュレータ)、燦芯 CN118984204A(帯域別減衰補償、拒絶)、燦芯 CN119653427A(負荷分散試験、拒絶)、共進 CN119421183A(リンク切断・再接続の自動安定性試験)、東昇射頻 CN119183144A(試験項目別校正+MLO 帯域検出)、剣橋通信 CN119211973B(帯域別減衰の RF 汎用モジュール、登録)、中国電信 CN120812632A(模擬クライアント+RF マトリクス、MLO 接続)、賽宝 CN118317345A(干渉・競合下の性能、MLO アグリゲーション)— [CN118175569A](https://patents.google.com/patent/CN118175569A/zh)、[CN118984204A](https://patents.google.com/patent/CN118984204A/zh)、[CN119653427A](https://patents.google.com/patent/CN119653427A/zh)、[CN119421183A](https://patents.google.com/patent/CN119421183A/zh)、[CN119183144A](https://patents.google.com/patent/CN119183144A/zh)、[CN119211973A](https://patents.google.com/patent/CN119211973A/zh)、[CN120812632A](https://patents.google.com/patent/CN120812632A/zh)、[CN118317345A](https://patents.google.com/patent/CN118317345A/zh)
- **テーマ② マルチリンク・スニファ/パケットキャプチャ — 2 件(いずれも米国登録)**: Cisco US 12,647,807(スニファがリンク MAC と MLD MAC を対応付けて解析ツールへ供給)、HPE US 12,598,664(モニタ AP が MLD の全リンクをキャプチャし MLD MAC と TSF を付加)。`K TI=(sniffer OR sniffing OR capture OR capturing)` は 6 件で、残り 4 件は Canon・Qualcomm の無関係文献 — [US12647807B2](https://patents.google.com/patent/US12647807B2/en)、[US12598664B2](https://patents.google.com/patent/US12598664B2/en)
- **テーマ③ AP MLD/non-AP MLD を模擬する試験機器 — 1〜2 件**: 永諧科技 CN120320875A(実 Wi-Fi 7 チップ搭載の AP/STA シミュレータ、MLO モード設定可)、中国電信 CN120812632A(STA エミュレータ板)。`K TI=(emulator OR emulation OR simulator OR simulation OR emulating)` は 12 件 — [CN120320875A](https://patents.google.com/patent/CN120320875A/zh)
- **テーマ④ 規制適合・型式認定測定 — 1 件**: 国家無線電監測中心検測中心 CN118764112A(スペクトラム解析によるマルチリンク同時動作能力の判定と帯域端 EIRP 測定)。`K TI=(verification OR certification OR conformance OR compliance OR verifying)` 57 件は Apple/Intel/MediaTek の「operating channel validation」、Qualcomm の「RF exposure compliance」等のプロトコル・端末制御特許で、規制試験方法の発明は含まれない — [CN118764112A](https://patents.google.com/patent/CN118764112A/zh)
- **テーマ⑤ RF 試験装置(一般的な Wi-Fi 7 RF、MLO は背景のみ)— 3〜4 件**: 中検南方 CN223786066U、極致匯儀 CN123203675A、共進 CN122052934A、Cisco US 12,526,062(主・補助受信機の校正)— [CN223786066U](https://patents.google.com/patent/CN223786066U/zh)、[CN123203675A](https://patents.google.com/patent/CN123203675A/zh)、[US12526062B2](https://patents.google.com/patent/US12526062B2/en)
- **テーマ⑥ 運用時の MLD 診断・監視(隣接領域)— 3〜5 件**: Cisco トラブルシューティング 2 ファミリー、HPE リンク障害検出、Samsung リンク品質確認 — [US12574764B2](https://patents.google.com/patent/US12574764B2/en)
- **空白(ヒットなし)の裏付け**: (a) EMLSR/EMLMR — `(EMLSR OR EMLMR) ("测试")` 16 件、USPTO U14(請求項に試験機器語を含む EMLSR/MLD 文献)は Keysight 1 ファミリーのみで、切替遅延の測定を請求する文献なし。(b) 校正 — `K TI=(calibration…)` 33 件は TWT 校正、RTT 誤差校正、発振器温度校正など運用時の「調整」で、MLD 無線の量産校正はなし。(c) G01R31 × K は実質 0。(d) 日本語・韓国語のタイトル検索は試験発明 0 — [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(EMLSR%20OR%20EMLMR)%20(%22%E6%B5%8B%E8%AF%95%22)%26after%3Dpriority%3A20190101%26num%3D100&exp=)、[USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)

### Inferences
- 既存文献は「複数帯域に同時に信号経路を用意し、帯域ごとに減衰を制御する」という試験系の配線・構成に偏っており、MLO 固有のプロトコル挙動(EMLSR の遷移遅延・パディング遅延、NSTR 時の同期送信、TID-to-Link マッピング、リンク再構成)を時間領域で測定・検証する計測器側の方法は、出願人非限定の検索範囲では空白に近い。計測器メーカーにとっては出願余地が大きい領域と考えられる(ただし計測器ベンダー名義の文献は別担当の調査結果と突き合わせる必要がある)。
- スニファ領域は Cisco と HPE が「リンク MAC ↔ MLD MAC の対応付け/キャプチャヘッダへの MLD MAC 挿入」という基本的な着想を米国で権利化済みであり、マルチリンク対応プロトコルアナライザを製品化する場合は請求項 1 との対比が必要。両者とも US 単独ファミリーで日本・欧州・中国の対応出願は確認されなかった。

### Gaps
- 「空白」は公開済み文献かつタイトル/分類/主要キーワードで拾える範囲での結論。全文にしか MLO 試験の記載がない文献(例: 一般的な Wi-Fi 試験器特許の実施例に EMLSR 測定が書かれているケース)は拾えていない可能性がある。
- 計測器ベンダー(Anritsu、Keysight、R&S、LitePoint、NI、Spirent 等)の文献は本ラウンドの対象外で、テーマ別件数には含めていない。

---

## 4. 出願動向(優先年 2019–2025)と法域別の分布

### Takeaway
MLO を対象に含む試験発明の最先の優先日は 2023 年(HPE 2023-04-28)で、2019–2022 年は 0 件、2024 年に 9 件へ急増し 2025 年は 5 件(未公開分があるため暫定)。法域は CN 15(うち実用新案 1)、US 3 で、WO・EP・JP・KR・TW を第一国または対応国とする試験発明は確認できなかった。

### Cited Findings
- **優先年別(Tier A+B の 18 ファミリー、各公報ページの優先日)**

| 優先年 | 件数 | 文献 |
|---|---|---|
| 2019–2022 | 0 | —(隣接領域の HPE リンク障害検出が 2022-10-28) |
| 2023 | 2 | US 12,598,664(HPE、04-28)、CN117614568B(賽宝、11-28) |
| 2024 | 9 | US 12,526,062(Cisco、02-27)、US 12,647,807(Cisco、03-04)、CN118175569A(04-12)、CN118317345A(05-06)、CN118764112A(07-11)、CN119183144A(08-21)、CN118984204A(10-22)、CN119421183A(11-12)、CN119211973B(11-26) |
| 2025 | 5 | CN223786066U(01-08)、CN119653427A(02-17)、CN120320875A(04-29)、CN120812632A(07-09)、CN121643958A(12-17) |
| 2026 | 2 | CN122052934A(03-05)、CN123203675A(09-22) |

  — 各日付の出典: [US12598664B2](https://patents.google.com/patent/US12598664B2/en)、[CN117614568A](https://patents.google.com/patent/CN117614568A/zh)、[US12526062B2](https://patents.google.com/patent/US12526062B2/en)、[US12647807B2](https://patents.google.com/patent/US12647807B2/en)、[CN118175569A](https://patents.google.com/patent/CN118175569A/zh)、[CN118317345A](https://patents.google.com/patent/CN118317345A/zh)、[CN118764112A](https://patents.google.com/patent/CN118764112A/zh)、[CN119183144A](https://patents.google.com/patent/CN119183144A/zh)、[CN118984204A](https://patents.google.com/patent/CN118984204A/zh)、[CN119421183A](https://patents.google.com/patent/CN119421183A/zh)、[CN119211973A](https://patents.google.com/patent/CN119211973A/zh)、[CN223786066U](https://patents.google.com/patent/CN223786066U/zh)、[CN119653427A](https://patents.google.com/patent/CN119653427A/zh)、[CN120320875A](https://patents.google.com/patent/CN120320875A/zh)、[CN120812632A](https://patents.google.com/patent/CN120812632A/zh)、[CN121643958A](https://patents.google.com/patent/CN121643958A/zh)、[CN122052934A](https://patents.google.com/patent/CN122052934A/zh)、[CN123203675A](https://patents.google.com/patent/CN123203675A/zh)
- **法域別(同 18 ファミリー)**: CN 15(発明 14+実用新案 1)、US 3、WO 0、EP 0、JP 0、KR 0、TW 0。CN の 15 件はすべて公報ページのファミリー欄に自出願の登録公報(B)以外の記載がなく(外国・PCT 対応なしの単独出願)、US の 3 件も自出願の公開公報(A1)のみで US 単独 — 出典は上記各公報ページ
- **法的状態(2026-12-17 時点の Google Patents 表示)**: 登録 6(US 12,647,807、US 12,598,664、US 12,526,062、CN119211973B、CN117614568B、CN223786066U)、審査中 10(CN118764112A、CN118175569A、CN119421183A、CN119183144A、CN120320875A、CN120812632A、CN118317345A、CN121643958A、CN122052934A、CN123203675A)、拒絶 2(CN118984204A:2025-09-12、CN119653427A:2026-01-02)— 出典は上記各公報ページ
- **隣接領域(Tier C)のファミリー展開**: Cisco「Client cooperative troubleshooting」は WO2024215792A1 と EP4695950A1 を持つ唯一の多国展開例 — [US12574764B2](https://patents.google.com/patent/US12574764B2/en)
- **母集団との対比**: マルチリンク用語を含む公報は Google Patents で 29,413 件、USPTO で 5,463 公報(いずれも 2019 年以降)に対し、MLO を扱う試験発明は出願人非限定検索で 18 ファミリー(Tier A は 8)— [Google Patents xhr/query](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%26after%3Dpriority%3A20190101%26num%3D100&exp=)、[USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/)

### Inferences
- プロトコル特許は 802.11be 標準化の初期(2019–2021 年)から大量に出願されたのに対し、試験発明は Wi-Fi 7 製品の認証・量産が始まった 2023–2024 年に立ち上がっており、約 4 年の遅れがある。Wi-Fi CERTIFIED 7 開始前後の受入試験・認証試験の需要が出願の引き金になったと推測される。
- 2025 年以降の件数は公開遅延(中国は早期公開が多く出願から 1〜4 か月で公開される例が多いが、米国・PCT は 18 か月)のため過小。特に 2025 年半ば以降の米国・PCT 出願は 2026-12 時点で未公開の可能性が高く、米国勢・計測器ベンダーの直近動向はこの統計に反映されない。
- 試験発明の比率は母集団の 0.1% 未満であり、MLO の試験・測定は特許的にはまだ非常に手薄な領域である。

### Gaps
- 優先年別・法域別の集計は公報ページを確認できた 18 ファミリーに限る小標本であり、統計的な傾向というより事例の列挙に近い。
- 台湾(TW)は Google Patents の収録に依存し、TIPO 公式検索は未実施。日本は J-PlatPat 未実施(Google Patents の日本語タイトル検索 9 件のみ)。
- 2025 年後半〜2026 年出願の未公開分は把握不能。
