# Keysight Technologies(Ixia 含む)/ Rohde & Schwarz の Wi-Fi 7 MLO 測定器・試験方法特許(2026年12月17日時点)

> **調査条件に関する重要な注記(レポート作成者向け)**
> - 本調査環境では特許データベース本体(patents.google.com、patents.justia.com、image-ppubs.uspto.gov)への直接アクセス(WebFetch)がネットワーク許可リスト外で **すべて失敗** した。Espacenet / Patentscope / DPMAregister / J-PlatPat も未照会。したがって、出願人フィルタ付きの全文・クレーム検索は **実施できていない**。
> - 以下はすべて Web 検索(WebSearch)の結果スニペットおよび検索結果に現れた特許ページのタイトル/要約に基づく。各項目に「確認レベル」を付した。**番号を推測・創作したものは一切ない。**
> - 結論を先に書くと、**Keysight・R&S いずれについても「MLO / MLD / EMLSR 等をタイトル・要約・クレームに明記した測定器・試験方法特許」は 1 件も確認できなかった**。これは「存在しない」ことの証明ではなく、「一般 Web 検索約 20 クエリでは発見できなかった」という意味である。
> - 2025年6月頃以降の出願は 18 か月公開制度によりまだ未公開の可能性が高い(2026年12月時点)。

---

## Q1. Keysight / R&S の特許・公開出願のうち、試験の文脈でタイトル・要約・クレームに MLO / MLD / 802.11be を明記しているものはどれか

### Takeaway
両社とも、MLO・MLD・EMLSR・STR/NSTR・TID-to-link mapping を明記した「テスタ/エミュレータ/アナライザによる WLAN デバイス試験」の特許・公開出願は、今回の検索では **確認できなかった**。見つかったのは (a) R&S の WLAN ローミング試験特許(MLO 記載は未確認)、(b) 例示として Wi-Fi 7 MLO 試験フェーズに触れる LLM 試験計画特許(出願人未確認)、(c) MLO スニッファ特許(Keysight ではなく発明者から Cisco 系と推定)の 3 件のみ。

### Cited Findings

