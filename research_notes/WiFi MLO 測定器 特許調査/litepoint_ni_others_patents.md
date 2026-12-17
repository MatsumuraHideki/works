# Wi-Fi 7 MLO 測定器・試験方法の特許調査（Anritsu / Keysight / R&S 以外：LitePoint・NI・Spirent・VIAVI・Candela・中国/台湾ベンダー・試験所・チップ/機器メーカー）

> **調査条件と重大な制約（必読）**
> - 調査日：2026-12-17。使用ツールは WebSearch（約45クエリ、英・中・繁体字）と WebFetch。
> - **WebFetch は `patents.google.com` と `patents.justia.com` の両方で名前解決エラー（セッションのネットワーク許可リスト外）となり、特許データベースの原典ページを直接開けなかった。** そのため以下の特許番号は「検索エンジンが返した原典ページ（USPTO PDF、Justia、龍図騰 lotut、新浪財経、搜狐）の要約・スニペット」で確認したものに限る。全文・クレーム・法的状態の一次確認はできていない。
> - Google Patents / Espacenet / Patentscope / CNIPA の**出願人フィルタ付き全文検索は実行できていない**。したがって「見つからなかった」は「存在しない」を意味しない。特に CN 出願の網羅性は低い。
> - 番号を推測・創作したものは一切ない。確認度は各レコードに【確認済(スニペット)】【一部確認】【未確認】で明記した。
> - 追加調査には `patents.google.com`、`patents.justia.com`（可能なら `worldwide.espacenet.com`、`patentscope.wipo.int`、`pss-system.cnipa.gov.cn`）をセッションのネットワーク設定で許可する必要がある。

---

## Q1. LitePoint / NI / Spirent など試験機ベンダーの特許で、試験の文脈で MLO を明示するものはどれか

### Takeaway
今回の検索では、LitePoint・NI(Emerson)・Spirent(octoScope)・VIAVI・Candela のいずれについても「マルチリンク(MLO/MLD/EMLSR)を明示した試験特許」は**1件も確認できなかった**（見つかったのは MLO 以前の複数無線同時試験・MIMO 試験の先行特許と、製品側の MLO 対応発表のみ）。MLO を明示した試験・計測系の特許として確認できたのは、試験機専業ではない Cisco（スニファ）と HPE（パケットキャプチャ）の米国特許 2 件である。

### Cited Findings

