# Wi-Fi MLO 測定器 特許調査のための技術・市場背景とパテントランドスケープ（2026年12月17日時点）

> **調査方法上の注意（必読）**
> - 本ノートは 2026-12-17 時点の Web 検索結果に基づく。本セッションでは WebFetch によるページ本文の取得が、ネットワーク許可リスト外のホスト（`grouper.ieee.org`、`insights.greyb.com`、`www.patsnap.com`、`www.lexisnexisip.com`）で名前解決エラーとなり利用できなかった。そのため **以下の事実はすべて検索結果のスニペット／要約レベルでの確認** であり、原文全文での裏取りはできていない。数値・日付を最終レポートで断定的に使う場合は、各 URL の原文で再確認することを推奨する。
> - 出典間で食い違う点は「矛盾あり」と明記した。出典が得られなかった事項は各節の「Gaps」に移した。
> - 特許番号は検索結果に現れたもののみ記載しており、創作した番号・統計はない。

---

## 1. MLO の仕様：IEEE 802.11be（Wi-Fi 7）での定義と、IEEE 802.11bn（Wi-Fi 8）での拡張

### Takeaway
MLO は IEEE Std 802.11be-2024（2024年9月 IEEE SA 承認、2025年7月22日出版）で導入された MAC 層機能で、複数リンクを束ねる MLD（AP MLD／non-AP MLD）を単位に STR／NSTR／EMLSR／EMLMR などの動作モードを定義する。Wi-Fi Alliance は 2024年1月に Wi-Fi CERTIFIED 7 を開始し MLO を目玉機能としたが、**どのモードが認証上必須かは二次資料間で食い違い**があり、Wi-Fi 8（802.11bn、D2.0 が2026年9月に WG 投票通過、最終承認は2028年見込み）は MLD アーキテクチャを土台にシームレスローミング（SMD）等を追加する。

### Cited Findings

