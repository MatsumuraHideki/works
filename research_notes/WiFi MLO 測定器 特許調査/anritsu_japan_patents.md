# 日本の計測器ベンダー（アンリツ等）による Wi-Fi 7 (IEEE 802.11be) MLO 測定器関連特許の調査（2026年12月時点）

> **調査上の重要な制約（必読）**
> - 本セッションでは `patents.google.com` と `patents.justia.com` への WebFetch がネットワーク許可リスト外で失敗した（`getaddrinfo ENOTFOUND`）。ツールの指示に従い、他の特許DB（J-PlatPat、Espacenet、Patentscope、IP Force 等）への直接アクセスも試行していない。
> - したがって本ノートは **WebSearch（検索エンジンの要約とスニペット）だけ** に基づく。公報本文・請求項・J-PlatPat の経過情報は一次確認できていない。
> - 結論の「明示的な MLO 特許は見つからなかった」は **「検索エンジン経由では発見できなかった」** という意味であり、「存在しない」ことの証明ではない。確定には J-PlatPat / Google Patents での出願人×キーワード検索が必要（推奨検索式は末尾の Gaps に記載）。
> - WebSearch は計27回実行（日本語・英語、標準/拡張モード）。

---

## Q1. アンリツの特許・出願のうち、タイトル/要約/請求項でマルチリンク（MLO / MLD / 802.11be）に明示的に言及するものはどれか

### Takeaway
検索エンジン経由の調査では、アンリツ株式会社名義で「マルチリンク / MLO / MLD / EMLSR / EMLMR / STR / NSTR / TID-to-link mapping」を明示する特許・公開公報は **1件も確認できなかった**。最も近いのは、MT8862A のネットワークモード（DUT と接続確立して RF 測定）に対応する WLAN テスタ特許 US 12,526,710（6 GHz 帯 Non-PSC 接続方法）で、これは MLO 特許ではない。