#### LitePoint (Teradyne) — MLO 明示特許は未発見、関連する先行特許のみ
- 検索では LitePoint 名義で「multi-link」を明示する試験特許はヒットせず、返ってきたのは非リンク試験・複数 DUT 並列試験などの従来特許群だった（複数クエリで同じ結果）。【未発見】 — [Justia: LitePoint 譲受人ページ（検索結果として提示、直接取得は不可）](https://patents.justia.com/assignee/litepoint-corporation)
- **US 8,879,659 B1**「System and method for testing multiple data packet signal transceivers」— LitePoint。2013年出願・2014年登録（検索要約による）。DUT の全送信機・全受信機を同時動作させて試験する方式。MLO への言及なし（MLO 以前）。複数無線の同時試験という点で MLO 製造試験の技術的前身。【確認済(スニペット)／MLO非明示】 — [Google Patents US8879659](https://patents.google.com/patent/US8879659)
- **WO 2017/099892 A1**「Method for testing a radio frequency (RF) data packet signal transceiver with multiple transmitters and receivers capable of concurrent operations」— LitePoint。同時動作可能な複数 TX/RX を持つ DUT の試験方法。MLO 非明示。【確認済(スニペット)／MLO非明示】 — [Google Patents WO2017099892A1](https://patents.google.com/patent/WO2017099892A1/en)
- **US 9,015,538 B2 / US 2015/0067417 A1**「Method for testing data packet signal transceivers with multiple radio access technologies using interleaved device setup and testing」— LitePoint。複数 RAT を持つ DUT でセットアップと試験をインターリーブして試験時間を短縮。MLO 非明示。【確認済(スニペット)／MLO非明示】 — [Google Patents US9015538](https://patents.google.com/patent/US9015538) / [US20150067417](https://patents.google.com/patent/US20150067417)
- **US 8,842,552 B2**「Method of facilitating testing of multiple time-division-duplex (TDD) data packet signal transceivers」— LitePoint。複数 TDD DUT の同時試験でテスタ–DUT 同期ずれを回避。MLO 非明示。【確認済(スニペット)】 — [Google Patents US8842552B2](https://patents.google.com/patent/US8842552B2/en)
- **US 12,362,867 B2** — LitePoint。2021年出願、2025-07-15 登録（検索要約による）。テスタによる time-switched MIMO データパケット信号解析。MLO への言及は確認できず（全文未確認）。【未確認：この番号は LitePoint 特許を検索した際の要約文にのみ現れ、単独の原典ページ URL を取得できていない。下記リンクは同じ検索で返った LitePoint 特許ページであり、本件の出典ではない】 — [同検索で返った LitePoint 特許ページ（参考）](https://patents.google.com/patent/US8879659)
- **US 2020/0358538 A1**「System and Method For Testing A Wireless Data Packet Signal Transceiver」— LitePoint。AP（試験環境ではテスタ）が STA（DUT）にトリガフレームを供給する 802.11ax 系トリガベース試験。マルチリンクへの言及なし。【確認済(スニペット)／MLO非明示】 — [FreePatentsOnline y2020/0358538](https://www.freepatentsonline.com/y2020/0358538.html)
- **US 11,855,707**「System and method for measuring path loss of a conductive radio frequency (RF) test signal path」— LitePoint、2023-12-26 登録。経路損失測定で MLO とは無関係。【確認済(スニペット)／無関係】 — [Justia 11855707](https://patents.justia.com/patent/11855707)
- 製品面：LitePoint は IQxel-MX（Wi-Fi 7 / 802.11be 用テストシステム）を 2021年9月に発表し、発表時点から「multi-link/multi-channel (MLO) と共存試験を外付け部品なしで支えるアーキテクチャ」を訴求している。 — [LitePoint プレスリリース](https://litepoint.com/?p=10754)、[RCR Wireless 2021-09-17](https://www.rcrwireless.com/20210917/network-infrastructure/wi-fi/litepoint-launches-wi-fi-7-test-system)、[Microwave Journal](https://microwavejournal.com/articles/36760-litepoint-announces-iqxel-mx-test-system-for-wi-fi-7)、[IQxel-MX ブローシャ 2021-08](https://www.litepoint.com/wp-content/uploads/2021/08/IQxel-MX-Brochure-081721-web.pdf)
- Broadcom は Wi-Fi 7 チップ搭載 AP の検証に IQxel-MX を採用（複数リンク・複数バンドでの信号品質と動作の検証に最適化と説明）。 — [Microwaves & RF](https://www.mwrf.com/technologies/test-measurement/article/21242811/microwaves-rf-broadcom-taps-litepoint-for-verification-of-new-wifi-7-chipsets)、[LitePoint](https://litepoint.com/?p=11578)
- NETGEAR も次世代 Wi-Fi 7 製品の性能確保に LitePoint を選定。 — [Teradyne IR](https://investors.teradyne.com/news/netgear-selects-litepoint-to-ensure-performance-of-next-generation-wi-fi-7-products/8d402f78-8482-404f-911a-c7889fc47ea8)
- 2025年版 IQxel-MX ブローシャは Wi-Fi 7 機能（MLO 含む）に加え 802.11bn（Wi-Fi 8）対応に言及。 — [IQxel-MX ブローシャ 2025-05](https://www.litepoint.com/wp-content/uploads/2023/04/IQxel-MX-Brochure-051625.pdf)
- IQxel-MW 7G の資料は 6 GHz 規制対応・Wi-Fi 6 OFDMA・セルラー共存が中心で、MLO への言及は検索では確認できなかった（検索要約による）。 — [LitePoint IQxel-MX 製品ページ（比較対象）](https://www.litepoint.com/?p=10604)
- IQfact+ は LitePoint テスタと DUT の双方を制御して試験を同期させるソフトとして説明されている（MLO 特許との紐づけは未確認）。 — [IQxel-M 8port ブローシャ](https://www.litepoint.com/wp-content/uploads/2018/12/IQxel-M-8port-Brochure-030117.pdf)

#### National Instruments / NI (Emerson)
- NI 名義の MLO 試験特許は検索で発見できず。【未発見】
- NI は Wi-Fi 7 の試験課題に関する解説で、RFmx WLAN ソフトが 802.11be の信号生成・解析をカバーすること、Wi-Fi 7 が MLO を追加することを述べているが、WLAN Test Toolkit / PXIe-5842 VST の「MLO 対応」を名指しした発表は確認できなかった。 — [NI Perspectives: Wi-Fi 7](https://ni.com/en/perspectives/wi-fi-7-increased-speed-and-data-rates-mean-more-test-challenges.html)

#### Spirent（octoScope）/ Keysight / VIAVI — 所有関係
- Spirent 名義・octoScope 名義の MLO 試験特許は検索で発見できず。【未発見】
- Spirent は 2023年10月16日に OCTOBOX の Wi-Fi 7（802.11be）試験対応を発表（既存顧客向けアップグレード、マルチロケーション/マルチチャネル/マルチバンドのスニッフィング等）。SCTE Cable-Tec Expo 2023 で初公開。 — [BusinessWire 2023-10-16](https://www.businesswire.com/news/home/20231016625948/en)、[Microwave Journal](https://www.microwavejournal.com/articles/40973-spirents-industry-leading-octobox-solution-adds-comprehensive-support-for-wi-fi-7-testing)、[everything RF](https://www.everythingrf.com/news/details/17309-spirent-adds-comprehensive-support-for-wi-fi-7-testing-to-its-fully-automated-octobox-solution)
- Spirent は「Octobox Wi-Fi 7 Demonstration: Multi-Link Operation (MLO) and Puncturing」というデモ動画を公開し、従来のテストベッドでは MLO 機能に必要な能力・可視性を提供できないと主張。 — [Spirent 動画](https://www.spirent.com/assets/video-octobox-wi-fi-7-demonstration-multi-link-operation-mlo-and-puncturing)、[Spirent ブログ](https://www.spirent.com/blogs/putting-advanced-wi-fi-7-features-to-the-test)
- **現在の所有関係**：Keysight は 2025年10月15日に Spirent Communications plc の買収を完了（対価約15.6億ドル、Spirent は Keysight の Communications Solutions Group に編入）。 — [Keysight FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1601046/000160104625000127/keys-20251031.htm)、[BusinessWire 2025-10-15](https://www.businesswire.com/news/home/20251015993071/en/Keysight-Technologies-Completes-Acquisition-of-Spirent-Communications-PLC)
- 米司法省の同意判決により、Spirent の高速イーサネット・ネットワークセキュリティ・RF チャネルエミュレーション事業は分離が条件とされ、VIAVI が現金約4.25億ドルで取得を完了（Keysight 側は分離完了日を 2025年10月16日と案内）。 — [米司法省](https://www.justice.gov/opa/pr/justice-department-requires-keysight-divest-assets-proceed-spirent-acquisition)、[VIAVI クロージング発表(Nasdaq)](https://www.nasdaq.com/press-release/viavi-closes-acquisition-spirent-communications-plcs-high-speed-ethernet-network)、[RCR Wireless](https://www.rcrwireless.com/20250304/test-and-measurement/viavi-solutions)
- Keysight のホワイトペーパー「Navigating Wi-Fi 7」は Octobox テストベッドと MLO（アーキテクチャ、MLD 種別、チャネルアクセス）を扱っており、Octobox(Wi-Fi 試験)は VIAVI ではなく Keysight 側に残っていることを示す。 — [Keysight "Navigating Wi-Fi 7"](https://www.keysight.com/content/dam/keysight/en/doc/gate/white-papers/Navigating-Wi-Fi-7.pdf)

#### VIAVI
- VIAVI 名義の MLO 試験特許は検索で発見できず。【未発見】（VIAVI が取得したのは上記の高速イーサネット/セキュリティ/チャネルエミュレーション事業で、Wi-Fi テストベッドではない。 — [Nasdaq](https://www.nasdaq.com/press-release/viavi-closes-acquisition-spirent-communications-plcs-high-speed-ethernet-network)）

#### Candela Technologies (LANforge)
- Candela 名義の MLO 試験特許は検索で発見できず。【未発見】
- Candela の Wi-Fi 7 ページは「WiFi 7 Multi-Link Operation (MLO) Feature」試験ケース、マルチバンドスループット、16 ステーション容量試験などを掲げ、LANforge WiFi 7 テストシステムは 2023年12月までに提供予定と記載（古い記載のままで現況未確認）。 — [Candela Wi-Fi 7](https://candelatech.com/wifi_7.php)

#### 試験機専業ではないが MLO を明示した試験・計測系特許（米国）
- **US 12,647,807**「Wireless traffic sniffing for multi-link operation」（MLO 向け無線トラフィックのスニッフィング）— 譲受人：Cisco Technology, Inc.（Justia 発明者ページの検索要約による）。出願 2024-03-04、登録 2026-06-02（同要約による）。発明者は要約によって Sanjay Kishore Katabathuni / Brian Hart、あるいは Binita Gupta / Jerome Henry / Brian Hart と揺れがある。**課題**：Wi-Fi 7 MLO では同一クライアント/AP がリンクごとに異なる MAC アドレスを使うため、アソシエーションがキャプチャ区間外で行われるとスニファで取得したフレームを同一デバイスに関連付けられない。**解決**：無線スニッフィング装置が第1リンク・第2リンクのフレームを受信し、各リンクの MAC アドレスを MLD MAC アドレスにマッピングし、そのマッピングとフレームのコピーをトラフィック解析ツールに渡す。【タイトル・技術内容は確認済(USPTO PDF スニペット)／書誌は一部確認・要再確認】 — [USPTO PDF 12647807](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12647807)、[Justia: Brian Hart](https://patents.justia.com/inventor/brian-hart)
  - 注意：別の検索要約では同番号 12647807 が Huawei（発明者 Yuchen Guo, Ming Gan、2024-05-08 出願、2026-08-04 登録）として表示されており、Justia 審査官ページ側の誤インデックスの可能性がある。また同タイトルの別出願（2026-02-19 出願、2026-06-25 公開、Gupta/Henry/Hart）が存在する旨の要約もあり、継続出願の可能性がある。 — [Justia: 審査官 Mohammad S Anwar](https://patents.justia.com/examiner/mohammad-s-anwar)、[Justia: Brian Hart](https://patents.justia.com/inventor/brian-hart)
- **US 12,598,664**「Packet capture for multi-link device」（MLD 向けパケットキャプチャ）— 譲受人：Hewlett Packard Enterprise Development LP。発明者 Qiang Zhou, Berend Dunsbergen, Xuguang Jia（別表示では Yongchang Guo, Xuguang Jia, Qiang Zhou）。出願 2023-04-27（または 04-28）、登録 2026年4月（要約では 2026-04-28）。**課題**：従来のパケットキャプチャはリンク単位で、特定 MLD の通信を複数リンクにまたがって追えない。**解決**：モニタ AP が MLD の MAC アドレスを受け取り、その MLD のリンク群を特定して全リンクでパケットを捕捉し、キャプチャのヘッドルーム領域に MLD MAC アドレスを挿入する（リンクではなく MLD を単位とするキャプチャ）。【タイトル・技術内容は確認済(USPTO PDF スニペット)／出願日・登録日は要再確認】 — [USPTO PDF 12598664](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12598664)、[Justia: Qiang Zhou](https://patents.justia.com/inventor/qiang-zhou)
- （参考・MLO 非明示）**US 10,797,975**「Apparatus, system and method of a wireless communication multi-stream sniffer」— 検索結果に現れたマルチストリーム・スニファ特許。MLO 以前の技術で、譲受人は未確認。【タイトルのみ確認】 — [USPTO PDF 10797975](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10797975)

### Inferences
- LitePoint は 2021年9月という最も早い時期に MLO 対応ハードウェア（IQxel-MX）を出しているが、特許面では「複数無線の同時動作試験」「複数 RAT のインターリーブ試験」など 2013〜2017年の汎用特許群で MLO 製造試験の基本動作を既にカバーしている可能性があり、MLO を名指しした新規出願は少ない（または検索エンジンに露出していない）と推測される。
- 米国特許番号の発番ペース（2025-09-02 に 12,408,222、2025-10-21 に 12,451,995）から外挿すると、12,647,807 の登録日 2026-06-02 は整合的だが、12,598,664 の登録日は 2026-04-07 前後のほうが整合的で、要約の「2026-04-28」は誤りの可能性がある（推定であり要確認）。 — 根拠となる番号と日付：[USPTO OG US12408222](https://patentsgazette.uspto.gov/week35/OG/html/1538-1/US12408222-20250902.html)、[USPTO OG US12451995](https://patentsgazette.uspto.gov/week42/OG/html/1539-3/US12451995-20251021.html)
- MLO を明示した「試験・計測」特許は、信号発生/解析（PHY 試験機）側よりも、プロトコル解析（スニファ/パケットキャプチャ）側、つまりネットワーク機器ベンダー（Cisco、HPE）から先に登録に至っている。

### Gaps
- LitePoint / Teradyne、NI / Emerson、Spirent / octoScope、VIAVI、Candela の譲受人別リストを Justia・Google Patents で直接確認できなかった（ホストがネットワーク許可リスト外）。「MLO を明示する特許は無い」とは断定できない。
- US 12,647,807 の正確な発明者・出願日・対応する公開番号（US 2025/xxxxxxx）と、US 12,598,664 の正確な登録日は未確定。
- US 12,362,867 B2（LitePoint）の単独ページ、正式タイトル、MLO への言及有無は未確認。
- octoScope を Spirent が買収した時期（2021年と記憶しているが今回の検索では出典を取得していない）は未確認。
- NI WLAN Test Toolkit / RFmx WLAN の MLO 対応時期、LitePoint IQxel-MW 7G・IQfact+ の MLO 対応時期は出典を得られなかった。

---

## Q2. 中国特許（CN）で MLO の試験システム・試験方法を扱うものはどれか

### Takeaway
中国語キーワード（多链路 测试方法／MLO 测试系统／多链路设备 测试／EMLSR 测试 ほか）で確認できた MLO 明示の試験特許は、型式認証（SRRC）試験所である**国家无线电监测中心检测中心の CN118764112A の 1 件のみ**で、Wi-Fi 7 試験の周辺出願が 2 件見つかった。極致匯儀・星河亮点・中電科思儀・大唐聯儀・信而泰・創遠信科・CAICT/泰爾の MLO 試験特許は 1 件も確認できていない（検索手段の制約による可能性が高い）。

### Cited Findings

#### 国家无线电监测中心检测中心（SRTC、SRRC 型式認証の試験機関）
- **CN118764112A**「一种基于802.11be的无线设备的MLO特性的测试方法和系统」（802.11be 準拠無線機器の MLO 特性の試験方法およびシステム）— 出願人：国家无线电监测中心检测中心。出願日 2024-07-11、公開日 2024-10-11。法的状態：公開（A 公報）、登録の有無は未確認。**課題**：MLO 機器の「複数リンク同時動作（并发）能力」「同時動作時の動作周波数範囲」「範囲上下限での最大 EIRP」を簡便に試験する方法がない。**解決**：被試験機器と対向（配对）機器の間でデータ接続を確立し、被試験機器の送信信号をスペクトル解析して周波数別信号強度の時間変化図を得て、動作周波数と多リンク同時動作能力を判定。次に MLO 試験要求が定める標準周波数範囲の上限・下限で、1 回の周波数掃引により最大等価等方輻射電力（EIRP）を測定し、MLO 特性要求への適合を判定する。スペクトル解析用と電力測定用の 2 台の測定器は同一でも別でもよい。【確認済(スニペット)】 — [龍図騰 lotut 特許ページ](https://patent.lotut.com/patent/6710ccd95dbd82bbf8771bf0.html)
- 背景となる規制：国家无线电办公室は 802.11be 機器の型式認証要件として、既存要件に加え「MLO 特性」「MRU スペクトルマスク」「EVM」の 3 試験項目を追加。MLO 試験は、被試験機器を多リンク動作モードに設定し、対向機器とデータリンクを確立し、リアルタイムスペクトル解析能力を持つ測定器で送信周波数帯と帯域外電力を確認する手順。 — [湖南省工信庁掲載の通知 (2023-12-21)](https://gxt.hunan.gov.cn/gxt/wxd_ycl/w_bszn_ycl/zcfg_ycl/202312/t20231221_32531702.html)、[通知付属文書 PDF](https://www.hqdoc.com/storage/file/20240730/a8d9f44e621cf35599a5afa8b64e8ad4.pdf)、[意見募集稿 (SRRC, 2023-06-01)](https://www.srrc.org.cn/kindeditor/attached/file/20230601/20230601171221_0140.pdf)、[NTEK 解説](https://www.ntek.org.cn/zixun/13-2857.html)

#### 灿芯技术（正式社名は未確認）— Wi-Fi 7 多バンド同時試験（MLO 明示は未確認）
- **CN118984204A**（WiFi7 多频段测试に関する特許、正式名称未確認）— 2024年10月出願と報道。**内容（報道ベース）**：あらかじめ設定した空間損失マッピング関係に基づいて各試験周波数帯の減衰補償パラメータを決定し、総合減衰マトリクスにより複数周波数帯を同時に性能試験することで試験効率向上とコスト低減を図る。MLO／多链路を明示しているかは未確認（「多频段」同時試験で MLO 試験に近接）。【一部確認：番号と概要は搜狐記事の検索要約のみ。出願人正式名・タイトル・公開日は未確認】 — [搜狐: 灿芯技术推出WiFi7多频段测试专利](https://news.sohu.com/a/829328949_121798711)

#### 中检南方测试 — Wi-Fi 7 RF 試験装置（実用新案、MLO 非明示）
- **CN223786066U**「一种WiFi7射频测试装置」— 出願番号 CN202520035683.8、授権公告日 2026-01-09（実用新案・登録）。信号発生器、拡周波（扩频）モジュール、試験器、監視装置から成り、拡周波モジュールで試験信号周波数を引き上げて Wi-Fi 7 の RF 試験要求を満たす。MLO への言及は確認できず。【確認済(スニペット)／MLO非明示】 — [新浪財経 2026-01-10](https://finance.sina.com.cn/stock/aigc/zl/2026-01-10/doc-inhfurht2125919.shtml)

#### 検索に現れたが MLO 試験特許ではないもの（除外理由付き）
- CN116471707B / CN118139210A — 電子機器がルータの MLO 接続状況をホワイトリスト条件として使用 Wi-Fi プロトコル（Wi-Fi 8/7/6 等）を選ぶ技術。試験装置・試験方法ではない。出願人未確認。 — [CN116471707B PDF](https://patentimages.storage.googleapis.com/d1/d9/60/34b0cb7f2f7088/CN116471707B.pdf)、[CN118139210A PDF](https://patentimages.storage.googleapis.com/c7/d0/8a/f677a7ba6971c7/CN118139210A.pdf)
- CN121056914A「一种多用户设备及其测试方法」— 中興通訊（ZTE）、2024年5月出願。GPU で無線チャネルを形成する多ユーザ機器試験で、MLO 専用試験ではない。 — [新浪財経頭条](https://cj.sina.com.cn/articles/view/8412037625/1f56581f902001qap8)
- CN115665792B — Wi-Fi 多ユーザ（OFDMA / MU-MIMO）無線通信性能試験方法。MLO ではない。出願人未確認。 — [CN115665792B PDF](https://patentimages.storage.googleapis.com/55/5e/fd/78d27c3e1818dc/CN115665792B.pdf)
- CN115278756A — MESH ネットワークのローミング性能試験システム（複数のシールドボックスと可変減衰器で構成）。構成は MLO RvR 試験に近いが MLO は対象外。 — [CN115278756A PDF](https://patentimages.storage.googleapis.com/d8/78/ab/98631b4446872e/CN115278756A.pdf)
- CN107426760A「一种无线路由器双频合一测试方法及系统」— 可変減衰器で端末位置変化を模擬し、トラフィック発生器で負荷を与えてバンド切替を誘発する試験（Wi-Fi 7 以前、バンドステアリング試験）。MLO リンク切替試験の構成上の先行例。 — [Google Patents CN107426760A](https://patents.google.com/patent/CN107426760A/zh)
- CN113315588B「Wifi模组的测试方法、测试装置、存储介质和系统」、CN107222882A「一种并行测试wifi模块的方法」— 汎用 Wi-Fi モジュール試験で MLO 非対象。 — [CN113315588B](https://patents.google.com/patent/CN113315588B/zh)、[CN107222882A](https://patents.google.com/patent/CN107222882A/zh)

#### 中国の試験機ベンダー・試験所・キャリアの製品/能力（特許ではない）
- 中国電信研究院は「翼矩 Wi-Fi 7 終端測試系統」を業界初として発表し、単一ユーザ MLO（2.4+5+6 GHz）最大 OTA スループット 14.7 Gbps、4 ユーザ MLO（2.4+5 GHz）6 Gbps を公表。 — [通信世界網 cww.net.cn](https://www.cww.net.cn/article?id=583428)
- CAICT 系の CTTL（泰爾系試験所）は Wi-Fi 7 の規制試験能力を公表している。 — [CAICT GMA: CTTL Wi-Fi 7 Regulatory Testing Capability](https://gma.caict.ac.cn/en/plat/cttl-t/the-wifi7-testing-capability-of-cttl)
- 深圳市中承科技（zhoncent）は WiFi7 綜測儀で各リンクのスループット・遅延・パケット損失を監視し負荷分散アルゴリズムを評価できるとし、「多リンク対応を謳いながら実際は 1 リンクずつ切り替えて測っているだけの測定器がある」と指摘している（ベンダーの宣伝記事）。 — [中承科技 記事1](https://www.zhoncent.com/shichanghuodong/14-539.html)、[中承科技 記事2](https://www.zhoncent.com/shichanghuodong/14-678.html)
- 中電科思儀（Ceyear）についてはミリ波可変減衰器の特許取得報道が検索に現れたのみで、MLO との関連は確認できず。 — [鳳凰網財経](https://finance.ifeng.com/c/8wgAdkDGloU)

### Inferences
- 確認できた唯一の MLO 明示 CN 出願が SRRC 試験機関のものであり、出願日（2024-07）が 802.11be 型式認証要件の発効（2023年末）の約半年後であることから、中国では**規制適合試験（MLO 同時送信の周波数範囲・EIRP 確認）**が MLO 試験特許の初期の動機になっていると読める。
- 灿芯技术や中检南方のように、試験機専業大手ではない企業・第三者試験所が Wi-Fi 7 試験の周辺（多バンド同時試験の減衰補償、RF 試験治具）で出願しており、CN の MLO/Wi-Fi 7 試験出願は裾野が広い可能性が高い。新浪財経/搜狐/金融界の「〇〇申请…专利」自動配信記事が発見経路として有効だった。

### Gaps
- 極致匯儀（iTest）、星河亮点（StarPoint）、中電科思儀（Ceyear）、大唐聯儀、信而泰（Xinertel）、創遠信科（Transcom）、CAICT/泰爾実験室の MLO 試験特許は 1 件も確認できず。CNIPA・Google Patents での出願人×キーワード検索（多链路/MLO/EMLSR × 测试、IPC H04B 17/00・H04W 24/06・H04L 43/50）が未実施。
- CN118764112A の登録可否・審査状況、CN118984204A の正式タイトル/出願人正式名/MLO 言及の有無は未確認。
- 「EMLSR 测试」「链路切换时延 测试」を主題とする CN 特許は発見できなかった（ヒットはすべて EMLSR プロトコル特許）。
- 各中国ベンダー（iTest WT シリーズ、StarPoint、Ceyear 等）の MLO 対応製品発表時期は出典を得られなかった。

---

## Q3. 繰り返し現れる技術テーマは何か

### Takeaway
確認できた特許・製品資料・規制文書からは、(1) 複数リンクにまたがるパケットキャプチャ/スニッフィングでの MLD アドレス関連付け、(2) 規制適合のための多リンク同時送信のスペクトル/EIRP 測定、(3) 多バンド同時試験の減衰補償・減衰器/シールドボックス構成、(4) 複数無線の同時（並列）製造試験、の 4 テーマが浮かぶ。リンク切替遅延（EMLSR 遷移）測定やマルチリンク・トラフィックジェネレータを主題とする特許は確認できなかった。

### Cited Findings
- **テーマ1：リンク横断のキャプチャ/解析** — Cisco US 12,647,807 はリンク別 MAC を MLD MAC にマッピングして解析ツールへ渡す。 — [USPTO PDF 12647807](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12647807)。HPE US 12,598,664 はモニタ AP が MLD 単位で全リンクを捕捉しヘッドルームに MLD MAC を挿入。 — [USPTO PDF 12598664](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12598664)。製品側でも Spirent OCTOBOX が「マルチロケーション・マルチチャネル・マルチバンドのスニッフィング」を Wi-Fi 7 対応の柱にしている。 — [Microwave Journal](https://www.microwavejournal.com/articles/40973-spirents-industry-leading-octobox-solution-adds-comprehensive-support-for-wi-fi-7-testing)
- **テーマ2：規制適合（多リンク同時送信の周波数・電力）** — CN118764112A はスペクトルの時間変化図で多リンク同時動作を判定し、帯域端の EIRP を 1 回の掃引で測る。 — [lotut](https://patent.lotut.com/patent/6710ccd95dbd82bbf8771bf0.html)。中国の型式認証要件自体が「多バンド同時動作状態での動作周波数範囲と帯域外発射電力」の確認を求める。 — [湖南省工信庁](https://gxt.hunan.gov.cn/gxt/wxd_ycl/w_bszn_ycl/zcfg_ycl/202312/t20231221_32531702.html)
- **テーマ3：多バンド同時の性能試験と減衰補償・減衰器/シールド構成** — CN118984204A（報道）は空間損失マッピングから各バンドの減衰補償パラメータを決め、総合減衰マトリクスで多バンドを同時試験。 — [搜狐](https://news.sohu.com/a/829328949_121798711)。構成上の先行例として、可変減衰器＋トラフィック発生器でバンド切替を誘発する CN107426760A、シールドボックス＋可変減衰器の CN115278756A がある。 — [CN107426760A](https://patents.google.com/patent/CN107426760A/zh)、[CN115278756A](https://patentimages.storage.googleapis.com/d8/78/ab/98631b4446872e/CN115278756A.pdf)
- **テーマ4：複数無線の同時（並列）製造試験** — LitePoint の US 8,879,659 B1（全 TX/RX 同時動作）、WO 2017/099892 A1（同時動作可能な複数 TX/RX）、US 9,015,538 B2（複数 RAT のインターリーブ）が該当するが、いずれも MLO 以前で MLO を明示しない。 — [US8879659](https://patents.google.com/patent/US8879659)、[WO2017099892A1](https://patents.google.com/patent/WO2017099892A1/en)、[US9015538](https://patents.google.com/patent/US9015538)。LitePoint は IQxel-MX を「外付け部品なしで MLO と共存試験を支えるアーキテクチャ」と説明。 — [Microwave Journal](https://microwavejournal.com/articles/36760-litepoint-announces-iqxel-mx-test-system-for-wi-fi-7)
- **テーマ5（特許未確認・実務のみ）：EMLSR リンク切替と干渉注入** — Allion（百佳泰）は干渉信号を加えて eMLSR の切替を誘発し、スループットと遅延の変化、各社 AP の挙動を比較する試験サービスを紹介（特許ではなく技術記事）。 — [Allion 技術記事](https://www.allion.com.tw/tech_netc_wifi_multi_link_operation_emlsr/)
- **テーマ6（特許未確認・実務のみ）：MLO トラフィック試験ツール** — Excentis ByteBlower が Wi-Fi 7 MLO 試験（Linux/Android 端末からのチップセットレベル統計、リンク別 RSSI グラフ）を追加、QA Cafe CDRouter が MLO の立ち上げ・接続性・再アソシエーション・単一リンクへのフォールバックの試験ケースを提供、Candela が MLO 機能試験ケースを掲載。 — [Excentis](https://www.excentis.com/insights/byteblower-release-testing-wi-fi-7-mlo)、[QA Cafe CDRouter](https://support.qacafe.com/cdrouter/knowledge-base/wifi-7-multi-link-operation-with-cdrouter/)、[Candela](https://candelatech.com/wifi_7.php)
- 測定器要件として、MLO 試験では 2 つ以上の RF 信号を同時に解析する必要があり、多チャネル能力と各チャネルの基準クロック共有（位相・タイミング同期）が要るとする解説がある。 — [aminext ブログ](https://www.aminext.blog/en/post/wifi-7-80211be-rf-testing-evm-1)

### Inferences
- 特許化が先行しているのは「MAC アドレスがリンクごとに異なる」という MLO 固有の解析上の問題（テーマ1）と、国別規制が直接要求する測定（テーマ2）で、いずれも課題が明確に MLO 固有である。一方、製造試験（テーマ4）は既存の複数無線同時試験特許の延長で足り、MLO 名義の新規出願の必要性が相対的に低いと考えられる。
- リンク切替遅延測定・マルチリンクトラフィック生成は、実務では試験サービス/ソフトウェア機能として提供されているが、今回確認できた範囲では特許としては現れていない。未公開出願（出願から18か月未満）や検索漏れの可能性がある。

### Gaps
- EMLSR/EMLMR 遷移遅延の測定、STR/NSTR 判定試験、MLO RvR（Rate vs Range）試験、マルチリンク・トラフィックジェネレータを主題とする特許は、どの出願人についても確認できなかった。
- Allion・Sporton（台湾）の特許、TW（台湾）公開公報は 1 件も確認できず（繁体字キーワード検索でヒットなし）。

---

## Q4. 各出願人の活動度（関連出願件数）と、どの法域が優勢か

### Takeaway
今回確認できた MLO 明示の試験・計測系特許は合計 3 件（US 2 件：Cisco・HPE、CN 1 件：国家无线电监测中心检测中心）で、周辺 2 件（CN：灿芯技术、中检南方）を加えても 5 件にとどまり、指定された試験機ベンダー各社の確認件数はすべて 0 件だった。この件数は検索手段の制約を強く反映しており、活動度の定量比較には使えない。

### Cited Findings
- 確認件数（MLO 明示・試験/計測）：Cisco 1 件（US 12,647,807、ほか同タイトルの後続出願 1 件の存在を示唆する要約あり） — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12647807)、[Justia: Brian Hart](https://patents.justia.com/inventor/brian-hart)
- HPE 1 件（US 12,598,664） — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12598664)、[Justia: Qiang Zhou](https://patents.justia.com/inventor/qiang-zhou)
- 国家无线电监测中心检测中心 1 件（CN118764112A） — [lotut](https://patent.lotut.com/patent/6710ccd95dbd82bbf8771bf0.html)
- 周辺（Wi-Fi 7 試験、MLO 明示未確認）：灿芯技术 1 件（CN118984204A） — [搜狐](https://news.sohu.com/a/829328949_121798711)；中检南方测试 1 件（CN223786066U、実用新案） — [新浪財経](https://finance.sina.com.cn/stock/aigc/zl/2026-01-10/doc-inhfurht2125919.shtml)
- LitePoint：MLO 明示 0 件確認（MLO 以前の関連先行特許は少なくとも US 8,879,659 B1、WO 2017/099892 A1、US 9,015,538 B2、US 8,842,552 B2 の 4 件を確認）。 — [US8879659](https://patents.google.com/patent/US8879659)、[WO2017099892A1](https://patents.google.com/patent/WO2017099892A1/en)、[US9015538](https://patents.google.com/patent/US9015538)、[US8842552B2](https://patents.google.com/patent/US8842552B2/en)
- チップ/機器メーカー（Qualcomm、MediaTek、Broadcom、Intel、Huawei、TP-Link、ZTE、Realtek、Samsung、Apple）：検索でヒットしたのはすべて MLO プロトコル特許（例：Huawei CN119967628A、CN119497117A、Qualcomm CN115191144B、MediaTek 系とみられる US 2024/0373493 A1 の EMLSR/EMLMR モード切替管理）で、MLD の試験・測定・校正を主題とするものは確認できなかった。 — [搜狐（Huawei）](https://www.sohu.com/a/862389000_122004016)、[搜狐（Qualcomm）](https://www.sohu.com/a/844003733_121798711)、[US20240373493A1](https://patents.google.com/patent/US20240373493A1/en)
- InterDigital 系の MLO 特許（WO2022032150A1、WO2021011476A1 など）には「エミュレーション装置は試験機器であってよい」という定型文があるが、試験を主題とするものではない（キーワード検索のノイズ源）。 — [WO2022032150A1](https://patents.google.com/patent/WO2022032150A1/en)

### Inferences
- 確認できた範囲では法域は US（解析/キャプチャ系、ネットワーク機器ベンダー）と CN（規制適合・試験治具系、試験所・中小企業）に二分され、EP・WO・KR・JP・TW の MLO 試験特許は確認できなかった。ただし検索が英語・中国語中心であり、法域の優劣を結論づける根拠としては弱い。
- 指定ベンダー（LitePoint、NI、Spirent、VIAVI、Candela、中国試験機各社）がいずれも 0 件確認という結果は、(a) 実際に MLO 名義の出願が少ない、(b) 出願はあるが汎用的な表現（multiple radios / concurrent links / multi-band）で書かれている、(c) 検索エンジンに露出していない、のいずれか、または複合と考えられ、現時点では区別できない。

### Gaps
- 出願人別件数の信頼できる集計は不可能。Google Patents / Espacenet で「(multi-link OR MLO OR MLD OR EMLSR) AND (test OR tester OR DUT)」× 譲受人、CPC H04B 17/00・H04W 24/06・H04L 43/50 による再検索が必要。
- JP・KR・EP・WO・TW 公報は未調査に等しい（各言語キーワード・各庁 DB での検索ができていない）。
- 2025年後半〜2026年出願分は未公開（18か月ルール）のものが多く、2026年12月時点でも把握できない。