**802.11be-2024 の出版・ステータス**
- IEEE Std 802.11be-2024 は **2025年7月22日に出版**（IEEE 802.11 WG のメール告知、および IEEE SA の規格ページの「Published: 2025-07-22」）。 — [IEEE 802.11 WG メール](https://grouper.ieee.org/groups/802/11/email/stds-802-11-tgbe/msg09570.html)、[IEEE SA 規格ページ](https://standards.ieee.org/standard/802_11be.html)、[Wikipedia: IEEE 802.11be-2024](https://en.wikipedia.org/wiki/IEEE_802.11be-2024)
- ドラフト P802.11be D7.0 は **2024年9月に IEEE SA Standards Board の最終承認**を受けた（TGbe のタスクグループ更新ページ）。規格名称は Extremely High Throughput（EHT）で、Wi-Fi Alliance の呼称が Wi-Fi 7。 — [TGbe Meeting Update](https://grouper.ieee.org/groups/802/11/Reports/tgbe_update.htm)、[Wikipedia: Wi-Fi 7](https://en.wikipedia.org/wiki/Wi-Fi_7)
- フィンランドの規格販売サイトによれば、802.11be-2024 の PDF は IEEE GET プログラムにより無償で入手可能。 — [SFS store](https://store.sfs.fi/en/ieee-80211be-2024)

**MLD・MLO の基本定義（二次資料による。規格原文での確認は未実施）**
- MLD（Multi-Link Device）は「1つ以上の affiliated STA を持ち、LLC に対して1つの MAC SAP（1つの MAC データサービス）を持つデバイス」。affiliated STA が AP であれば **AP MLD**、non-AP STA であれば **non-AP MLD**。（検索結果中の特許明細書の記載。どの文献の文言かは個別には未確認） — [US11838788（Google Patents）](https://patents.google.com/patent/US11838788)、[arXiv 2201.07499](https://arxiv.org/pdf/2201.07499)
- MLO は MAC 層の機能であり、MLD の無線能力に応じて **STR（Simultaneous Transmit and Receive）と NSTR（Non-STR）** の2つの動作モードが定義される。無線能力が限られたバッテリ駆動機器向けに、STA の **EMLSR** モードと **NSTR mobile AP MLD** 動作が用意されている。 — [Rohde & Schwarz「Wi-Fi 7 testing」](https://www.rohde-schwarz.com/uk/_254623.html)
- **MLSR**（Multi-Link Single-Radio）：複数リンクを持つが一度に1リンクでしか送受信できない。**eMLSR**：MLSR が1リンクしか待ち受けできないのに対し、複数リンクを並行して待ち受け（listen）でき、リンク品質劣化時の切替が高速。**MLMR**（Multi-Link Multi-Radio）：複数無線が独立に動作し、あるリンクで送信しながら別リンクで受信可能（STR が最も一般的な実装）。 — [Cisco Blog: Wi-Fi 7's MLO Dissection](https://blogs.cisco.com/networking/wi-fi-7s-multi-link-operation-mlo-dissection-from-packets-to-performance)、[Zebra: Multi-Link Operation](https://docs.zebra.com/us/en/mobile-computers/software/wi-fi-7-android-devices-in-cisco-wlan-infrastructure/c-wifi7-wi-fi-7-devices-capabilities-and-features/c-wifi7-multi-link-operation.html)
- **EMLSR** は単一無線の MLD が2本以上のリンクを同時に待ち受け、**初期制御フレーム（initial control frame）を受信したリンクへ切り替えて**フレーム交換を行う方式。 — [arXiv 2501.04149「Comparison of STR and EMLSR Performance in Wi-Fi 7 MLO」](https://arxiv.org/pdf/2501.04149)、[arXiv 2210.07695](https://arxiv.org/pdf/2210.07695)
- EML Capabilities の符号化（802.11be-2024 の表に基づく Linux 無線ドライバのパッチ記述）：**EMLSR Padding Delay は 0／32／64／128／256 µs、EMLSR Transition Delay は 0／16／32／64／128／256 µs**、Transition Timeout は TU 単位（128 TU × 2^n）。これらはファームウェアが EML Operating Mode Notification フレームや初期制御フレームの送信に使う。※出典は未マージのパッチ投稿。 — [linux-wireless patchwork（ath12k/mac80211 パッチ）](https://patchwork.kernel.org/project/linux-wireless/patch/20250306062157.1185769-4-quic_ramess@quicinc.com/mbox)
- **EMLMR**（Enhanced Multi-Link Multi-Radio）：non-AP MLD のモードで、フレーム交換が始まったリンクへ他リンクの無線（空間ストリーム）を移動させられる。 — [US 12490121（USPTO）](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12490121)
- **NSTR** の背景：NSTR リンクペアでは、一方のリンクでの送信が信号リークにより他方リンクの受信に干渉する（デバイス内共存干渉）。non-AP 機器はこれを避けるため NSTR（同時送信のみ／同時受信のみ許容）を採ることが多い。 — [US 12425172（USPTO）](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12425172)、[arXiv 2509.01201](https://arxiv.org/pdf/2509.01201)
- **Multi-link setup**：non-AP MLD が起動し、AP MLD との間で**1本のリンク上で**実行されるシグナリング交換。この中で複数リンクの capability が交換される。 — [arXiv 2201.07499](https://arxiv.org/pdf/2201.07499)、[EP 4181619 A1「Multi-link setup in wireless communication system」](https://data.epo.org/gpi/EP4181619A1)
- **TID-to-link mapping**：multi-link setup 後のデフォルトでは全 TID が全セットアップ済みリンクにマップされる。マッピングは TID ごとに変えられ、setup 後にどちらの MLD からでもネゴシエーションで更新できる。EMLSR では各 EMLSR リンクに少なくとも1つの TID をマップする必要がある等の制約がある（特許明細書の記載）。 — [US12336034B2（Google Patents）](https://patents.google.com/patent/US12336034)、[arXiv 2201.07499](https://arxiv.org/pdf/2201.07499)
- 802.11be の仕様は medium synchronization delay とその回復手順も定義している。 — [MediaTek Wi-Fi 7 MLO White Paper](https://i.mediatek.com/hubfs/MediaTek_Mar_2024/pdf/Wi-Fi-7-MLO-White-Paper-WF7MLOWP0622.pdf?hsLang=en)

**Wi-Fi CERTIFIED 7（Wi-Fi Alliance）**
- Wi-Fi Alliance は「Wi-Fi CERTIFIED 7」を **2024年1月（CES 2024 開幕前日＝1月8日と報道と整合）** に開始。認証テストベッドは Broadcom、CommScope RUCKUS Networks、Intel、MaxLinear、MediaTek、Qualcomm。2024年に2.33億台超、2028年までに21億台との出荷見通しを示した。 — [Wi-Fi Alliance ニュースリリース](https://wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-certified-7)、[Fierce Network](https://www.fierce-network.com/tech/wi-fi-alliance-unveils-wi-fi-certified-7)、[Wi-Fi CERTIFIED 7 Highlights (2024-01)](https://www.wi-fi.org/system/files/Wi-Fi_CERTIFIED_7_Highlights_202401.pdf)
- Wi-Fi Alliance は MLO を「複数リンクで同時にデータを送受信できる」機能と説明し、CEO は MLO を Wi-Fi 7 の目玉機能と位置づけた。 — [Wi-Fi CERTIFIED 7 Highlights](https://www.wi-fi.org/system/files/Wi-Fi_CERTIFIED_7_Highlights_202401.pdf)、[Fierce Network](https://www.fierce-network.com/tech/wi-fi-alliance-unveils-wi-fi-certified-7)
- Android（AOSP）は「MLO は Wi-Fi 7 の MLD にとって必須機能」と記載。 — [AOSP: Wi-Fi 7](https://source.android.com/docs/core/connect/wifi-7)
- **認証での必須／任意（矛盾あり）**：
  - Cisco：MLSR は全 AP MLD／non-AP MLD で必須。**EMLSR と STR は AP MLD で必須、non-AP MLD では任意**。 — [Cisco Blog](https://blogs.cisco.com/networking/wi-fi-7s-multi-link-operation-mlo-dissection-from-packets-to-performance)、[Cisco Live BRKEWN-2025](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2025/pdf/BRKEWN-2025.pdf)
  - 個人技術ブログ（mrncciew）：MLSR は AP・クライアントとも必須、**EMLSR は双方で任意**、STR は AP 必須・クライアント任意、NSTR は双方で任意。 — [mrncciew.com](https://mrncciew.com/2024/12/14/wi-fi-7-overview/)（Cisco の記述と EMLSR の AP 側要件で矛盾）
  - Techship：MLSR のみが必須で、EMLSR・MLMR-STR・EMLMR はすべて任意。 — [Techship blog](https://techship.com/blog/wi-fi-7-is-here-and-its-more-complicated-than-the-marketing-suggests-24/)（Cisco と矛盾）
  - Cisco Meraki：クライアントベンダーの多くは EMLSR か MLMR-STR のいずれかを実装し、**NSTR と EMLMR は Wi-Fi 7 では採用されていない**。Cisco Live 資料も EMLMR は Wi-Fi 7 認証に含まれないとする。 — [Meraki Wi-Fi 7 Technical Guide](https://documentation.meraki.com/MR/Wi-Fi_Basics_and_Best_Practices/Wi-Fi_7_(802.11be)_Technical_Guide)、[Cisco Live BRKEWN-2025](https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2025/pdf/BRKEWN-2025.pdf)
- 実機の実装状況：RTINGS の検証では、試験したルーターに EMLMR や STR-MLMR をサポートするものはなく、EMLSR は「単一無線を複数バンドで時分割し、パディング遅延・遷移遅延を伴う」方式と説明。 — [RTINGS「The Disappointing Truth About Wi-Fi 7」](https://www.rtings.com/router/learn/research/wifi-7-mlo)

**Wi-Fi 8（IEEE 802.11bn / UHR）**
- TGbn の活動は2023年11月に開始、**2025年7月時点で D1.0 が確定**。 — [Samsung Research ブログ](https://research.samsung.com/blog/IEEE-802-11bn-Ultra-High-Reliability-UHR-Wi-Fi-8)
- **P802.11bn D2.0 の WG レターバロット（LB296）は 2026-08-03 開始、2026-09-02 締切で可決**（賛成417、反対128、棄権15、投票母数705）。「D2.0 は PAR に適合していない」として反対投票を呼びかけた個人メンバーの投稿もあったが、投票は通過。 — [IEEE 802.11 WG メール](https://grouper.ieee.org/groups/802/11/email/stds-802-11/msg09527.html)、[IEEE 802.11 WG メール（結果）](https://ieee802.org/11/email/stds-802-11/msg09578.html)
- 今後の予定（TGbn 更新ページ上の計画値）：**D3.0 レターバロット 2027年1月、D4.0／初回 SA バロット 2027年5月、802.11 WG・802 EC 最終承認 2028年3月、RevCom・SASB 承認 2028年5月**。 — [TGbn Meeting Update](https://grouper.ieee.org/groups/802/11/Reports/tgbn_update.htm)
- Qualcomm・HPE も最終承認を2028年見込みとしている。HPE は「チップセットは2026年、一部コンシューマ機器はドラフト仕様ベースで2026年末〜2027年」と見通しを記載（予測）。 — [Qualcomm OnQ](https://www.qualcomm.com/news/onq/2025/07/wi-fi-8-advancing-wireless-through-ultra-high-reliability)、[HPE: What is Wi-Fi 8](https://www.hpe.com/us/en/what-is/wi-fi-8.html)
- **シームレスローミング（SMD）**：複数 AP をまたぐ単一のモビリティドメインで、旧接続を切る前に新接続を確立する make-before-break 方式。R&S は MLD と結びつけて「STA が最小の遅延・パケットロスで AP 間を移動できる」と説明。名称は Qualcomm が "Single Mobility Domain"、IEEE 作業文書が "Seamless Mobility Domain" と表記が異なる。 — [Qualcomm OnQ (2025-11)](https://www.qualcomm.com/news/onq/2025/11/wi-fi-8-technologies-powering-ultra-high-reliability)、[Rohde & Schwarz「In-depth overview of Wi-Fi 8」](https://www.rohde-schwarz.com/us/_258502.html)、[IEEE 802.11-25/1101r6（Seamless Roaming PDT）](https://mentor.ieee.org/802.11/dcn/25/11-25-1101-06-00bn-pdt-cr-mac-on-seamless-roaming-part-5.docx)
- SMD は client MLD の AP MLD 間の **リンク単位の段階的な移行（per-link transition）** も可能にする。 — [Wikipedia: Wi-Fi 8](https://en.wikipedia.org/wiki/Wi-Fi_8)
- 802.11be のマルチリンク枠組みは上位（multi-link）MAC と下位（link）MAC を分離しており、これを分散 AP に拡張してローミングを支援する構想が Wi-Fi 8 の初期提案にある。 — [arXiv 2303.10442「What Will Wi-Fi 8 Be?」](https://arxiv.org/pdf/2303.10442)
- その他の UHR 機能：**NPCA**（Non-Primary Channel Access：プライマリ20MHz がビジーでも他チャネルでアクセス）、**DSO**（Dynamic Subband Operation）、**DPS**（Dynamic Power Save：低能力／高能力モード切替による省電力）、Multi-AP 協調。 — [Rohde & Schwarz「In-depth overview of Wi-Fi 8」](https://www.rohde-schwarz.com/us/_258502.html)、[Qualcomm OnQ (2025-11)](https://www.qualcomm.com/news/onq/2025/11/wi-fi-8-technologies-powering-ultra-high-reliability)、[TGbn Specification Framework 24/0209r19](https://mentor.ieee.org/802.11/dcn/24/11-24-0209-19-00bn-specification-framework-for-tgbn.docx)
- 2026年のチュートリアル論文によれば、**「MLO coordination」は 11bn に含まれていない**（Co-TDMA は含まれる）。 — [arXiv 2606.13759](https://arxiv.org/pdf/2606.13759)
- Wi-Fi Alliance の Wi-Fi 8 認証：ABI Research 等は **2028年1月開始見込み**と報じ、2026年9月に北京・台北・カリフォルニアの3拠点で初の Wi-Fi 8 事前認証プラグフェストが開催されたとする。Keysight は「2028年初め」と記載。2027年12月とする二次資料もある（公式発表は未確認）。 — [ABI Research](https://www.abiresearch.com/market-research/insight/7788568-wi-fi-8-presents-both-lucrative-opportunit)、[Wi-Fi NOW](https://wifinowglobal.com/news-blog/wi-fi-8-standard-on-track-for-completion-in-1h2028-with-certification-scheduled-for-january-2028/)、[Keysight Blog](https://www.keysight.com/blogs/en/tech/automation-and-assurance/wi-fi-8-reliability-testing)

### Inferences
- 認証必須モードについては、Cisco の公式ブログと Cisco Live 資料が一致している「MLSR は全機器必須、EMLSR・STR は AP MLD 必須／non-AP MLD 任意、EMLMR・NSTR は Wi-Fi 7 認証では実質対象外」が最も整合的な読みだが、Wi-Fi Alliance のテストプラン原文（会員限定）で確認できていないため、最終レポートでは「二次資料による」と断るべき。
- 測定器特許の観点では、実機で普及しているのは **EMLSR（クライアント）と STR（AP・一部クライアント）** であり、EMLSR のリンク切替（パディング遅延・遷移遅延が最大256µsのマイクロ秒オーダー）と STR の複数バンド同時送受信が、測定器側に「複数 RF チェーンの同時シグナリング」と「µs 精度のタイミング測定」を要求する中核要因と考えられる。
- 802.11bn は2028年まで未確定のため、Wi-Fi 8 のマルチリンク関連（SMD ローミング、リンク単位移行）を対象とする測定器特許は2025〜2026年出願分がまだ公開途上（出願から18か月の公開ラグ）であり、現時点の検索では過少に見える可能性が高い。

### Gaps
- **IEEE SA Standards Board による 802.11be 承認の正確な日付**（「2024年9月」までしか確認できず。筆者の記憶では9月26日だが出典未確認）。
- **Wi-Fi CERTIFIED 7 発表の正確な日付**（2024年1月8日と推定されるが、Wi-Fi Alliance のリリース本文で日付を直接確認できていない）。
- **リンク再構成（ML Reconfiguration：リンクの追加・削除、AP removal）** の規格上の定義・手順は、今回の検索で出典付きの説明を得られなかった。
- Wi-Fi Alliance のテストプラン原文に基づく MLO モードの必須／任意区分、および Wi-Fi 7 認証のリリース区分（R1/R2）の内容は未確認（二次資料は相互に矛盾）。
- 802.11bn における EMLSR 拡張・デバイス内共存（in-device coexistence）・non-collocated AP MLD の扱いなど、マルチリンク固有の拡張項目の網羅的リストは得られなかった。
- `grouper.ieee.org` が取得不可だったため、TGbn タイムラインは検索要約経由の値であり、2027年1月の D3.0 バロットが予定どおり開始されるかは未確認。

---

## 2. MLO デバイスの試験の難しさと測定項目

### Takeaway
MLO は MAC 層機能であるため、従来の単一リンク・ノンシグナリング RF 試験だけでは検証できず、**複数バンド（2.4/5/6 GHz）で同時にシグナリング接続を張れる複数 RF チェーンの試験環境**と、モード（STR/EMLSR 等）や MRU の組合せ爆発への対応が必要になる。性能面では遅延の統計分布・スループット・RvR、規制面では 6 GHz・320 MHz の技術基準（日本は2023年12月22日改正）が測定要件を規定しているが、**EMLSR 遷移遅延やリンク別 EVM の具体的な測定手順を公開文書で示した資料は見つからなかった**。

### Cited Findings

**MLO 試験固有の難しさ（測定器ベンダーの見解）**
- 「特に MLO が主要機能である Wi-Fi 7 では、**複数の RF チェーンを提供する試験環境が不可欠**」。 — [Rohde & Schwarz プレスリリース（2024-02-06）](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html)
- R&S のセミナー「Wi-Fi 7 MLO – the devil is in the details – or how to test MLO」：MLO は略語から想像されるより多面的で扱いが難しく、実装遅延・相互接続性問題に対処するため **WFA プラグフェスト**が行われてきた。MLO の各モードと、リファレンスプラットフォーム実装に対する試験方法を扱う。 — [Rohde & Schwarz セミナーページ](https://www.rohde-schwarz.com/au/_251220-1597316.html)
- Keysight：MLO や Multiple RU などの機能は、**検証すべき構成・試験シナリオの数を増大させる**。試験技術者は AP と STA の相互作用と新機能の性能を実環境条件下で検証するため、**シグナリングをエミュレート**する必要がある。 — [Keysight E7515W 製品ページ](https://www.keysight.com/us/en/support/E7515W/uxm-wireless-connectivity-test-platform.html)、[Keysight「Everything You Need to Know About Wi-Fi 7」](https://www.keysight.com/dk/en/assets/7124-1010/white-papers/Everything-You-Need-to-Know-About-Wi-Fi-7.pdf)
- 4096-QAM（4K QAM）は理論上 **EVM −38 dB 以下**を要求する。 — [Keysight「Navigating Wi-Fi 7」](https://www.keysight.com/content/dam/keysight/en/doc/gate/white-papers/Navigating-Wi-Fi-7.pdf)
- LitePoint の Adam Smith 氏：MLO は「フロントエンドモジュール各社を悩ませている」。Keysight の技術者：MLO は既存試験、とりわけ**干渉系の試験に「異例の変更」**をもたらす。 — [RCR Wireless「The top testing challenges in 6 GHz Wi-Fi operation: Part 2」](https://www.rcrwireless.com/?p=211856)
- STR 動作では、あるリンクの送信が同一デバイスの別リンク受信機に回り込み受信を劣化させ、その程度は実装に大きく依存する（＝自己干渉／クロスリンク干渉の評価が必要になる根拠）。 — [US 12328750（USPTO）](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12328750)、[US 12425172（USPTO）](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12425172)
- フィールド検証は見かけより難しく、**エンドユーザー機器も試験機器も Wi-Fi 7 の全機能の一部しかサポートしていない**ものが多い（EXFO 寄稿）。 — [Lightwave「Wi-Fi 7 testing: technology overview and field challenges」](https://lightwaveonline.com/home/article/55305473/wi-fi-7-testing-technology-overview-and-field-challenges)
- EMLSR は単一無線を複数バンドで時分割するため、パディング遅延・遷移遅延が発生する（RTINGS）。規格上の EMLSR Padding Delay は最大256µs、Transition Delay は最大256µs（符号化値）。 — [RTINGS](https://www.rtings.com/router/learn/research/wifi-7-mlo)、[linux-wireless patchwork](https://patchwork.kernel.org/project/linux-wireless/patch/20250306062157.1185769-4-quic_ramess@quicinc.com/mbox)

**ネットワークモード（シグナリング）での RF 測定項目**
- Anritsu MT8862A のネットワークモードは、チップに実装されたデータリンク層プロトコルで DUT と接続を確立し、**送信電力・変調精度（EVM）・受信感度**などの RF TRX 特性を、データレート別制御で評価する。 — [Microwave Journal（Anritsu, 2023）](https://microwavejournal.com/articles/41108-anritsu-enhances-wlan-tester-network-mode-to-support-wi-fi-7)、[日刊工業新聞 企業リリース（アンリツ 2023-10-26）](https://www.nikkan.co.jp/releases/view/164295)
- Keysight E7515W は Wi-Fi 7 クライアント／AP の**シグナリング RF 試験とスループット試験**（4x4 MIMO、320 MHz）、Rate vs Range（RvR）試験、受信感度、DUT の OFDMA 解析を提供。 — [Keysight プレスリリース（Business Wire, 2024-02-13）](https://www.businesswire.com/news/home/20240213065621/en/Keysight-Launches-Wireless-Test-Platform-for-Wi-Fi-7)、[Keysight E7515W 製品ページ](https://www.keysight.com/us/en/product/E7515W/uxm-wireless-connectivity-test-platform.html)
- R&S はシグナリング（R&S CMW と DUT 間の通信）とパケットデータ伝送に基づく WLAN 試験の構成をアプリケーションノートで解説している（従来世代の手法の基礎）。 — [R&S アプリケーションノート 1C107](https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/dl_application/application_notes/1c107/1C107_2e_WLAN_SignalingData_TestConfig.pdf)

**性能試験（スループット・遅延・RvR）と業界テストプラン**
- Spirent は、Wi-Fi Alliance の **Wi-Fi 7 Device Metrics Test Plan** が平均片方向遅延だけでなく遅延の詳細な統計分布を求めていることを受け、OCTOBOX が遅延の全統計分布を報告するとしている。Spirent の技術者は同テストプランを策定した WFA タスクグループを主導。 — [Spirent ブログ](https://www.spirent.com/blogs/putting-advanced-wi-fi-7-features-to-the-test)、[Wi-Fi Alliance: Wi-Fi Device Metrics v1.0](https://www.wi-fi.org/system/files/Wi-Fi_Device_Metrics_v1.0.pdf)
- Broadband Forum **TR-398 Issue 4** は Issue 3 の機能に加え Wi-Fi 7 の試験ケースを追加。Candela の Issue 4 対応ページは主要試験として **「6.5.6 MLO (eMLSR)」** を挙げる。Allion は Issue 4 を MLO 等のより厳しい性能指標を含むものと説明し、仕様発行を「2026年Q3見込み」としていた（発行済みかは未確認）。合否基準は Broadband Forum が策定・精緻化中との記述もある。 — [Candela: TR-398 Issue 4](https://candelatech.com/lf_tr398_testing_issue_4.php)、[Candela スライド（2024-04-22）](https://candelatech.com/pdfs/TR-398-Issue-4-slides-april-22-2024.pdf)、[Allion](https://www.allion.com/?p=42677)、[WBA（Alethea WiCheck）](https://wballiance.com/tr-398-issue-4-support-in-wicheck-from-alethea/)
- Wireless Broadband Alliance は Ruckus R770 AP と Intel BE200 搭載クライアントで eMLSR のエンタープライズ・フィールドトライアルを実施し報告書を公開。 — [WBA Wi-Fi 7 Phase 2 MLO Enterprise Field Trials Report](https://tmt.knect365.com/media/82d63d8e/WBA-Wi-Fi-7-Phase2-MLO-Enterprise-Field-Trials-Report-ATT-Ruckus-Intel-v1.0.0-FInal-5da9cf04cfc8eff5bab7a5347dd30ee2.pdf)
- Cisco のラボ試験では、STR MLO の Wi-Fi 7 は Wi-Fi 6 比でスループットが47%増加（Cisco 自身の測定）。 — [Cisco Blog](https://blogs.cisco.com/networking/wi-fi-7s-multi-link-operation-mlo-dissection-from-packets-to-performance)
- UNH-IOL は TR-398 等の Wi-Fi 性能テストプランを公開（Issue 3 は 802.11n/ac/ax AP 向け）。 — [UNH-IOL Test Plans](https://iol.unh.edu/testing/mobile/wifi/test-plans)

**OTA 試験**
- 2025年4月、MVG と Anritsu は MVG のマルチプローブ OTA システムと MT8862A を組み合わせた Wi-Fi 7 OTA 測定ソリューションを発表。**TRP（全放射電力）・TIS（全等方感度）**等を測定。 — [everything RF（2025）](https://www.everythingrf.com/news/details/20227-anritsu-and-mvg-collaborate-to-deliver-high-performance-wi-fi-7-ota-measurement-solution)、[Wireless Design Online（2025-04-24）](https://www.wirelessdesignonline.com/doc/anritsu-mvg-collaborate-ieee-be-wi-fi-ota-measurement-solution-0001)

**認証・相互接続性**
- Wi-Fi CERTIFIED 7 の認証テストベッドは Broadcom、CommScope RUCKUS、Intel、MaxLinear、MediaTek、Qualcomm の機器で構成。 — [Wi-Fi Alliance](https://wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-certified-7)

**規制（日本）**
- 総務省は **2023年12月22日**、IEEE 802.11be（Wi-Fi 7）および **320MHz 幅**通信を可能とする技術基準・告示の改正を公布・即日施行。同時に 6GHz 帯 LPI モードでの子機間通信の解禁等も実施。告示時点で 802.11be はドラフト段階だった。6GHz 帯無線LAN 自体は2022年9月2日に解禁済み。 — [ITmedia PC USER（2023-12-22）](https://www.itmedia.co.jp/pcuser/spv/2312/22/news133.html)、[ITmedia PC USER（2022-09-02）](https://www.itmedia.co.jp/pcuser/articles/2209/02/news169.html)
- 総務省資料：6GHz 帯に新たに320MHz 幅チャネルを2つ規定し、総電力量が現行制度と同等となるよう出力・帯域外漏えい電力の値を見直した（干渉量が既存160MHz チャネル等と同等以下となる値）。 — [総務省資料](https://www.soumu.go.jp/main_content/000918948.pdf)、[総務省 報道資料（意見募集）](https://www.soumu.go.jp/menu_news/s-news/01kiban12_02000143.html)
- TELEC は「6GHz帯小電力データ通信システムの特性試験方法」（5,925MHz 超 6,425MHz 以下）を公開。TÜV Rheinland Japan は、これに **320MHz 帯域幅と端末間通信機能の試験を追記した仮の試験手順書（JRFT 24-001、2024-08-08版）** を公開している（TÜV の文書であり、総務省／TELEC の正式試験方法ではない）。 — [TELEC mt79](https://www.telec.or.jp/services/tech/files/mt79.pdf)、[TÜV Rheinland Japan JRFT 24-001](https://origin.tuv.com/content-media-files/japan/pdfs/1190-telecom-and-radio-for-japan/download/tuv-rheinland-jp-2-1-81_20240808.pdf)

**規制（欧州）**
- 6 GHz WAS/RLAN の整合規格は **ETSI EN 303 687**、現行版は V1.1.1（2023年6月）。コンサルティング会社の解説によれば、2025年5月15日付で実施決定 (EU) 2025/893 により EU 官報に掲載。5 GHz（5150–5350／5470–5725 MHz）は EN 301 893 が対象で、V2.2.1 は V2.1.1 からの大幅改訂。 — [IB-Lenhardt: ETSI EN 303 687](https://ib-lenhardt.com/kb/glossary/etsi-en-303-687)、[ETSI EN 303 687 V1.1.1（PDF）](https://www.etsi.org/deliver/etsi_en/303600_303699/303687/01.01.00_20/en_303687v010100a.pdf)、[Eurofins 資料（EN 301 893）](https://www.we-online.com/files/pdf1/funknormen301893_eurofins.pdf)
- **矛盾あり**：同じ IB-Lenhardt のページ群で、「320 MHz チャネル・パンクチャリング・MLO などの Wi-Fi 7 機能はこの版の ETSI 規格では規定されていない」とする記述と、「最大320 MHz のチャネル帯域幅を許容する」とする記述が併存。ETSI 原文での確認が必要。 — [IB-Lenhardt（EN）](https://ib-lenhardt.com/kb/glossary/etsi-en-303-687)、[IB-Lenhardt（JP）](https://ib-lenhardt.com/jp/kb/glossary/etsi-en-303-687)

### Inferences
- 公開資料から整理できる MLO 関連の測定項目は、(1) リンク別の送信特性（電力・EVM・スペクトラムマスク）と受信特性（PER／感度）をシグナリング接続下で測る RF 試験、(2) STR 時のクロスリンク自己干渉下での受信感度劣化（デセンス）評価、(3) EMLSR のリンク切替タイミング（パディング／遷移遅延の申告値どおりに動作するか）、(4) MLO スループット・遅延分布・RvR、(5) OTA（TRP/TIS）、(6) 相互接続性（プラグフェスト／認証）、(7) 各国電波法規の適合試験、の7類型。(2)(3) は測定手順の公開情報が乏しく、**特許出願による差別化余地が大きい領域**と推測される。
- 規制適合試験（日本の技適、EU RED）は基本的に**リンク（バンド）単位の RF 特性**を規定しており、MLO という MAC 機能そのものを直接試験対象にはしていないと読める（TÜV の仮手順書が追記したのも「320MHz 帯域幅」と「端末間通信」）。したがって MLO 固有の測定ニーズは、規制よりも **R&D 検証・認証（WFA）・性能ベンチマーク（TR-398）** の文脈で生じていると考えられる。
- 「複数 RF チェーンの同時シグナリング」が MLO 試験の前提であることから、測定器特許は「1台の筐体内で複数の独立した送受信チャネルを同期制御する構成」や「複数テスタの同期連携」の形で現れやすいと推測される。

### Gaps
- **EMLSR リンク切替／遷移遅延を測定器で測る具体的手順**、および **MLO 接続下でのリンク別 EVM 測定手順**を示す公開アプリケーションノート・白書は見つからなかった（R&S のセミナーは概要のみ確認。本文・録画は未確認）。
- Wi-Fi Alliance の Wi-Fi 7 テストプラン（MLO 試験ケースの内容）は会員限定とみられ、内容は未確認。
- ETSI EN 300 328（2.4 GHz）への MLO／Wi-Fi 7 の影響、EN 301 893 V2.2.1 の官報掲載状況は確認できなかった。EN 303 687 の改訂版（320 MHz 対応）の有無・状況も未確認。
- 日本の技術基準適合証明における 320MHz／MLO 対応の**正式な**特性試験方法（TELEC mt79 の改訂状況、総務省告示の別表）は未確認。
- TR-398 Issue 4 が正式発行済みかどうか、MLO 試験の合否基準は未確認。
- NSTR 自己干渉の定量的試験方法（許容リーク量など）の出典は得られなかった。

---

## 3. MLO 対応の測定器（ベンダー別の対応状況と発表時期）

### Takeaway
Wi-Fi 7 対応自体は各社とも2021〜2024年に発表済みだが、**「MLO 試験」を製品機能として明示しているのは R&S CMX500（MLO サポート）、LitePoint IQxel-MX（MLO／マルチチャネルのアーキテクチャ対応）、Spirent OCTOBOX（MLO デモ）、Candela LANforge（eMLSR 2リンクまで）** であり、Anritsu MT8862A と Keysight E7515W については今回の検索では MLO 固有の試験機能を明示する一次資料を確認できなかった。2025年9月以降は各社が Wi-Fi 8（802.11bn）対応を相次ぎ発表している。

### Cited Findings

**Anritsu：ワイヤレスコネクティビティテストセット MT8862A**
- **2023年10月26日**：Wi-Fi 7（IEEE 802.11be）の信号品質をネットワークモードで評価できるオプションを開発・販売開始（同社はネットワークモードでの Wi-Fi 7 評価対応を業界初と主張）。送信電力・変調精度・受信感度などの RF TRX 特性を評価。リリースでは MLO を Wi-Fi 7 の新技術として説明しているが、**MLO 固有の試験項目は明記されていない**。 — [日刊工業新聞 企業リリース](https://www.nikkan.co.jp/releases/view/164295)、[everything RF](https://www.everythingrf.com/news/details/17448-anritsu-adds-optional-support-for-the-wi-fi-7-standard-to-its-mt8862a-wireless-connectivity-test-set)、[Microwave Journal](https://microwavejournal.com/articles/41108-anritsu-enhances-wlan-tester-network-mode-to-support-wi-fi-7)
- **2024年10月**：Wi-Fi 7 の 2x2 MIMO 機器の RF TRX 特性をネットワークモードで評価するオプションを追加（2.4/5/6 GHz、320 MHz チャネル対応）。 — [Wireless Design Online（2024-10-24）](https://www.wirelessdesignonline.com/doc/anritsu-enhances-wlan-tester-to-support-wi-fi-x-mimo-0001)、[Electronic Specifier](https://electronicspecifier.com/wireless/anritsu-enhances-wlan-tester-to-support-wi-fi-7-2x2-mimo)
- **2025年4月**：MVG のマルチプローブ OTA システムと組み合わせた Wi-Fi 7 OTA 測定ソリューション（TRP/TIS）を発表。 — [everything RF](https://www.everythingrf.com/news/details/20227-anritsu-and-mvg-collaborate-to-deliver-high-performance-wi-fi-7-ota-measurement-solution)
- **2026年10月15日**：Wi-Fi 8（IEEE 802.11bn）および Bluetooth LE の RF 評価オプションを発表（ソフトウェアオプションで既存 MT8862A に追加可能、ネットワークモードと OTA に対応、320 MHz・4096-QAM）。**このリリースにも MLO への言及は確認できなかった**。 — [Anritsu ニュースリリース（2026-10-15）](https://www.anritsu.com/en-us/test-measurement/news/news-releases/2026/2026-10-15-us01)
- Anritsu の2026年2月の投資家向け資料には、Wi-Fi 7 を MLO（マルチリンク）・Multi-RU の有無で対比する WLAN 規格トレンドのスライドがあり MT8862A と関連づけられている（トレンド説明であり製品機能の発表ではない）。 — [Anritsu IR 資料（2026-02-06）](https://dl.cdn-anritsu.com/en-en/about-anritsu/ir/other-materials/fy2025/260206-01e.pdf)

**Keysight：E7515W UXM Wireless Connectivity Test Platform**
- **2024年2月13日**発表。Wi-Fi 7 デバイス向けネットワークエミュレーションで、**シグナリング RF 試験とスループット試験**（4x4 MIMO、320 MHz）を提供。数百台のクライアントを同時エミュレート可能。E7515B UXM 5G と同一ハードウェアアーキテクチャで、Wi-Fi／セルラー共存試験、FWA 機器試験にも対応。 — [Business Wire（2024-02-13）](https://www.businesswire.com/news/home/20240213065621/en/Keysight-Launches-Wireless-Test-Platform-for-Wi-Fi-7)、[Keysight 製品ページ](https://www.keysight.com/us/en/product/E7515W/uxm-wireless-connectivity-test-platform.html)、[RCR Wireless（2024-02-16）](https://rcrwireless.com/20240216/test-and-measurement/test-and-measurement-keysight-launches-wi-fi-7-test-platform)
- 日本では2024年5月に展示され、1台で Wi-Fi ステーション／AP 双方のテストに対応、周波数レンジ 380MHz〜7.125GHz、4096-QAM 対応と報じられた。 — [EE Times Japan（2024-05-30）](https://eetimes.itmedia.co.jp/ee/articles/2405/30/news120.html)
- 製品ページは「MLO や Multiple RU などの機能が検証すべき構成・試験シナリオ数を増やす」と述べるが、**STR／EMLSR 等どの MLO モードを試験できるかは検索結果からは確認できなかった**（データシートは2025-10-27付で存在）。 — [Keysight E7515W サポートページ](https://www.keysight.com/us/en/support/E7515W/uxm-wireless-connectivity-test-platform.html)、[Keysight データシート（日本語サイト）](https://www.keysight.com/jp/ja/assets/3123-1873/data-sheets/E7515W-UXM-Wireless-Connectivity-Test-Platform.pdf)

**Rohde & Schwarz：CMX500 / CMP180**
- **2024年2月6日**（MWC 2024 向けプレスリリース）：ワンボックステスタ **R&S CMX500 に Wi-Fi 7 試験機能**（シグナリング）を追加、5G／Wi-Fi オフロード試験も1台で可能。**CMP180** は MLO を念頭に複数 RF チェーンを提供し、ループバックで 480 MHz の WLAN 波形（Wi-Fi 8 候補）を検証可能、2台組合せで 4x4 MIMO AP を試験可能。 — [R&S プレスリリース（2024-02-06）](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html)
- R&S の韓国向けセミナー資料（2024年）は、CMX500 が 2.4/5/6 GHz 全チャネルで Wi-Fi 7 まで対応し、**OFDMA マルチユーザーと MLO をサポート**、AP／STA のいずれもエミュレート可能と記載。 — [R&S MTSK2024 資料](https://cdn.rohde-schwarz.com/kr/downloads_31/MTSK2024_07_Wi-Fi_technologies_and_solution.pdf)
- 2023年2月：R&S と Broadcom が、Broadcom の Wi-Fi 7 AP チップセットの生産試験向けに CMP180 を検証。 — [R&S プレスリリース（2023-02）](https://www.rohde-schwarz.com/au/_229356-1331905.html)
- **2025年11月19日**：Broadcom の次世代 Wi-Fi 8 チップセットの試験・検証で協業（CMP180：最大8 GHz、帯域幅最大500 MHz、独立2チャネル＝2×VSA／2×VSG、4x4 MIMO）。**2026年3月5日**：Qualcomm が CMP180 で Wi-Fi 8 プラットフォームの 5x5 MIMO を検証。 — [R&S プレスリリース（Broadcom）](https://www.rohde-schwarz.com/in/_229356-1596293.html)、[R&S プレスリリース（Qualcomm, 2026-03-05）](https://www.rohde-schwarz.com/uk/about/news-press/all-news/rohde-schwarz-enables-rapid-validation-of-next-gen-wi-fi-8-networking-platforms-including-5x5-mimo-capabilities_229356-1611946.html)
- R&S の製品位置づけ：CMX500 は「Wi-Fi 7 および Wi-Fi 8 をシグナリングモードで試験するマルチチャネル・マルチテクノロジーのワンボックステスタ」、CMP180 は R&D・検証・生産向けノンシグナリング。 — [R&S「Wi-Fi 8 testing」](https://www.rohde-schwarz.com/uk/_258504.html)

**LitePoint（Teradyne 傘下）：IQxel-MX ほか**
- **2021年9月14日**：Wi-Fi 7（802.11be）向け試験システム **IQxel-MX** を発表。対象機能として 320 MHz、4K QAM、最大16 MIMO ストリーム、**multi-link operation**、2.4/5/6 GHz を挙げる。 — [Microwave Journal](https://microwavejournal.com/articles/36760-litepoint-announces-iqxel-mx-test-system-for-wi-fi-7)、[RCR Wireless（2021-09-17）](https://www.rcrwireless.com/20210917/network-infrastructure/wi-fi/litepoint-launches-wi-fi-7-test-system)
- ブロシュア：**「マルチリンク／マルチチャネル（MLO）および共存試験のアーキテクチャサポートにより外部部品が不要」**（内蔵コンバイナ）。**IQfact+** はテスタと DUT の双方を制御するターンキー試験ソフトで、主要チップセット別の試験ソリューションを多数提供。 — [IQxel-MX Brochure（2025-05版）](https://www.litepoint.com/wp-content/uploads/2023/04/IQxel-MX-Brochure-051625.pdf)、[IQxel-MX Brochure（2021-08版）](https://www.litepoint.com/wp-content/uploads/2021/08/IQxel-MX-Brochure-081721-web.pdf)
- Broadcom は Wi-Fi 7 チップ搭載 AP の検証に IQxel-MX を採用、NETGEAR も Wi-Fi 7 製品の性能確認に採用（Teradyne の IR サイトで発表）。 — [Teradyne IR（Broadcom）](https://investors.teradyne.com/news/litepoint-collaborates-with-broadcom-to-ensure-performance-and-accelerate-verification-of-new-wi-fi-7-chips/d075c452-3eec-48c5-b151-45dd783049f0)、[Teradyne IR（NETGEAR）](https://investors.teradyne.com/news/netgear-selects-litepoint-to-ensure-performance-of-next-generation-wi-fi-7-products/8d402f78-8482-404f-911a-c7889fc47ea8)
- **2025年9月16日**：IQxel-MX での **Wi-Fi 8（802.11bn）試験サポート**を発表（即日提供）。その後 Qualcomm（CES 2026 で PHY レベル検証達成を公表）、MediaTek と Wi-Fi 8 で協業。 — [Business Wire（2025-09-16）](https://www.businesswire.com/news/home/20250916120769/en/LitePoint-Announces-Innovative-Test-Solution-for-Wi-Fi-8)、[Nasdaq（Qualcomm）](https://www.nasdaq.com/press-release/litepoint-accelerates-wi-fi-8-innovation-qualcomm-technologies-through-advanced)、[Nasdaq（MediaTek）](https://www.nasdaq.com/press-release/litepoint-and-mediatek-join-forces-accelerate-new-era-ultra-high-reliability-wireless)

**NI（National Instruments）**
- PXIe-5842（第3世代 VST）は 802.11be・320 MHz・MCS 13 で **EVM −52 dB 未満**。18スロット PXI シャーシで最大4台を同期可能。ソフトは **RFmx WLAN**（802.11a/b/g/j/p/n/ac/ax/be の信号生成・解析）。NI は MLO を「複数バンドで同時に伝送し、スループット・信頼性を高め遅延を下げる」機能と説明するが、**MLO を明示的に試験する機能の記載は確認できなかった**（PA/FEM 等の部品・ノンシグナリング評価が中心）。 — [NI: Wi-Fi PA/FEM 標準準拠検証](https://www.ni.com/en/solutions/semiconductor/mixed-signal-ic-validation/wi-fi-6-test-reference-architecture.html)、[NI: PXIe-5842](https://ni.com/en/shop/wireless-design-test/vector-signal-transceivers/what-is-vst/pxie-5842-third-gen-vst.html)、[NI Perspectives: Wi-Fi 7](https://ni.com/en/perspectives/wi-fi-7-increased-speed-and-data-rates-mean-more-test-challenges.html)

**Spirent（OCTOBOX。octoScope 由来の製品ラインと理解しているが買収経緯は今回出典未確認。2025年10月以降 Keysight 傘下）**
- **2023年10月16日**：OCTOBOX テストベッドに Wi-Fi 7 の包括的サポートを追加（SCTE Cable-Tec Expo 2023 で初公開、既存顧客にアップグレードパス）。 — [Business Wire（2023-10-16）](https://www.businesswire.com/news/home/20231016625948/en)、[Microwave Journal](https://www.microwavejournal.com/articles/40973-spirents-industry-leading-octobox-solution-adds-comprehensive-support-for-wi-fi-7-testing)
- Spirent は「OCTOBOX Wi-Fi 7 Demonstration: Multi-Link Operation (MLO) and Puncturing」という動画デモを公開。Wi-Fi 7 対応の AP・STA 試験用計測器 **OCTOBOX STApal-7** のデータシートも存在。 — [Spirent 動画](https://www.spirent.com/assets/video-octobox-wi-fi-7-demonstration-multi-link-operation-mlo-and-puncturing)、[Spirent STApal-7 データシート](https://www.spirent.com/assets/datasheet-octobox-stapal-7)
- **2024年9月17日**：Wi-Fi 7 の AP・デバイス・メッシュ向けの構成済み自動テストベッドを追加。**2025年4月29日**：Wi-Fi 6/6E/7 クライアントステーションの性能試験を自動化する STA Automation Package を発表。 — [Business Wire（2024-09-17）](https://www.businesswire.com/news/home/20240917700823/en/Spirent-Expands-Wi-Fi-Testing-Solutions-Unveiling-New-Capabilities-and-Benefits-for-ISPs-and-Beyond)、[Business Wire（2025-04-29）](https://www.businesswire.com/news/home/20250429883735/en)
- **2025年10月15日**：Keysight が Spirent Communications の買収を完了（総額約11.6億ポンド）。Spirent の高速イーサネット・ネットワークセキュリティ・RF チャネルエミュレーション事業は Viavi へ売却。OCTOBOX STA Automation Package は現在 Keysight のサイトに製品として掲載されている。 — [Business Wire（2025-10-15）](https://www.businesswire.com/news/home/20251015993071/en/Keysight-Technologies-Completes-Acquisition-of-Spirent-Communications-PLC)、[Keysight: OCTOBOX STA Automation Package](https://www.keysight.com/es/en/product/OB5STA7SA/octobox-sta-automation-package.html)

**Candela Technologies（LANforge）**
- Wi-Fi 7 トラフィックジェネレータは Intel BE200（トライバンド 2x2）や MediaTek MT7996（4x4）無線を搭載。BE200 ベースのステーションは **eMLSR をサポートするが最大2リンクまで、MLO MLMR は非サポート**、BE200 1枚につき1ステーション。 — [Candela CT523c 製品ページ](https://wws.candelatech.com/product/ct523c-8w7i-2w7m4-10g-cu)、[Candela CT523c-16w7i](https://wws.candelatech.com/product/ct523c-16w7i-10g-cu)
- TR-398 Issue 4 対応パッケージに「6.5.6 MLO (eMLSR)」試験を含む。初期のページでは MLO を「将来対応」としていた。 — [Candela: TR-398 Issue 4](https://candelatech.com/lf_tr398_testing_issue_4.php)、[Candela: WiFi 7](https://candelatech.com/wifi_7.php)
- Adtran と Wi-Fi 7 自動試験で協業（初期試験で 8.3 Gbit/s 超のスループットを報告）。 — [Fibre Systems](https://fibre-systems.com/article/adtran-candela-advance-wi-fi-7-adoption-modular-testing)

### Inferences
- 製品タイプは (a) **シグナリング（ネットワークモード）RF テスタ**：Anritsu MT8862A、Keysight E7515W、R&S CMX500、(b) **ノンシグナリング（R&D〜生産）RF テスタ**：LitePoint IQxel-MX、R&S CMP180、NI PXIe-5842＋RFmx、(c) **性能／トラフィック試験テストベッド**：Spirent（現 Keysight）OCTOBOX、Candela LANforge、の3系統に分かれる。MLO は MAC 機能なので本質的に (a)(c) の領域で試験対象となり、(b) は「複数バンド同時の信号生成・解析」というハード構成面で MLO に対応している、と整理できる。
- 特許調査での出願人名寄せ上の注意：LitePoint の出願は「LitePoint Corporation」（親会社 Teradyne）名義、OCTOBOX 関連は「octoScope」「Spirent Communications」名義で、2025年10月以降は Keysight に帰属が移っている可能性がある。Keysight は UXM（シグナリング）と OCTOBOX（性能テストベッド）の両方を持つ立場になった。
- Anritsu と Keysight については「MLO 試験機能が無い」ことが確認されたわけではなく、**公開プレスリリース／検索可能な要約で明示が見つからなかった**という状態。製品紹介資料（Product Introduction）やデータシート本文での確認が必要。
- 2025年9月（LitePoint）→2025年11月（R&S）→2026年10月（Anritsu）と Wi-Fi 8 対応発表が続いており、測定器特許も Wi-Fi 8（UHR）を明示する出願へ移行しつつあると推測される。

### Gaps
- **Anritsu MT8862A が MLO（複数リンク同時接続、EMLSR/STR）のネットワークモード試験をサポートするか、その発表時期**：一次資料で確認できず。
- **Keysight E7515W がサポートする MLO モード（STR／EMLSR／リンク数）**：データシート本文を取得できず未確認。
- **LitePoint IQxel-MW 7G** の MLO 対応状況・発表日は今回調査できなかった。IQfact+ の MLO 固有のテスト項目も未確認。
- R&S CMX500 の MLO シグナリング機能の初出時期（2024年2月の発表時点で MLO を含んでいたか）と対応モードの詳細は未確認。
- Spirent が octoScope を買収した時期・経緯、NI が Emerson 傘下である点は、今回の検索では出典を取得していない（名寄せ時に要確認）。
- Candela の MT7996 側ステーションでの STR MLO 対応、2026年のリリースノートは確認できず。

---

## 4. 特許検索：分類コード・検索戦略と、Wi-Fi 7／MLO 特許出願の統計

### Takeaway
MLO 測定器特許は「MLO プロトコル側の分類（H04W 76/15、H04W 84/12 等）」と「試験・監視側の分類（H04W 24/06・24/08、H04L 43/50、H04B 17/00 系）」の**掛け合わせ**で探すのが適切で、プロトコル特許の海（Wi-Fi 7 全体で数千ファミリー）から試験系を切り出す必要がある。公開されている Wi-Fi 7 特許ランキング（GreyB、LexisNexis、Patsnap）はいずれも Huawei を首位とし、上位は LG・Intel・Qualcomm・MediaTek 等のチップ／端末ベンダーで占められ、**測定器ベンダーはどのランキングにも登場しない**。

### Cited Findings

**分類コード（確認できた範囲）**
- **H04W 24/00**：Supervisory, monitoring or testing arrangements（監視・モニタリング・試験の構成）。 — [Google Patents US8116758 の分類表示](https://patents.google.com/patent/US8116758)
- **H04W 24/06**：CPC「Testing, supervising or monitoring using simulated traffic」／IPC「Testing using simulated traffic」（模擬トラフィックを用いた試験）。この分類には、アッテネータとトラフィックジェネレータでローミング・レンジ試験時のデバイス移動を模擬する特許などが含まれる。 — [Google Patents US8116758](https://patents.google.com/patent/US8116758)、[WIPO IPC スキーム H04W（2018.01）](https://wipo.int/ipc/itos4ipc/ITSupport_and_download_area/20180101/pdf/scheme/full_ipc/en/h04w.pdf)
- **H04W 24/08**：IPC「Testing using real traffic」（実トラフィックを用いた試験）[2009.01]。 — [WIPO IPC スキーム H04W](https://wipo.int/ipc/itos4ipc/ITSupport_and_download_area/20180101/pdf/scheme/full_ipc/en/h04w.pdf)
- **H04W 76/15**：Setup of multiple wireless link connections（複数無線リンク接続のセットアップ。上位は H04W 76/10 Connection setup）。Wi-Fi の multi-link setup 関連特許の多くがここに分類される。 — [Google Patents US12144044](https://patents.google.com/patent/US12144044)、[USPTO Official Gazette US 12,342,403](https://patentsgazette.uspto.gov/week25/OG/html/1535-4/US12342403-20250624.html)、[Google Patents US11991764](https://patents.google.com/patent/US11991764)
- **WLAN 試験特許での分類の実使用例**：
  - 米国出願公開 US 2020/0162188「WLAN Testing Using an RF Abstraction Layer」の調査分野は **H04W 24/08；H04W 24/06；H04W 84/12；H04L 43/50**。 — [uspto.report](https://uspto.report/patent/app/20200162188)、[US11539454（PDF）](https://patentimages.storage.googleapis.com/1c/dc/e9/bb89c3b7bc4388/US11539454.pdf)
  - US 12,137,383 B2「Measuring channel performance in wireless local area networks」（British Telecommunications、2024年11月登録）：H04W 36/06；**H04W 24/08**；H04W 36/08；**H04W 84/12**。 — [USPTO Official Gazette](https://patentsgazette.uspto.gov/week45/OG/html/1528-1/US12137383-20241105.html)
  - EP 4055891 B1（無線 AP）：**H04L 43/50**（EP）、H04W 24/08（US）。 — [EPO GPI](https://data.epo.org/gpi/EP4055891B1)
- 分類定義の公式参照先：USPTO の CPC スキーム／定義（H04W、H04B）、CPC 公式スキーム PDF、JPO の H04W 定義（英語）、CPC→IPC コンコーダンス。 — [USPTO CPC scheme H04W](https://www.uspto.gov/web/patents/classification/cpc/html/cpc-H04W.html)、[CPC 公式 scheme-H04W.pdf](https://www.cooperativepatentclassification.org/sites/default/files/cpc/scheme/H/scheme-H04W.pdf)、[USPTO CPC Definition H04B](https://www.uspto.gov/web/patents/classification/cpc/html/defH04B.html)、[JPO H04W Definition](https://www.jpo.go.jp/support/general/searchportal/cgi-bin/search-portal/narabe_tool/htmlen_def/H04W.htm)、[USPTO CPC→IPC コンコーダンス H04W](https://www.uspto.gov/web/patents/classification/cpc/html/conH04Wtoipc.html)

**MLO 測定器特許の探索に関する観察**
- 「multi-link」「tester」「device under test」と測定器ベンダー名（Rohde & Schwarz／LitePoint／Anritsu／Keysight）を組み合わせた Web 検索では、**試験装置の特許は1件もヒットせず**、上位はすべて MLO プロトコル動作の特許（EMLMR、MLD セットアップ、TDLS、モバイル AP MLD 等）だった。 — [US 12490121](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12490121)、[US 12120760](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12120760)、[US 12672184](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12672184)

**Wi-Fi 7／MLO 特許の統計・ランキング**
- **GreyB（2025年1月公表、対象：2016年1月〜2024年12月出願）**：約11,500件の特許、約3,000ファミリーを分析。国別では米国が約1,300ファミリーで中国の786を上回る。 — [PR Web（GreyB）](https://www.prweb.com/releases/wifi-7-patent-landscape-analysis-by-greyb-huawei-qualcomm-mediatek-and-lg-competing-to-lead-302353076.html)、[R&D World](https://www.rdworldonline.com/the-u-s-leads-with-1300-wi-fi-7-patent-families-outpacing-chinas-786/)、[Telecoms.com](https://telecoms.com/wifi/the-us-is-leading-the-wifi-7-patent-race)
- **GreyB（データ〜2025年3月）**：Wi-Fi 7 関連ファミリー数は Huawei 648、LG 620、Intel 397、Qualcomm 323、MediaTek 213。Huawei・Qualcomm・LG・MediaTek・Intel の上位5社で全体の50%。（別の要約では Huawei 636、Intel 398 とする数値もあり、時点・集計差とみられる） — [GreyB: WiFi 7 patents](https://insights.greyb.com/wifi-7-patents/)、[ip fray](https://ipfray.com/new-study-huawei-leads-wifi-7-sep-ownership-ericsson-sole-european-patentee/)
- **GreyB の SEP 分析**：IEEE に宣言された Wi-Fi 7 特許ファミリーは **368、未宣言が 3,848**。宣言を行ったのは6社のみ。別の集計として「Wi-Fi 7 の314ファミリー中 149 が core SEP」。宣言データは IEEE の特許データベース由来。（2つの数値は方法論・時点が異なる別集計） — [ip fray](https://ipfray.com/?p=2606)、[ip fray（同記事）](https://ipfray.com/new-study-huawei-leads-wifi-7-sep-ownership-ericsson-sole-european-patentee/)
- **GreyB（Wi-Fi 6 & 7 ランドスケープ）**：特定された 10,622 ファミリーのうち Wi-Fi 7 が 6,751、Wi-Fi 6 が 3,871。 — [GreyB: Wi-Fi 6 & Wi-Fi 7 Patent Landscape](https://insights.greyb.com/wi-fi-6-and-wi-fi-7-patent-landscape/)
- **LexisNexis「Who Is Leading the Wi-Fi 7 Patent Race in 2026?」（2026年、トップ30）**：首位は Huawei、上位5社は Huawei・LG Electronics・Intel・Qualcomm・MediaTek。Wi-Fi 6→7 で最も順位を上げたのは Xiaomi、Intel・Sony・Canon も順位上昇。Sony は Wi-Fi 7 で第8位。IPlytics プラットフォーム上で LexisNexis Classification AI を用い未宣言の Wi-Fi 関連ファミリーを特定。**宣言の約92%は個別特許を特定しない包括（blanket）宣言**。ゲート付き資料で、具体的な件数・シェアは非開示（順位のみ）との指摘あり。 — [LexisNexis Wi-Fi Report 2026](https://www.lexisnexisip.com/wi-fi-report-2026/)、[Sisvel Insights（2026-03-26）](https://www.sisvel.com/insights/wi-fi-7-leaders-back-sisvel-pool-research-shows/)、[LexisNexis サポート記事（未宣言 Wi-Fi 7 特許の追加）](https://support.lexisnexisip.com/hc/en-us/articles/48465434873363-Wi-Fi-Technology-Package-Update-Addition-of-Undeclared-Wi-Fi-7-Patents)
- 2026年3月の報道：Wi-Fi 7 の普及に伴い Wi-Fi 規格特許の権利行使・紛争が増加（LexisNexis データに基づくレポート）。 — [MLex](https://www.mlex.com/mlex/articles/2454467/wi-fi-7-rollout-drives-surge-in-patent-disputes-report-says)
- **Patsnap（データカットオフ 2026-07-31）**：Wi-Fi 7 のコーパスは 6,568 ファミリー、成長期にあり直近の複数年で出願が252%増。公開ラグにより2025〜2026年の件数は過少に見える旨の注意書きあり。上位5社は Huawei・Cisco・LG・Qualcomm・Intel（Huawei 3,710、Qualcomm 246 という数値が要約に現れたが、GreyB と桁が合わず集計単位が異なるとみられる）。 — [Patsnap: Wi-Fi 7 Patent Landscape](https://www.patsnap.com/resources/blog/rd-blog/wi-fi-7-patent-landscape/)
- **Patsnap の MLO 特化ページ（対象 2015–2026、カットオフ 2026-07-31）**：最多被引用の MLO 公報は **US20210084711A1**（単一無線マルチリンクデバイス関連、被引用90）。ほかに **US20220030572A1**（Enhanced Trigger Frame、被引用35）、**EP3654703A1**（リンクの有効化／無効化、被引用23）。 — [Patsnap: Wi-Fi 7 and Multi-Link Operation Patent Landscape](https://www.patsnap.com/resources/blog/rd-blog/wi-fi-7-and-multi-link-operation-patent-landscape/)

**パテントプール・ライセンス動向**
- **Sisvel Wi-Fi Multimode パテントプール**：**2026年1月22日**設立。Wi-Fi 6 と Wi-Fi 7 の SEP を対象。創設ライセンサーは10者（Huawei、KPN、Mitsubishi Electric、Orange、Panasonic、Philips、Aegis 11 SA〈Sisvel 関連会社〉、SK Telecom、Wilus、ZTE）。設立時ライセンシーは Sony。前身の Wi-Fi 6 プールは3年間で約40社（Acer、Netgear、Cisco、HP 等）と契約。 — [Sisvel ニュース](https://www.sisvel.com/news/sisvel-launches-wi-fi-multimode-patent-pool/)、[Business Wire（2026-01-22）](https://www.businesswire.com/news/home/20260122892826/en/Sisvel-Launches-Wi-Fi-Multimode-Patent-Pool)
- その後、特許権者は11者に拡大、ライセンシーに Samsung、Sony、Microsoft、HPE、Asus 等。 — [Telecoms.com「Wi-Fi licensing finds its structure」](https://www.telecoms.com/wifi/wi-fi-licensing-finds-its-structure)、[Sisvel Wi-Fi Multimode プログラムページ](https://www.sisvel.com/licensing-programmes/Wi-Fi/wi-fi-mm/)
- Sisvel の自社推計：Wi-Fi Multimode の特許権者は Wi-Fi 7 規格への技術寄書の30.7%（Wi-Fi 6 では14.7%）を担った。料率は Wi-Fi 6 が1台あたり0.50ドル、Wi-Fi 7 が0.60ドルと報じられている（GreyB ブログ経由。Sisvel 原文では未確認）。 — [Sisvel Insights](https://www.sisvel.com/insights/wi-fi-7-leaders-back-sisvel-pool-research-shows/)、[GreyB ブログ](https://greyb.com/blog/wifi-7-patents-in-wifi6/)
- Via LA や Avanci による Wi-Fi 7 プールは今回の検索では確認されなかった。 — [Telecoms.com](https://www.telecoms.com/wifi/wi-fi-licensing-finds-its-structure)

### Inferences

**推奨する分類コードの組合せ（筆者の提案。※印は今回の検索で公式タイトルを直接確認できていないコードで、J-PlatPat の「パテントマップガイダンス」や Espacenet の Classification search で定義を確認してから使うこと）**
- 試験・測定側（軸A）：H04W 24/06（模擬トラフィックによる試験）、H04W 24/08（実トラフィックによる試験）、H04W 24/00（上位）、H04L 43/50※（データ交換網の試験構成。WLAN 試験特許での付与実績は上記のとおり確認済み）、H04B 17/00※ 系（無線伝送系のモニタリング・試験。送信機試験・受信機試験・伝搬路試験の下位グループを含む）、H04L 1/24※（誤り検出系の正常動作試験）、G01R 29/08※・G01R 31/00※ 系（電磁界測定・電気的試験。OTA チャンバ等）。
- MLO／WLAN 側（軸B）：H04W 76/15（複数無線リンク接続のセットアップ）、H04W 84/12（WLAN。試験特許での付与実績確認済み）、H04W 88/06※／H04W 88/10※（マルチモード端末・AP）、H04W 74/08※ 系（非スケジュールアクセス）、H04W 72/※ 系（リソース管理）。
- 基本戦略は **(軸A の分類) AND (軸B の分類 OR MLO キーワード)**。H04W 76/15 単独では MLO プロトコル特許（数千件規模）が大半を占めるため、必ず試験系分類またはキーワード（tester／DUT／被試験）で絞る。逆に測定器特許は H04W 24/06 や H04B 17 系に分類され H04W 76/15 が付与されていない場合が多いと想定されるため、**軸A × キーワード（multi-link 等）** の検索式も併用する。
- 日本の FI は IPC と同じ記号体系（H04W24/06、H04W84/12、H04B17/00 等）に展開記号・分冊識別記号が付く形で、F ターム（H04W 系はテーマコード 5K067 と記憶しているが未確認）との併用が有効。正確な FI 細分と F タームは J-PlatPat で要確認。

**推奨キーワード（筆者の提案）**
- 日本語（J-PlatPat）：`(マルチリンク + 複数リンク + ＭＬＯ + ＭＬＤ + マルチリンクデバイス + ＥＭＬＳＲ + ＳＴＲ + ＮＳＴＲ) * (試験 + 測定 + 評価 + テスタ + 擬似基地局 + 疑似アクセスポイント + 被試験 + ＤＵＴ + 被測定) * (無線ＬＡＮ + ＷＬＡＮ + ＩＥＥＥ８０２．１１ + Ｗｉ－Ｆｉ)`。出願人指定：アンリツ、キーサイト（アジレント）、ローデ・ウント・シュワルツ（ローデ ウント シユバルツ）、ライトポイント、テラダイン、スパイレント、ナショナルインスツルメンツ。
- 英語（Google Patents／Espacenet）：`("multi-link" OR "multilink" OR MLO OR MLD OR EMLSR OR "enhanced multi-link single radio" OR "simultaneous transmit and receive" OR NSTR) AND (tester OR "test apparatus" OR "test system" OR "test equipment" OR "device under test" OR DUT OR "measurement apparatus" OR emulat*) AND (WLAN OR "802.11" OR "Wi-Fi")`。Google Patents では `assignee:(Anritsu OR Keysight OR "Rohde & Schwarz" OR LitePoint OR Teradyne OR Spirent OR octoScope OR "National Instruments" OR "Candela")`、Espacenet では `cpc=H04W24/06 OR cpc=H04W24/08 OR cpc=H04L43/50 OR cpc=H04B17` と `ctxt all "multi-link"` 等を組み合わせる。
- 中国語（CNIPA／Google Patents）：`(多链路 OR 多链路设备 OR 多链路操作 OR MLO OR MLD OR EMLSR OR 增强多链路单射频) AND (测试 OR 测量 OR 综测仪 OR 测试仪 OR 被测设备 OR 待测设备 OR 测试装置 OR 测试系统) AND (无线局域网 OR WLAN OR WiFi OR 802.11)`。中国では測定器専業以外に、チップ／端末ベンダー（Huawei、ZTE、Honor、OPPO 等）や試験所が「測試方法」として出願している可能性が高く、出願人で絞らない検索も必要。
- 時期の絞り込み：802.11be の TGbe 設立（2019年と記憶しているが今回は出典未確認）以降、特に IQxel-MX 発表（2021年9月）〜Wi-Fi CERTIFIED 7 開始（2024年1月）の前後である **優先日 2020〜2025年** が MLO 測定器特許の主な出願期と推測される。2025年半ば以降の出願は未公開分が残る（18か月ラグ）。

**ランドスケープ上の位置づけ**
- Wi-Fi 7 特許の上位はすべてチップ・端末・インフラベンダー（Huawei、LG、Intel、Qualcomm、MediaTek、Cisco、Xiaomi、Sony、Canon 等）で、SEP 宣言・パテントプールもこれらが主体。測定器ベンダーは規格必須特許の保有者ではなく、**規格実装を検証する「実装特許（装置構成・測定方法）」のニッチな出願人**として位置づけられる。したがって測定器特許は SEP 分析（IEEE LoA、Sisvel プール）の枠外にあり、分類＋キーワードによる個別探索が必須。
- 包括宣言が約92%を占めるため、IEEE の LoA データベースから MLO 関連 SEP を特定することは困難で、ランキング各社が AI 分類・独自タクソノミーに依存している。これが GreyB（約3,000〜4,200ファミリー）、GreyB 別集計（6,751）、Patsnap（6,568）と件数が大きくばらつく理由と考えられる。

### Gaps
- **H04L 43/50、H04B 17/00 およびその下位グループ、H04W 84/12、H04W 88/06 等の公式タイトル**は今回の検索結果では文言を直接確認できなかった（付与実績のみ確認）。CPC／IPC／FI の公式スキームでの確認が必要。日本の FI 細分・F ターム（テーマコード）も未確認。
- **MLO 測定器（試験装置）特許に限定した件数統計・出願人ランキングは公開資料として存在を確認できなかった**。測定器ベンダー（Anritsu、Keysight、R&S、LitePoint、NI、Spirent）の Wi-Fi 7／MLO 関連特許件数も未取得（個別の特許 DB 検索が必要。別担当の調査範囲と想定）。
- Patsnap の MLO 特化ページにおける出願人ランキング・年次推移の数値、LexisNexis レポートのトップ30全リスト・ファミリー件数は、ページ本文取得不可（および有料／ゲート）のため未取得。
- IPlytics 単独名義の Wi-Fi 7 統計、IEEE SA の 802.11be 向け LoA 提出件数・提出企業の一次データは未取得。
- GreyB の数値（Huawei 648 対 636、上位5社50% の構成企業）には要約間で不整合があり、原文での確認が必要。Patsnap の「Huawei 3,710 ファミリー」は他ソースと桁が異なり、集計単位（ファミリーか公報件数か）を要確認。
- Sisvel プールの料率（0.50／0.60ドル）は二次情報のみ。11番目のライセンサー名は未確認。