**(1) R&S — 確認できた最も近い WLAN テスタ特許(MLO 明記なし)**
- **US 12,363,566 B2**「Tester and method for WLAN handover (roaming) performance」。出願人/譲受人は Rohde & Schwarz GmbH & Co. KG、出願番号 US 17/886,706、公開公報 **US 2024/0056841 A1**。譲渡人(発明者)として Mahmud Naseef のみが検索結果に現れた。確認レベル: 番号・タイトル・出願人・出願番号・公開番号は Google Patents の検索結果ページから確認、全文は未読 — [Google Patents US12363566](https://patents.google.com/patent/US12363566)
- 同特許の「Date of Patent」は 2025年7月15日(Justia の R&S 譲受人一覧のスニペットより)。法的状態は登録済み(B2)。確認レベル: 検索スニペット — [Justia R&S assignee page 6](https://patents.justia.com/assignee/rohde-schwarz-gmbh-co-kg?page=6)
- 課題: DUT もアクセスポイントも静止したままで、WLAN DUT のハンドオーバ(ローミング)性能測定を改善すること。解決手段: DUT をワイヤレスコミュニケーションテスタの第1 WLAN AP に接続し、第1 AP の出力電力を下げつつ第2 AP の出力電力を上げてハンドオーバを強制し、前後で性能指標を測定。従属クレームの指標例としてハンドオーバ遅延、バッテリ/消費電力、接続安定性。— [Google Patents US12363566](https://patents.google.com/patent/US12363566) / [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12363566)
- 同特許について、検索結果には MLO(Wi-Fi 7 multi-link)への言及は現れなかった(全文未確認のため本文中の記載有無は不明)。— [Google Patents US12363566](https://patents.google.com/patent/US12363566)
- 同一ファミリが Justia の発明者ページ(Mahmud Naseef)に公開番号 20240056841 として掲載されている。— [Justia inventor Mahmud Naseef](https://patents.justia.com/inventor/mahmud-naseef)

**(2) 出願人未確認 — Wi-Fi 7 MLO 試験を例示に含む試験計画特許**
- **US 12,645,554**「System and method for planning and executing test of electronic device」。ユーザが GUI で試験内容(DUT と試験目的)を記述 → システムが LLM(プライベート LLM)への問い合わせプロンプトを作成 → LLM が試験種別・試験構成(少なくとも 1 台の測定器)・測定手順を含む試験計画を決定 → 計測器コマンドに変換して実行しレポートを返す。インデックスされた本文では、試験計画のフェーズ例に **Wi-Fi 7 multi-link operation (MLO) testing** が含まれる。確認レベル: USPTO PDF の検索インデックス要約のみ。**出願人(譲受人)は検索結果に表示されず未確認** — [USPTO PDF 12645554](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12645554)
- 同名の公開出願 **US 2025/0307095**(2025年10月2日公開)が存在。US 12,645,554 と同一ファミリであることは未確認、出願人も未確認。— [ipiq.io 6993579](https://ipiq.io/patents/6993579)

**(3) Keysight ではない(誤認注意) — MLO スニッファ特許**
- **US 12,647,807**「Wireless traffic sniffing for multi-link operation」。MLO 対応無線デバイス間の通信トラフィックの監視(ネットワークモニタリング)に関する特許。Justia では発明者 Brian Hart のページに掲載。**譲受人は検索結果に表示されず未確認**。— [USPTO PDF 12647807](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12647807) / [Justia inventor Brian Hart](https://patents.justia.com/inventor/brian-hart)
- Keysight は製品として、複数バンドを同時解析し Wireshark 等に統合データを出力する「multi-link sniffer」技術を自社ブログで紹介している(製品記述であり特許ではない)。— [Keysight blog: Putting Advanced Wi-Fi 7 Features to the Test](https://www.keysight.com/blogs/en/tech/automation-and-assurance/putting-advanced-wi-fi-7-features-to-the-test)

**(4) 「該当なし」を示す検索結果**
- 「Rohde & Schwarz + multi-link device + tester + patent」の拡張検索では、R&S の MLD 試験特許は 1 件もヒットせず、製品ニュース(CMX500 の Wi-Fi 7/MLO、Bluetest 連携、Wi-Fi 8)のみが返った。— [R&S press release 2024-02-06](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html)
- 「Keysight + multi-link operation / multi-link device + test system + patent」の拡張検索でも、Keysight の MLO 試験特許はヒットせず、製品・マーケティング資料のみが返った。— [Keysight Wi-Fi 7 use case page](https://www.keysight.com/us/en/use-cases/test-wi-fi-7-signaling-rf-and-throughput.html)
- Justia の Keysight 譲受人一覧に「link allocation (LA) implementation を試験する」特許(2024年6月登録)が現れたが、スニペットに 802.11be / MLO の記載はなく、Wi-Fi MLO とは別物の可能性が高い(番号未取得・未確認)。— [Justia: keysight techologies inc](https://patents.justia.com/assignee/keysight-techologies-inc)

### Inferences
- US 12,647,807 は、発明者 Brian Hart(Cisco の Wi-Fi 標準化担当として知られる人物。ただし本調査のソースでは所属未確認)から見て Cisco Technology 系の出願である可能性が高く、Keysight の multi-link sniffer 製品を保護する特許とは考えにくい。
- US 12,645,554 は「計測器を使う DUT 試験の LLM による計画・実行」という内容から計測器メーカー(Keysight 等)の出願である可能性があるが、**出願人は未確認**であり、レポートで Keysight 特許として記載してはならない。MLO は例示にすぎず、MLO 試験手法そのものを保護するクレームではない。
- 両社は Wi-Fi 7 MLO 試験を製品として 2024 年初頭に同時期に発表しているにもかかわらず、MLO を明記した特許が一般検索で浮上しないことから、(i) MLO 試験機能は既存のマルチチャネル・シグナリングテスタ特許やノウハウ(非公開)でカバーしている、(ii) クレームでは「multi-link」ではなく「複数の RF チャネル/複数のセル/複数の AP」等の一般的用語を使っている、(iii) 出願が未公開、のいずれか(または複合)と推測される。

### Gaps
- 出願人フィルタ付きの全文検索(Google Patents: `assignee:"Rohde & Schwarz" "multi-link"`、`assignee:"Keysight" ("multi-link device" OR MLD OR EMLSR)` 等)は環境制約で実行不能。**「両社に MLO 明記の試験特許は存在しない」と断定はできない。** patents.google.com / patents.justia.com / image-ppubs.uspto.gov / worldwide.espacenet.com / patentscope.wipo.int / register.dpma.de のネットワーク許可が必要。
- US 12,645,554 および US 2025/0307095 の出願人・発明者・出願日・クレーム全文は未確認。
- US 12,647,807 の譲受人・出願日・登録日は未確認。
- US 12,363,566 B2 の出願日(出願番号 17/886,706 から 2022年8月頃と推定されるが未確認)、公開日(US 2024/0056841 A1 の番号から 2024年2月頃と推定されるが未確認)、全発明者、本文中の 802.11be/MLO 言及の有無は未確認。
- 追跡調査に推奨する分類: CPC H04W 24/06(模擬トラフィックによる試験)、H04B 17/00 系(監視・試験)、H04W 24/08、H04L 43/50(試験構成)と H04W 76/15(複数リンク接続設定)、H04W 84/12(WLAN)の掛け合わせ。キーワード: "multi-link", "MLD", "EMLSR", "EMLMR", "NSTR", "TID-to-link", "link switching", "EHT", "802.11be", "802.11bn"(これらの分類の選定は調査者の知識による提案で、ソース未付与)。

---

## Q2. それらの特許はどんな技術課題を解決しているか(AP MLD の複数バンド同時エミュレーション、リンク別 RF 測定、EMLSR リンク切替遅延、MLO スループット/遅延、複数 RF チャネル同期、MLD の OTA 試験)

### Takeaway
設問に列挙された MLO 固有の課題(AP MLD 同時エミュレーション、EMLSR 切替遅延測定など)を直接扱う Keysight / R&S 特許は確認できなかった。確認できた範囲で課題が最も近いのは、R&S US 12,363,566 B2 の「1 台のテスタ内の 2 つのエミュレート AP 間で出力電力を操作して切替(ローミング)遅延等を測る」構成であり、MLO のリンク切替試験と装置構成が類似する。一方、両社の製品資料は MLO 試験の課題を明確に述べている。

### Cited Findings

**特許側(確認できたもの)**
- R&S US 12,363,566 B2: 課題 = 静止した DUT・AP でハンドオーバ性能を測る。手段 = テスタ内の第1/第2 WLAN AP の出力電力を相補的に増減してハンドオーバを誘発、前後で KPI(ハンドオーバ遅延、消費電力、接続安定性)を測定。— [Google Patents US12363566](https://patents.google.com/patent/US12363566)
- US 12,645,554(出願人未確認): 課題 = DUT 試験の計画立案・実行の自動化。手段 = GUI 入力から LLM が試験種別・計測器構成・手順を決定。例示フェーズに Wi-Fi 7 MLO 試験。— [USPTO PDF 12645554](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12645554)
- US 12,647,807(譲受人未確認、Keysight/R&S ではない可能性大): 課題 = MLO 対応デバイス間の通信トラフィックの監視(スニッフィング)。— [USPTO PDF 12647807](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12647807)

**製品・技術資料側(両社が MLO 試験の課題として公表している内容。特許ではない)**
- Keysight: MLO は 2.4 / 5 / 6 GHz の無線を 1 つの論理データパスとして扱うため、計測器は各無線リンクを同時に観測できなければならない。— [Keysight use case: How to Test Wi-Fi 7 Signaling, RF, and Throughput](https://www.keysight.com/us/en/use-cases/test-wi-fi-7-signaling-rf-and-throughput.html)
- Keysight: multi-link sniffer は複数バンドを同時に解析し、統合した動作データを Wireshark 等のデバッグツール向けに提供する。— [Keysight blog](https://www.keysight.com/blogs/en/tech/automation-and-assurance/putting-advanced-wi-fi-7-features-to-the-test)
- Keysight: MLO や multi-RU により、デバイスを十分に検証するための構成・試験シナリオ数が増加する。AP とステーション間のシグナリングをエミュレートする必要がある。— [Keysight WLAN testing page](https://www.keysight.com/us/en/industries/wireless/wlantesting.html)
- R&S: MLO が主要機能である Wi-Fi 7 では、複数の RF チェーンを提供する試験環境が不可欠(2024年2月6日プレスリリース)。— [R&S press release 2024-02-06](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html)
- R&S: MLO により STA は AP との通信に複数の物理リンクを確立・使用できる。MLD の無線能力により同時送受信(STR)/非同時送受信(NSTR)の動作モードが定義され、OFDMA・MRU 割当・MLO などがシグナリング試験ソリューションへの要求を高める。— [R&S Wi-Fi 7 testing page](https://www.rohde-schwarz.com/us/solutions/wireless-communications-testing/wireless-standards/wlan-wi-fi/wlan-ieee-802-11be-testing_254623.html)
- R&S: アプリケーションノート 1EF114 は MLD を「別の MLD と異なるチャネル上に複数リンクを確立できるデバイス」と定義し、802.11be の EVM 測定(320 MHz・4096QAM)の留意点を扱う(FSW / FSV3 / VSE / SMW の 802.11be 測定オプション)。— [R&S Application Note 1EF114](https://cdn.rohde-schwarz.com.cn/pws/dl_downloads/dl_application/application_notes/1ef114/1EF114_1e_802_11be_EVM.pdf)
- R&S: Wi-Fi 7 試験プレゼン資料(Günter Pfeifer / Jörg Köpp)で STR/NSTR の MLO シナリオ(AP MLD と STA MLD 間のリンクの同時・独立動作)を解説。— [R&S Taipei presentation "The smart way to test Wi-Fi 7"](https://www.rohde-schwarz.taipei/data/activity/file/1721284332449779041.pdf)
- 第三者(参考): Allion の EMLSR 検証記事では、干渉印加後に 6 GHz → 5 GHz へのリンク切替に約 3 秒要した例、遅延・最大遅延・スループット観測が試験項目とされる(計測器メーカー特許ではない)。— [Allion: Wi-Fi 7 MLO / eMLSR Validation](https://www.allion.com/tech_netc_wifi_multi_link_operation_emlsr/)

### Inferences
- R&S US 12,363,566 B2 の「1 筐体のテスタ内に複数の WLAN AP をエミュレートし、電力を制御して DUT の切替挙動と遅延を測る」アーキテクチャは、MLO のリンク切替(EMLSR の リンク遷移、リンク無効化時のフェイルオーバ)遅延測定に転用可能な構成であり、CMX500 のマルチ RF チェーン構成と整合する。ただし特許が MLO を対象としている証拠はない。
- 設問の各課題(複数バンド同時 AP MLD エミュレーション、リンク別 RF 測定、複数 RF チャネル同期、MLD の OTA 試験)は、両社とも **製品機能としては公表済み** だが、対応する特許の公開は確認できず、「製品は存在するが特許は不明」という状態。

### Gaps
- EMLSR リンク切替遅延測定、TID-to-link mapping 検証、NSTR 同期 PPDU の時間整合測定、MLO スループット/レイテンシ試験を課題とする Keysight / R&S 特許は発見できず。
- Keysight の multi-link sniffer(製品)に対応する Keysight 名義の特許の有無は不明。

---

## Q3. JP / CN / EP のファミリはあるか

### Takeaway
確認できた特許(US 12,363,566 B2 ほか)について、JP / CN / EP / WO / DE のファミリ情報は今回取得できなかった。検索結果に現れたのは US 番号のみである。

### Cited Findings
- R&S「Tester and method for WLAN handover (roaming) performance」について検索結果で確認できた公報は US 12,363,566 B2 と US 2024/0056841 A1(出願番号 US 17/886,706)のみ。— [Google Patents US12363566](https://patents.google.com/patent/US12363566)
- 「System and method for planning and executing test of electronic device」について確認できたのは US 12,645,554 と US 2025/0307095 のみ。— [USPTO PDF 12645554](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12645554) / [ipiq.io 6993579](https://ipiq.io/patents/6993579)
- ドイツ語キーワード(Patentanmeldung / Prüfgerät / Multi-Link / 802.11be)での R&S 検索でも特許・DE 出願はヒットせず、製品ページのみ。— [R&S White paper: Extremely high throughput with Wi-Fi 7 (DE)](https://www.rohde-schwarz.com/de/_255637.html)

### Inferences
- US 12,363,566 B2 は出願番号が 17/ 系の米国直接出願で、検索結果に優先権主張や EP/CN 対応が現れないことから、米国単独出願の可能性がある(未確認)。

### Gaps
- Espacenet(INPADOC ファミリ)、J-PlatPat、CNIPA、DPMAregister を照会できておらず、ファミリの有無は **未確認**。「ファミリなし」とは断定できない。
- 日本語キーワード(「マルチリンク」「測定装置」「試験装置」)での J-PlatPat 検索は未実施(本担当範囲は Keysight / R&S。日本勢=アンリツ等は別担当の想定)。

---

## Q4. MLO 明記の試験特許が見つからない場合の最も近い関連 WLAN テスタ特許と、関連製品・MLO 試験対応の発表時期(特許と製品のマッピング用)

### Takeaway
最も近い関連特許は、R&S は US 12,363,566 B2(WLAN ローミング試験、CMX500/CMW 系シグナリングテスタに対応する構成)、Keysight は MLO/WLAN に特化した近接特許を特定できず(汎用の無線アクセスプロトコル・エミュレーション特許や LLM/生成 AI による試験自動化特許のみ)。製品面では、Keysight E7515W(2024年2月13日発表)と R&S CMX500 の Wi-Fi 7 統合(2024年2月6日発表)が MLO シグナリング試験の主力で、両社とも MWC 2024 に合わせて発表している。

### Cited Findings

**R&S — 最も近い関連特許**
- US 12,363,566 B2 / US 2024/0056841 A1「Tester and method for WLAN handover (roaming) performance」(R&S、発明者 Mahmud Naseef、2025年7月15日登録)。詳細は Q1 参照。— [Google Patents US12363566](https://patents.google.com/patent/US12363566)
- US 2019/0028216「Testing system and method for testing」(発明者 Mahmud Naseef、出願人 Rohde & Schwarz GmbH & Co. KG)。タイトルと名義のみ確認、内容(WLAN 関連か否か)は未確認。— [uspto.report 20190028216](https://uspto.report/patent/app/20190028216)

**Keysight — 近接特許(いずれも MLO / WLAN 特化ではない)**
- US 10,462,686(Keysight):少なくとも 1 つの無線アクセスプロトコルをエミュレートして DUT を試験する特許(Justia の Keysight 譲受人一覧スニペットによる。タイトル・MLO/Wi-Fi 関連性は未確認)。— [Justia Keysight assignee page 19](https://patents.justia.com/assignee/keysight-technologies-inc?page=19)
- US 12,481,570 B2(検索結果上 Keysight 名義とされる。ネットワークデバイス試験への生成 AI 適用、USPTO 公報 2025年11月25日発行)。MLO とは無関係。— [USPTO Official Gazette US12481570](https://patentsgazette.uspto.gov/week47/OG/html/1540-4/US12481570-20251125.html)
- US 12,505,309「Methods, systems, and computer readable media for network test configuration and execution using brokered communications with a large language model (LLM)」。タイトル様式は Keysight/Ixia 系だが出願人は検索結果で未確認。MLO とは無関係。— [USPTO PDF 12505309](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12505309)

**Keysight 製品と発表時期**
- **E7515W UXM Wireless Connectivity Test Platform**: 2024年2月13日発表(プレスリリース PR24-012「Keysight Launches First Wireless Test Platform for Wi-Fi 7」)。IEEE 802.11be デバイス向けのターンキー型ネットワークエミュレーション。シグナリング RF とスループット試験、4x4 MIMO・320 MHz 帯域、数百台の Wi-Fi 7 クライアントを同時エミュレート(同社主張で既存ソリューションの約 3 倍)。UXM 5G ネットワークエミュレータの拡張。MWC 2024 でデモ。— [Keysight newsroom 2024-02-13](https://www.keysight.com/us/en/about/newsroom/news-releases/2024/0213-pr24-012-keysight-launches-first-wireless-test-platform-for.html) / [Business Wire 2024-02-13](https://www.businesswire.com/news/home/20240213065621/en/Keysight-Launches-Wireless-Test-Platform-for-Wi-Fi-7) / [RCR Wireless 2024-02-16](https://www.rcrwireless.com/20240216/test-and-measurement/test-and-measurement-keysight-launches-wi-fi-7-test-platform)
- E7515W はクライアント/AP 試験、相互接続(interworking)、機能試験、負荷試験、FWA 試験に対応し、Rate vs Range や RU スイープ等の PHY/MAC 解析を提供。— [Keysight E7515W product page](https://www.keysight.com/us/en/product/E7515W/uxm-5g-wireless-test-platform.html)
- **multi-link sniffer**: 複数バンド同時解析・Wireshark 連携(Keysight ブログ。発表日は未特定)。— [Keysight blog](https://www.keysight.com/blogs/en/tech/automation-and-assurance/putting-advanced-wi-fi-7-features-to-the-test)
- **E6680A Wireless Test Set**: Wi-Fi 6E / 802.11be 設計向けのノンシグナリング(製造)テストセット。複数 DUT の同時ノンシグナリング試験。— [Keysight E6680A data sheet](https://go.keysight.com/se/en/assets/3120-1537/data-sheets/E6680A-Wireless-Test-Set.pdf) / [Keysight Wi-Fi manufacturing test](https://keysight.com/hk/en/solutions/perform-wi-fi-device-manufacturing-tests.html)
- **S8815A WLAN RF and Data Performance Toolset(PROPSIM ベース)**: PROPSIM FS16(リンクレベル)/ F64(最大 64 ポート)でチャネルエミュレーション、320 MHz 帯域、Wi-Fi 6E/7 性能試験向け。WaveJudge により 802.11be スタックを PHY から上位層まで可視化。資料内では Wi-Fi 7 を「Expected」と表記(規格確定前の資料)。MLO 対応の明示・発表日は未確認。— [Keysight S8815A solution brief](https://www.keysight.com/zz/en/assets/3122-2080/solution-briefs/S8815A-WLAN-RF-and-Data-Performance-Toolset.pdf)
- **IxVeriWave(P8700S)**: WLAN 5/6/6E/7 試験向けとして製品一覧に掲載(ベンチマーク、機能・ソーク・安定性試験)。Wi-Fi 7 / MLO 対応の専用プレスリリースは発見できず。— [Keysight Wi-Fi testers page](https://www.keysight.com/se/en/products/wlan-and-iot-testing/wi-fi-testers.html)
- 2022年12月12日、Keysight は RCR Wireless の Q&A で Wi-Fi 7 には網羅的・予測的な試験が必要と述べている(IxVeriWave を L3 以上の複雑な相互作用の試験に位置付け)。— [RCR Wireless 2022-12-12](https://www.rcrwireless.com/20221212/featured/wi-fi-7-requires-exhaustive-and-predictive-testing-keysight-qa)

**R&S 製品と発表時期**
- **CMX500(Wi-Fi 7 統合)**: 2024年2月6日プレスリリース(ミュンヘン)「Rohde & Schwarz presents its Wi-Fi 7 multi-channel single-box test solutions for R&D and production at MWC 2024」。マルチテクノロジー・マルチチャネルのシグナリングテスタ CMX500 に Wi-Fi 7 試験機能を統合。MLO には複数 RF チェーンの試験環境が不可欠と明記。— [R&S press release 2024-02-06](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html) / [eeNews Europe](https://www.eenewseurope.com/en/wi-fi-7-multi-channel-single-box-test-system-at-mwc-2024/)
- **CMP180**: 同リリースで、アナライザ 2 基・ジェネレータ 2 基・8 ポート×2 組の RF ポートを 1 筐体に備え 2x2 MIMO 試験に対応と説明。MWC 2024 では将来の Wi-Fi 8(802.11bn)候補として 480 MHz 帯域の WLAN 波形をループバックで検証。— [R&S press release 2024-02-06](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html)
- CES 2023(2023年1月): R&S と Broadcom が Wi-Fi 7 試験ソリューションで協業(CMP180)。CMP180 CMPflexx による 320 MHz までの 4x4 true-MIMO Wi-Fi 7 測定デモも公開。— [Microwave Journal: CES 2023 R&S and Broadcom](https://www.microwavejournal.com/articles/39374-ces-2023-rohde-and-schwarz-and-broadcom-collaborate-on-wi-fi-7-test-solution-for-next-gen-wireless-devices) / [R&S video: Wi-Fi 7 4x4 true-MIMO testing](https://www.rohde-schwarz.com/uk/knowledge-center/videos/wi-fi-7-ieee-802-11be-4x4-true-mimo-testing-video-detailpage_251220-1335315.html)
- **OTA 試験**: 2025年1月13日、Bluetest と R&S が CMX500 の Wi-Fi 7 機能を Bluetest の反響室(リバブレーションチャンバ)試験システムと Flow ソフトウェアに統合したと発表。対象機能に MLO を含む。— [R&S press release 2025-01-13 (Bluetest)](https://www.rohde-schwarz.com/us/about-us/news-press/all-news/bluetest-and-rohde-schwarz-collaborate-to-offer-over-the-air-testing-of-next-generation-wlan-devices_229356-1539547.html)
- **Wi-Fi 8**: MWC Barcelona 2026 で R&S と Broadcom が CMX500 による初の Wi-Fi 8(IEEE 802.11bn)RF シグナリング試験を披露(Broadcom の Wi-Fi 8 試作デバイスを検証)。— [R&S press release (Wi-Fi 8, Broadcom)](https://www.rohde-schwarz.com/nl/about-us/news-press/all-news/rohde-schwarz-and-broadcom-showcase-first-wi-fi-8-rf-signaling-tests-paving-way-for-next-gen-connectivity_229356-1610900.html)
- **信号解析/信号発生**: FSW シグナル・スペクトラムアナライザ + FSW-B320(320 MHz 解析帯域)で EHT-MU PPDU を解析。4096QAM は 320 MHz まで極低歪で送信できる信号発生器を要する。— [R&S Wi-Fi 7 testing page](https://www.rohde-schwarz.com/us/solutions/wireless-communications-testing/wireless-standards/wlan-wi-fi/wlan-ieee-802-11be-testing_254623.html)
- **前世代(CMW270/CMW500)**: CMW270 は WLAN AP とステーション(クライアント)をエミュレートし、802.11ax シグナリングオプションでは DUT(STA)が接続する 11ax AP をエミュレート。対応規格は 802.11a/b/g/n/ac/ax(MLO の記載なし)。2019年に世界初の 802.11ax 2x2 MIMO シグナリングテスタとして発表。— [R&S CMW270 product page](https://www.rohde-schwarz.com/us/products/test-and-measurement/wireless-tester-network-emulator/rs-cmw270-wireless-connectivity-tester_63493-9552.html) / [EE Journal 2019](https://www.eejournal.com/industry_news/rohde-schwarz-presents-the-worlds-first-wlan-2x2-mimo-signaling-tester-for-ieee-802-11ax/)

**特許 ↔ 製品マッピング(確認できた範囲)**

| 特許 | 出願人 | 対応しうる製品 | MLO との関係 | 確認レベル |
|---|---|---|---|---|
| US 12,363,566 B2 / US 2024/0056841 A1 Tester and method for WLAN handover (roaming) performance | Rohde & Schwarz | CMX500(Wi-Fi 7 統合、2024-02-06 発表)、CMW270/CMW500 系(複数 AP エミュレーション) | MLO 明記は未確認。複数 AP を 1 テスタでエミュレートし切替遅延を測る点で構成が近い | 番号・タイトル・出願人は確認済、全文未読 |
| US 12,645,554 / US 2025/0307095 System and method for planning and executing test of electronic device | **未確認** | (不明) | 試験計画の例示フェーズに Wi-Fi 7 MLO 試験 | 番号・タイトル・要約のみ、出願人未確認 |
| US 12,647,807 Wireless traffic sniffing for multi-link operation | **未確認**(発明者 Brian Hart) | Keysight / R&S 製品ではない可能性大 | MLO トラフィックのスニッフィング | 番号・タイトル・要約のみ |

### Inferences
- 製品発表(R&S 2024年2月6日、Keysight 2024年2月13日)から逆算すると、MLO シグナリング試験に関する中核的な出願があるとすれば優先日は 2022〜2023 年頃で、2024〜2025 年には公開されているはずである。それでも一般検索で浮上しないため、両社は MLO 試験機能を独立した特許群としては大きく出願していない、または「multi-link」という語をタイトル・要約に用いていない可能性がある。
- R&S の WLAN テスタ関連出願は発明者 Mahmud Naseef 名義が手がかりになる(WLAN ローミング試験特許と 2019 年の試験システム出願の双方に登場)。発明者起点の検索が R&S 側の追跡調査に有効と考えられる。
- Keysight は試験自動化(LLM/生成 AI)やネットワーク試験(旧 Ixia 系「Methods, systems, and computer readable media ...」)の特許は活発だが、Wi-Fi MLO 固有の RF/シグナリング試験特許は今回確認できず、Wi-Fi 7 領域では特許よりも製品機能(E7515W、multi-link sniffer、WaveJudge)で差別化している可能性がある。

### Gaps
- E7515W の「MLO 対応」が 2024年2月13日の初版リリース時点で含まれていたか、後日のソフトウェアリリースで追加されたかは未確認(プレスリリース全文を取得できず、検索スニペットには MLO の明記なし)。
- CMP180 の単独製品発表日、CMX500 が最初に MLO シグナリングをデモした正確な日付(2024年2月以前のデモの有無)は未確認。
- PROPSIM(S8815A)・IxVeriWave の MLO 対応発表日、Keysight multi-link sniffer の発表日は特定できず。
- Keysight US 10,462,686 のタイトル・クレーム、US 12,481,570 B2 / US 12,505,309 の出願人・詳細は一次情報で未確認。
- 2026 年中の新規公開分(Wi-Fi 8 / 802.11bn 関連の試験特許を含む)は網羅的に確認できていない。