### Cited Findings
- 英語クエリ「Anritsu patent measurement device multi-link operation MLD wireless LAN tester」では、アンリツの MLD 測定特許はヒットせず、製品ニュース（MT8862A の Wi-Fi 7 対応）のみが返った — [日刊工業新聞 企業リリース](https://www.nikkan.co.jp/releases/view/164295)、[Electronic Specifier](https://www.electronicspecifier.com/?p=28189)
- 日本語クエリ「アンリツ 特開 測定装置 マルチリンク 無線LAN MLD 測定方法」でも該当公報はヒットせず、返ってきた MLD 関連特許（US 12,317,351、US 12,532,369 等）はチップ/端末ベンダーのプロトコル特許でアンリツのものではない — [USPTO US 12317351](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12317351)、[USPTO US 12532369](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12532369)
- 「Anritsu "non-AP MLD" OR "AP MLD" measurement device patent application」でも AP MLD / non-AP MLD に言及するアンリツ出願は見つからず、ヒットしたのは Open RAN 試験（US 2023/0319610 A1）、MIMO 基地局測定（JP7509819B2）など無関係のもの — [Verdict（US20230319610A1 の紹介）](https://www.verdict.co.uk/anritsu-files-patent-for-measurement-device-for-testing-components-in-open-ran/)、[Patsnap Eureka JP7509819B2](https://eureka.patsnap.com/patent/JP7509819B2)
- **最も近い WLAN テスタ特許（検証度：中。検索要約のみ、公報本文は未読）**
  - 番号: **US 12,526,710**（B1/B2 の別は未確認）
  - 名称: "Measurement apparatus and non-PSC connection method therefor"
  - 権利者: Anritsu Corporation
  - 発明者（検索要約による）: Shusaku Yamashita, Toru Yamasaki, Masahiro Arayama, Akihito Yoshito
  - 出願日: 2023年11月22日（米国出願日）
  - 登録日: 検索要約では **2026年1月13日** と **2025年12月23日** の2つの日付が出ており食い違う（Justia の一覧ページで隣接特許の日付が混入した可能性）。要 USPTO 確認
  - 法的状態: 登録済み（granted）
  - 課題: 6 GHz 帯 WLAN では DUT は PSC（Preferred Scanning Channel）しかスキャンしないことが多く、ユーザーが Non-PSC チャネルを指定するとテスタと DUT が接続できない
  - 解決手段: DUT がサポートするチャネルから1つを選ぶチャネル選択制御部、選択チャネルで DUT とネットワーク接続する無線通信部、送受信特性を測る RF 測定部を備え、Non-PSC が指定された場合は **まず PSC で自動接続し、その後チャネル切替指示を DUT に送って Non-PSC へ移行** させる。従属項で切替指示に IEEE 802.11 の Channel Switch Announcement / Extended Channel Switch Announcement フレームを用いることを規定
  - MLO との関係: マルチリンクへの言及は検索要約からは確認できない。単一リンクのチャネル移行技術
  - 出典 — [USPTO 公報PDF US 12526710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12526710)、[Justia: Patents Assigned to Anritsu Corporation](https://patents.justia.com/assignee/anritsu-corporation)
- **内容未確認の候補（番号と名称・出願人のみ確認。MLO/WLAN との関連は不明）**
  - **特開2025-105094**「測定装置および測定方法」、出願人: アンリツ株式会社。「アンリツ マルチリンク 無線LAN 測定装置」系クエリの結果に出現したが、要約・請求項は取得できず、WLAN/MLO 関連かは **未検証** — [IP Force 特開2025-105094](https://ipforce.jp/patent-jp-P_A1-2025-105094)
  - **JP2023141912A（特開2023-141912）**「測定装置および測定方法」。アンリツ関連クエリでヒットしたが、出願人・内容とも **未検証** — [Google Patents JP2023141912A](https://patents.google.com/patent/JP2023141912A/ja)
- **MLO と無関係と確認できたもの（誤認防止のため記載）**
  - 特開2022-106565 / 特許第7366947号「測定装置、及び測定方法」（アンリツ）。移動端末からの被測定信号の IQ データをリングバッファから、トリガー信号のタイミングの前を始点として抽出・解析する装置。セルラー端末向けでマルチリンクとは無関係。なお同じ J-GLOBAL レコードについて検索要約の1つは「2022年7月出願」とし、公開番号（特開2022-…）と整合しない。日付は要確認 — [J-GLOBAL](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202303006931598620)
  - JP7522798B2（アンリツ、2024-07-25 発行）。基地局を模擬する移動端末試験装置の MCS 探索方法。セルラー向けで WLAN ではない — [Patsnap Eureka JP7522798B2](https://eureka.patsnap.com/patent/JP7522798B2)
  - US 12,253,610 "Network measurement device and network measurement method"（Anritsu Corporation、2025年登録）。TREA の一覧に掲載されているが、802.11be/マルチリンクを扱うかは未検証 — [TREA: Anritsu Corporation](https://trea.com/organization/anritsu-corporation/622709d0-3d13-4c84-aa5d-96fab22916e8)
- アンリツ自身は MT8862A のデータレート制御について「アンリツの特許技術により、IEEE 802.11ac/ax のすべてのデータレートで RF 評価が行える」と公表しているが、リリースに特許番号の記載はない — [アンリツ ニュースリリース 2019-12-23](https://www.anritsu.com/ja-JP/test-measurement/news/news-releases/2019/2019-12-23-jp01)、[アンリツ ニュースリリース 2021-06-17](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2021/2021-06-17-jp01)

### Inferences
- アンリツの WLAN テスタ特許は「測定装置および測定方法」「Measurement apparatus and … method therefor」のような汎用的な名称で出願される傾向があり、タイトルに「マルチリンク」が入らない可能性が高い。タイトル検索ではなく全文/請求項検索（J-PlatPat の全文検索、Google Patents の assignee 絞り込み）が必要。
- US 12,526,710 の発明者グループ（Yamashita / Yamasaki / Arayama / Yoshito）は、発明内容から MT8862A ネットワークモードの開発に関わる可能性があり（未検証の推測）、同じ発明者名で J-PlatPat / Google Patents を検索すれば MLO 関連出願が見つかる可能性がある（推測）。
- 特許出願は出願から約18か月で公開されるため、2025年半ば以降に出願された MLO 関連発明は2026年12月時点で未公開の可能性がある（一般的な制度上の推論）。

### Gaps
- アンリツ名義で「マルチリンク」「MLD」「EMLSR」を請求項・明細書に含む公報の有無は **未確定**。J-PlatPat / Google Patents の全文検索が実施できなかったため。
- 特開2025-105094 と JP2023141912A の要約・請求項・出願日・発明者・法的状態は取得できなかった。
- US 12,526,710 の対応日本出願（優先権基礎出願、おそらく2022年末〜2023年の特願）の公開番号・特許番号は特定できなかった。正確な登録日（2025-12-23 か 2026-01-13 か）も未確定。
- MT8862A の「全データレート制御」特許（アンリツが「特許技術」と称するもの）の公報番号は特定できなかった。

---

## Q2. それらの特許はどんな技術課題を解決しているか（リンク別測定、複数バンド同時シグナリング、EMLSR リンク切替、ネットワークモードでの RF 測定など）

### Takeaway
MLO 固有の課題（リンク別 PER/スループット/送信電力/EVM、AP MLD の複数リンク同時エミュレーション、EMLSR リンク切替遅延測定）を扱うアンリツ特許は確認できなかった。確認できた範囲のアンリツ WLAN テスタ特許・公表技術は「ネットワークモード（DUT と接続確立した状態）での RF 測定を成立させるための接続/レート制御」が中心である。

### Cited Findings
- US 12,526,710 の課題は「6 GHz 帯の Non-PSC チャネルでのネットワーク接続確立」。解決手段は PSC で接続後に CSA/ECSA フレームでチャネル切替させること。ネットワークモードで任意チャネルの RF 測定を可能にする技術 — [USPTO 公報PDF US 12526710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12526710)
- MT8862A のネットワークモードは、チップと測定器の双方に実装されたデータリンク層プロトコルで通信を確立し、実動作状態で RF 特性を評価する方式。アンリツは「データレートごとの信号制御技術」により Wi-Fi 7 を含む主要 WLAN 規格の全データレートで RF 評価できるとしている — [Everything RF（2023年10月）](https://www.everythingrf.com/news/details/17448-anritsu-adds-optional-support-for-the-wi-fi-7-standard-to-its-mt8862a-wireless-connectivity-test-set)、[Microwave Journal](https://microwavejournal.com/articles/41108-anritsu-enhances-wlan-tester-network-mode-to-support-wi-fi-7)
- アンリツの 802.11be アプリケーションノートには、STA→AP 電力測定用のトリガーフレーム設定（Trigger Timeout を 0〜60 秒で設定可能など）が記載されている — [Anritsu Application Note: IEEE 802.11be Compliant TRx Characteristics Evaluation](https://dl.cdn-anritsu.com/en-en/test-measurement/files/Application-Notes/Application-Note/mt8862a-11be-ef2100.pdf)
- アンリツテクニカル No.100（2025年3月）は 802.11be の主要技術として 320 MHz、4096QAM、MRU、MLO を挙げた上で、320 MHz 帯域幅対応オプション（MT8862A-011、MX886200A-031、MX886200A-003）の開発を報告している。MLO 専用の測定機能としての記述は検索要約からは確認できなかった — [アンリツテクニカル No.100 (100-12)](https://dl.cdn-anritsu.com/ja-jp/test-measurement/reffiles/About-Anritsu/R_D/Technical/100/100-12.pdf)、[Anritsu Technical Review No.33 (33-09)](https://dl.cdn-anritsu.com/en-en/about-anritsu/r-d/technical/e-33/33-09.pdf)

### Inferences
- アンリツの公開技術情報は 320 MHz 帯域・4096QAM・2x2 MIMO・OTA といった PHY/RF 評価に重心があり、MLO のリンク間動作（EMLSR 遷移遅延、TID-to-link mapping 等）の測定手法を前面に出した資料は見当たらない。特許出願があるとしても PHY 測定やネットワーク接続制御の文脈に埋め込まれている可能性がある（推測）。

### Gaps
- 「テスタが AP MLD を複数リンクでどうエミュレートするか」「リンク別 PER/スループット/TX パワー/EVM をどう測るか」「リンク切替遅延をどう測るか」を請求項に持つアンリツ特許は発見できず、要約できる対象がない。
- アンリツテクニカル No.100 / Technical Review No.33 の本文（MLO への対応方式、参考文献中の特許の有無）は PDF を直接読めておらず未確認。

---

## Q3. 日本出願の US/CN/EP ファミリーはあるか

### Takeaway
MLO を明示するアンリツ日本出願が特定できなかったため、そのファミリーも特定できていない。近接特許 US 12,526,710 は米国で登録済みだが、対応する JP/CN/EP 公報番号は確認できなかった。

### Cited Findings
- US 12,526,710（Anritsu Corporation、米国出願 2023-11-22）は米国で登録されている。日本の優先権基礎出願があると推測されるが、番号は検索結果に現れなかった — [Justia: Patents Assigned to Anritsu Corporation](https://patents.justia.com/assignee/anritsu-corporation)、[USPTO 公報PDF US 12526710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12526710)
- 日本語で「Non-PSC 測定装置 アンリツ 6GHz 無線LAN 特許」を検索しても対応する特開/特許公報はヒットしなかった（ヒットは無関係な取扱説明書と特開2022-106565 系のみ） — [J-GLOBAL](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202303006931598620)

### Inferences
- アンリツの計測器特許は一般に「日本出願 → 約1年後に US（および CN）へ優先権主張出願」というパターンが多く、US 12,526,710（US 出願 2023-11）には 2022年11月〜2023年の日本基礎出願と CN ファミリーが存在する可能性が高い（一般的傾向からの推測、未検証）。

### Gaps
- US 12,526,710 の JP/CN/EP ファミリー番号。
- 特開2025-105094 の US/CN ファミリーの有無。
- Espacenet / Patentscope の INPADOC ファミリー照会は実施できなかった。

---

## Q4. 他の日本企業（アドバンテスト、横河、菊水など）に MLO 試験関連特許はあるか

### Takeaway
アドバンテスト、横河、菊水電子、リーダー電子のいずれについても、WLAN マルチリンク（MLD）試験装置に関する特許は検索では **確認できなかった**。ヒットしたアドバンテスト特許は半導体/メモリ試験装置のみで、MLD 関連ヒットはすべてプロトコル側（端末・チップベンダー）の特許だった。

### Cited Findings
- 「特許 マルチリンク 試験装置/測定装置 無線LAN MLD アドバンテスト/横河/菊水/リーダー電子/キーサイト」の検索では、アドバンテスト名義のヒットは半導体試験装置・メモリ試験装置・試験エミュレート装置のみで、無線 LAN 試験とは無関係 — [J-GLOBAL 半導体試験装置の自動試験装置及び方法](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200903044488926465)、[J-GLOBAL 試験エミュレート装置](https://jglobal.jst.go.jp/detail?JGLOBAL_ID=200903087860919110)
- 同検索の MLD 関連ヒットは、JP7678873B2「無線LANシステムにおける MLD 間リンクに対する情報を獲得する方法及び装置」や WO2022052708A1（マルチリンク確立方法）などプロトコル特許で、測定器の特許ではない — [Google Patents JP7678873B2](https://patents.google.com/patent/JP7678873B2/zh)、[Google Patents WO2022052708A1](https://patents.google.com/patent/WO2022052708A1/zh)
- 英語で「multi-link / device under test / tester / MLD / EMLSR / test system」と LitePoint、Rohde & Schwarz、Keysight、Anritsu を組み合わせた検索でも、返ってきたのは EMLSR/EMLMR のプロトコル特許（US20230247702A1、US 12,581,548、US 12,543,232、US 12,490,121、US20230109759A1、US20230319923A1、EP4344339A1 など）のみで、テスタベンダーの MLD 試験システム特許はヒットしなかった — [Google Patents US20230247702A1](https://patents.google.com/patent/US20230247702A1/en)、[USPTO US 12581548](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12581548)、[Google Patents EP4344339A1](https://patents.google.com/patent/EP4344339A1/en)
- 参考（計測器ではないが WLAN 品質評価の日本企業特許紹介）: エフサステクノロジーズが「無線LANの通信品質の評価を効率的に行う技術」を自社特許として紹介している。MLO との関連は未確認 — [エフサステクノロジーズ 特許紹介](https://www.fsastech.com/ja-jp/company/intellectualproperty/patent/patent11.html)

### Inferences
- アドバンテスト（半導体 ATE）、横河（電力/光/プロセス計測）、菊水（電源/安全試験）は WLAN シグナリングテスタを主要製品としておらず、MLO 試験特許がない可能性は事業構成と整合する（推測）。日本勢で WLAN シグナリングテスタを持つのは実質アンリツのみとみられる。
- MLO テスタ特許は、もし存在するなら海外テスタベンダー（LitePoint、Rohde & Schwarz、Keysight、Spirent 等）側に多いと考えられるが、本担当範囲外かつ今回の検索では確認できていない。

### Gaps
- 横河、菊水、リーダー電子については検索結果自体が返らず、「ない」ことの積極的確認はできていない。
- J-PlatPat での IPC/FI（H04W 24/06、H04B 17/00 系）×「マルチリンク」×出願人の網羅検索は未実施。

---

## Q5. 明示的な MLO 特許が見つからない場合の、最も近い関連 WLAN テスタ特許と、製品（MT8862A 等）との対応

### Takeaway
アンリツの MLO 関連製品は MT8862A（+ MX886200A-003 WLAN 802.11be オプション）で、公式資料は同オプションで Multi-Link Operation を評価できるとしている。一方、これに直接対応づけられる MLO 特許は未確認で、製品に紐づく確認済み特許は US 12,526,710（6 GHz Non-PSC 接続）と、番号不明の「全データレート制御」特許技術にとどまる。

### Cited Findings

**製品側タイムライン（MT8862A の Wi-Fi 7 / MLO 関連）**
- 2019-12-23: MT8862A が IEEE 802.11ax の全データレートでの信号品質評価に対応（「アンリツの特許技術」によるデータレート制御） — [アンリツ ニュースリリース 2019-12-23](https://www.anritsu.com/ja-JP/test-measurement/news/news-releases/2019/2019-12-23-jp01)
- 2021-06-17: 802.11ax 6 GHz 帯（Wi-Fi 6E）のネットワークモード評価に対応 — [アンリツ ニュースリリース 2021-06-17](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2021/2021-06-17-jp01)
- 2023-10-25: 「業界初、WLAN測定器がネットワークモードで Wi-Fi 7 の信号品質評価に対応」。MT8862A に 802.11be オプションを追加。リリースは Wi-Fi 7 に「マルチリンク伝送」の技術が採用されていると注記（規格の説明であり、MLO 測定機能の詳細説明ではない） — [アンリツ ニュースリリース 2023-10-25](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2023/2023-10-25-jp01)、[PR TIMES](https://prtimes.jp/main/html/rd/p/000000049.000109169.html)
- 2023-10-27: Bluetest 社と 802.11be 機器の OTA 測定を実現。検索要約によれば 320 MHz 帯域幅対応と、2台構成での 2x2 MIMO に言及 — [アンリツ ニュースリリース 2023-10-27](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2023/2023-10-27-jp01)
- （日付未検証、2024年初頭とみられる）ASUS 社と Wi-Fi 7 スマートフォンの 320 MHz RF 性能を MT8862A ネットワークモードで検証 — [PR TIMES](https://prtimes.jp/main/html/rd/p/000000070.000109169.html)、[日本経済新聞](https://www.nikkei.com/article/DGXZRSP667559_W4A120C2000000/)
- （日付未検証）ETS-Lindgren 社と協業し 802.11be デバイスの無線試験に対応 — [日刊工業新聞 企業リリース](https://www.nikkan.co.jp/releases/view/170032)
- 2024-10-15: MT8862A が Wi-Fi 7 2x2 MIMO の RF 送受信特性評価に対応 — [アンリツ ニュースリリース 2024-10-15](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2024/2024-10-15-jp01)
- 2025年2〜3月: EMITE 社と Wi-Fi 7 2x2 MIMO 対応機器向け OTA テストソリューションを発表 — [日本経済新聞](https://www.nikkei.com/article/DGXZRSP687992_X00C25A3000000/)、[Electropages](https://www.electropages.com/2025/02/joint-solution-supports-mimo-ota-measurements-wi-fi-7)
- 2025-04-24: MVG 社のマルチプローブ OTA システムと MT8862A を組み合わせた Wi-Fi 7 OTA 測定ソリューション — [PR TIMES](https://prtimes.jp/main/html/rd/p/000000185.000109169.html)、[Microwave Journal](https://www.microwavejournal.com/articles/43804-mvg-and-anritsu-collaborate-to-support-ieee-80211be-wi-fi-7-ota-measurement-solution)
- 2025年3月（和文）/ 2025年9月（英文 No.33）: アンリツテクニカルに「IEEE 802.11be 320 MHz 帯域幅に対応した MT8862A オプション開発」掲載 — [アンリツテクニカル No.100](https://dl.cdn-anritsu.com/ja-jp/test-measurement/reffiles/About-Anritsu/R_D/Technical/100/100-12.pdf)、[Anritsu Technical Review No.33](https://dl.cdn-anritsu.com/en-en/about-anritsu/r-d/technical/e-33/33-09.pdf)
- 2026-10-14: MT8862A が Wi-Fi 8（IEEE 802.11bn）および Bluetooth Low Energy 対応機器の評価に1台で対応（MX886200A-004 WLAN 802.11bn オプション） — [アンリツ ニュースリリース 2026-10-14](https://www.anritsu.com/ja-jp/test-measurement/news/news-releases/2026/2026-10-14-jp01)、[Anritsu 11bn Leaflet](https://dl.cdn-anritsu.com/en-en/test-measurement/files/Brochures-Datasheets-Catalogs/Leaflet/mt8862a-11bn-leaflet-el1100.pdf)

**MLO 対応の製品記述**
- アンリツの 802.11be アプリケーションノートは、MT8862A に 11be オプション MX886200A-003 を入れると Multi-Link Operation、Multi-RU、プリアンブルパンクチャリング等が評価できると記載。必要構成は MX886200A（必須）、MX886200A-003（802.11be）、MT8862A-001（2.4/5 GHz、必須）、MT8862A-002（6 GHz） — [Anritsu Application Note mt8862a-11be-ef2100](https://dl.cdn-anritsu.com/en-en/test-measurement/files/Application-Notes/Application-Note/mt8862a-11be-ef2100.pdf)
- 和文 11be リーフレットは 11be の新技術としてマルチリンクオペレーション（MLO）を挙げ、MT8862A の対応可能項目として表示。320 MHz には MX886200A-031 と MT8862A-011（解析帯域 320 MHz 拡張ハード）が必要。対応帯域幅は 2.4 GHz 帯 20/40 MHz、5 GHz 帯 20/40/80/160 MHz、6 GHz 帯 20/40/80/160/320 MHz — [MT8862A 11be リーフレット](https://dl.cdn-anritsu.com/ja-jp/test-measurement/files/Brochures-Datasheets-Catalogs/Leaflet/mt8862a-11be-leaflet-jl2100.pdf)
- MT8862A は AP または STA をシミュレートし、IEEE 802.11a/b/g/n/ac/ax/be/bn のプロトコルメッセージングで DUT とネットワーク接続を確立する RF 送受信測定プラットフォーム — [アンリツ MT8862A 製品ページ](https://www.anritsu.com/ja-jp/test-measurement/products/mt8862a)
- 「MLO 専用オプション」や「MLO 対応を主題とする単独のニュースリリース」は 2025〜2026 年分を含め検索では見つからなかった（MLO は 802.11be オプション MX886200A-003 の機能の一部として記載されている） — [MT8862A Product Introduction](https://dl.cdn-anritsu.com/ja-jp/test-measurement/files/Product-Introductions/Product-Introduction/mt8862a-jl11200.pdf)

**特許 ↔ 製品の対応（確認できた範囲）**

| 特許 | 対応製品/機能 | MLO との関係 | 検証度 |
|---|---|---|---|
| US 12,526,710 "Measurement apparatus and non-PSC connection method therefor"（US出願 2023-11-22、登録 2025-12-23 または 2026-01-13） | MT8862A ネットワークモードの 6 GHz 帯（MT8862A-002）接続機能と整合 | 言及確認できず（単一リンクのチャネル切替） | 検索要約のみ |
| 番号不明「データレート制御」特許技術 | MT8862A ネットワークモードの全データレート RF 評価（11ac/ax、のち 11be） | 不明 | 特許番号未特定 |
| 特開2025-105094「測定装置および測定方法」 | 不明 | 不明 | 番号・名称・出願人のみ |

出典 — [USPTO 公報PDF US 12526710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12526710)、[アンリツ ニュースリリース 2019-12-23](https://www.anritsu.com/ja-JP/test-measurement/news/news-releases/2019/2019-12-23-jp01)、[IP Force 特開2025-105094](https://ipforce.jp/patent-jp-P_A1-2025-105094)

### Inferences
- 表の「対応製品/機能」列は、特許の内容と製品機能の一致からの推定であり、アンリツが公式に特許番号と製品を対応づけた資料は見つかっていない。
- アンリツは MLO を「802.11be オプションで評価可能な項目」として位置づけているが、公開資料からは複数リンク同時シグナリング（AP MLD を 2.4/5/6 GHz で同時エミュレート）なのか、MLO 接続状態での単一リンクずつの RF 測定なのかは判別できない。MT8862A は 2x2 MIMO を2台構成で実現する設計であることから、複数リンク同時測定も複数台構成になる可能性がある（推測）。
- MT8870A（製造ライン向けユニバーサルワイヤレステストセット、ノンシグナリング）については、MLO 関連の特許・発表とも今回の検索では情報が得られなかった。ノンシグナリング測定では MLO のリンク間プロトコル動作は試験対象外になりやすい（一般論）。

### Gaps
- MT8862A の MLO 対応が「いつのソフトウェアバージョン/発表で」追加されたかの正確な日付は特定できなかった（2023-10-25 の 11be オプション発表時点で含まれていたのか、後日の追加かは不明）。
- MLO 評価の具体的方式（リンク数、同時リンクの可否、EMLSR/STR/NSTR 対応状況、リンク別 PER 測定の有無）はアプリケーションノート本文を直接読めておらず未確認。
- MT8870A / MT8872A の MLO 対応状況は未調査（情報なし）。
- ASUS、ETS-Lindgren との協業リリースの正確な日付は未検証。

#### Gaps を埋めるための追加調査の推奨（全 Key Question 共通）

次の検索を一次DBで実行すれば、本ノートの未確定事項をほぼ解消できる（いずれも本セッションでは実行不可だった）。

1. **J-PlatPat 特許・実用新案検索**: 出願人/権利者 = `アンリツ`、全文 = `マルチリンク + MLD + MLO + EMLSR + "Multi-Link"`、公知日 2021-01-01 以降。
2. **Google Patents**: `assignee:"Anritsu" ("multi-link" OR "MLD" OR "EMLSR" OR "802.11be") after:priority:20210101`。
3. **発明者検索**: `Shusaku Yamashita`、`Toru Yamasaki`、`Masahiro Arayama`、`Akihito Yoshito`（US 12,526,710 の発明者として検索要約に出た英字表記。漢字表記は未確認）で WLAN テスタ関連出願を列挙。
4. **番号直接照会**: 特開2025-105094、特開2023-141912、US 12,526,710（ファミリーと正確な登録日）、US 12,253,610。
5. **比較対象**: 同じ検索式で LitePoint、Rohde & Schwarz、Keysight を出願人として実行（海外テスタベンダーの MLO 試験特許との比較用）。
