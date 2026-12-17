# 測定器大手はMLO試験をまだ特許化していない

2026年12月17日時点の公開特許・公開出願を Google Patents と USPTO Patent Public Search(PPUBS)の全文検索で確認した結果、アンリツ、Keysight・Ixia、Rohde & Schwarz、LitePoint・Teradyne、NI・Emerson、Spirent・octoScope、VIAVI、Candela、Advantest、Bluetest、中国の極致匯儀・星河亮点・中電科思儀・大唐聯儀・信而泰・創遠信科のいずれにも、**Wi-Fi の MLO(マルチリンク機器)の試験・測定を請求項で特定した特許・公開出願は 0 件**だった。MLO を直接の試験対象として請求する発明は、出願人を限定しない検索でも **8 ファミリー(中国 6、米国 2)** しかなく、担い手は中国の認証試験機関・通信事業者・ODM と、米国の Cisco・HPE である。MLO が背景・実施例・従属項にとどまる周辺の Wi-Fi 7 試験発明を加えても 18 ファミリーで、マルチリンク用語を含む公報約 2.9 万件の 0.1% に満たない。測定器各社にも Wi-Fi 7 関連出願はあるが、EVM フロアや 320 MHz 広帯域といった物理層の測定品質と、RU/MRU 選択などの操作画面に集中しており、アンリツの 10 ファミリーも本文に MLO 系の語を 1 回も含まない。既存の MLO 試験発明は多バンド減衰・チャネルエミュレーションによる性能試験系に偏り、EMLSR の遷移遅延測定、STR/NSTR 判定、リンク別 EVM/PER、MLD の量産試験・校正、OTA 試験、Wi-Fi 8(802.11bn)のマルチリンク試験は公開ベースで空白である。ただしこの結論は公開済み文献に限られる。概ね 2025 年 6 月以降の出願は未公開であり、J-PlatPat・Espacenet・PATENTSCOPE・CNIPA には到達できていない。

## 測定器ベンダー21名義のMLO試験クレームは2系統のデータベースで0件

調査は 2 系統で行った。Google Patents では出願人フィルタに「multi-link / multilink / MLD / MLO / EMLSR / マルチリンク / 多链路」の全文クエリ(優先日 2019 年以降、ファミリー単位)を掛け、PPUBS では「multi-link / MLD / MLO / EMLSR / EMLMR / NSTR / multi-band operation」を出願人・譲受人名と AND で結んだ(公開日 2020 年以降)。ヒットした公報はページを開き、語の出現数を題名・要約・請求項・明細書に分けて数えている([Google Patents 検索(Anritsu)](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=Anritsu&after=priority:20190101)、[PPUBS 検索(anritsu)](https://ppubs.uspto.gov/pubwebapp/external.html?q=%28%22multi-link%22%20OR%20multilink%20OR%20%22multi%20link%22%20OR%20MLD%20OR%20MLO%20OR%20EMLSR%20OR%20EMLMR%20OR%20NSTR%20OR%20%22multilink%20device%22%20OR%20%22multi-band%20operation%22%29%20AND%20%28anritsu.as.%20OR%20anritsu.aanm.%29%20AND%20%40pd%3E%3D%2220200101%22))。出願人フィルタが機能していることはベースライン検索で確認した。PPUBS で「test OR testing OR measurement」に該当する 2020 年以降の公報は anritsu 434 件、keysight 678 件、rohde 1,567 件、litepoint 39 件あり、0 件という結果は「フィルタの不発」ではなく「該当公報なし」を意味する([PPUBS ベースライン](https://ppubs.uspto.gov/pubwebapp/external.html?q=%28test%20OR%20testing%20OR%20measurement%29%20AND%20%28anritsu.as.%20OR%20anritsu.aanm.%29%20AND%20%40pd%3E%3D%2220200101%22))。

結果は下表のとおりで、ヒットの大半は同綴異義語である。MLD は Multicast Listener Discovery、MLO は半導体プローブカードの多層有機基板(multilayer organic)、あいまい一致では MLS(maximum length sequence)や MLP(Mobile Location Protocol)が拾われた。

| 出願人(検索名) | MLO系クエリのヒット(Google ファミリー / PPUBS 米国公報) | ヒットの中身と判定 |
|---|---|---|
| アンリツ | 1 / 0 | [JP7244453B2](https://patents.google.com/patent/JP7244453B2/ja)「ネットワーク試験器」のみ。MLD は IGMP と並ぶマルチキャストのプロトコル名で無関係 |
| Keysight | 1 / 2(同一ファミリー) | [US 12,645,554 B2](https://patents.google.com/patent/US12645554B2/en)。LLM による試験計画の発明で、MLO は明細書の例示のみ |
| Ixia | 0 / 0 | 2019 年以降の Ixia 名義公報そのものが見当たらない |
| Rohde & Schwarz | 4 / 3 | 衛星 NTN の multi-link 試験、背景に MLO が 1 回出る無線システム制御、MLS への誤一致 |
| LitePoint | 0 / 0 | ヒットなし |
| Teradyne | 5 / 9 | すべてプローブカード関連(MLO は多層有機基板) |
| NI、Emerson | 0 / 0 | ヒットなし |
| Spirent、octoScope | 4 / 0、0 / 0 | Spirent の 4 件は MLP への誤一致 |
| VIAVI | 2 / 2 | AI カバレッジマップ、光トランスポンダ FEC などで無関係 |
| Candela | 0 / 0 | Candela Technologies 名義の試験関連公報自体が 0 件 |
| Advantest | 4(実質 3)/ 0 | MLS、mLD(レーザダイオード)への誤一致 |
| Bluetest | 0 / 0 | ヒットなし |
| 極致匯儀(极致汇仪) | 1 / — | [CN123203675A](https://patents.google.com/patent/CN123203675A/zh)。MLO は明細書背景に 1 回のみ |
| 星河亮点、中電科思儀、中電科儀器儀表、大唐聯儀、創遠信科 | 0 / — | ヒットなし(ベースラインで各社の公報は確認済み) |
| 信而泰 | 1 / — | 400G イーサネット試験。MLDv1/v2 で無関係 |

出典は出願人だけを差し替えた同一クエリである([Keysight](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=Keysight&after=priority:20190101)、[Rohde Schwarz](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=Rohde+Schwarz&after=priority:20190101)、[LitePoint](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=LitePoint&after=priority:20190101)、[Teradyne](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=Teradyne&after=priority:20190101)、[极致汇仪](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=%E6%9E%81%E8%87%B4%E6%B1%87%E4%BB%AA&after=priority:20190101)、[星河亮点](https://patents.google.com/?q=%28%22multi-link%22+OR+multilink+OR+MLD+OR+MLO+OR+EMLSR+OR+%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22+OR+%22%E5%A4%9A%E9%93%BE%E8%B7%AF%22%29&assignee=%E6%98%9F%E6%B2%B3%E4%BA%AE%E7%82%B9&after=priority:20190101))。

### MLOの語が本文に出る測定器ベンダーの公報は3ファミリーだけ

Wi-Fi の MLO が本文に登場する測定器ベンダーの公報は 3 ファミリーしかなく、どれも MLO 試験を権利化したものではない。**Keysight US 12,645,554 B2**(出願 2024-03-28、特許 2026-06-02、発明者 Maxim Pletner、独ファミリー DE102025111559A1)は、GUI で受けた試験記述を LLM に送り、試験種別・測定器構成・手順からなる試験計画を得て実行・報告する発明である。multi-link は 1 回、MLO は 2 回、いずれも明細書の「Wi-Fi 7 compliance test」計画例に出るだけで、請求項に MLO も Wi-Fi もない。この計画例は使用機材としてアンリツ MT8870A/MT8872A と MX887034A を名指ししており、競合の公知文献に自社製品名が載った例になっている([US12645554B2](https://patents.google.com/patent/US12645554B2/en))。**Rohde & Schwarz US 2026/0390754 A1**(優先日 2025-05-28、公開 2026-12-03、審査中。独 DE102025121004B3 は 2026-10-08 特許)は複数アクセスノードの電波環境と消費電力を制御する発明で、multi-link は Wi-Fi 7 の一般説明に 1 回出るだけの非試験器特許である([US20260390754A1](https://patents.google.com/patent/US20260390754A1/en))。**極致匯儀 CN123203675A**(出願 2026-09-22、公開 2026-12-01、審査中)は、総合試験器の VSG で干渉信号を試験信号に重畳し、VSA 側で分離してスペクトル解析する方法で、MLO は背景の 1 文にしか現れない([CN123203675A](https://patents.google.com/patent/CN123203675A/zh))。

題名だけ見ると最有力に見える **Rohde & Schwarz US 12,532,199 B2**「Method and system for testing a performance of a multi-link communication system」(出願 2023-07-24、特許 2026-01-20)は、請求項 1 が「少なくとも 1 つの非地上系ネットワーク(NTN)通信リンクを含む」複数リンクの通信システムを対象とし、明細書に WLAN・Wi-Fi・802.11 の語が 1 回も出ない。衛星向けの発明であり、802.11be の MLO 試験特許として数えてはならない([US12532199B2](https://patents.google.com/patent/US12532199B2/en))。

### 出願人名に依存しない検索でも測定器ベンダーは現れない

名義違いによる見落としを潰すため、出願人を外した検索も行った。PPUBS で請求項に multi-link 系の語と「device under test / DUT」を併せ持つ WLAN 公報を探すと **0 件**だった([PPUBS 請求項検索](https://ppubs.uspto.gov/pubwebapp/external.html?q=%28%22multi-link%22%20OR%20multilink%20OR%20MLO%20OR%20MLD%20OR%20EMLSR%29.clm.%20AND%20%28%22device%20under%20test%22%20OR%20DUT%29.clm.%20AND%20%28WLAN%20OR%20%22Wi-Fi%22%20OR%20WiFi%20OR%20%22802.11%22%20OR%20%22wireless%20local%20area%20network%22%29%20AND%20%40pd%3E%3D%2220200101%22))。試験系 CPC(H04W24/06、H04L43/50、H04B17 系)と MLO 語・WLAN 語の積は 30 件で、出願人は Cisco、MaxLinear、Intel、AT&T、HPE、Shasta Cloud、OPPO、Qualcomm、Sony、Fraunhofer に限られ、測定器ベンダーは 0 件である([PPUBS CPC 検索](https://ppubs.uspto.gov/pubwebapp/external.html?q=%28%22multi-link%22%20OR%20multilink%20OR%20MLO%20OR%20MLD%20OR%20EMLSR%29%20AND%20%28%22802.11%22%20OR%20%22Wi-Fi%22%20OR%20WLAN%29%20AND%20%28H04W24%2F06.cpc.%20OR%20H04L43%2F50.cpc.%20OR%20H04B17%2F0085.cpc.%20OR%20H04B17%2F15.cpc.%20OR%20H04B17%2F29.cpc.%20OR%20H04B17%2F00.cpc.%20OR%20H04B17%2F10.cpc.%20OR%20H04B17%2F20.cpc.%29%20AND%20%40pd%3E%3D%2220210101%22))。Google Patents の英語全文 AND 検索(MLO 語 × 試験器語 × WLAN 語)は 426 ファミリーを返し、先頭 300 件の書誌を確認したところ、指定ベンダーは Keysight の上記ファミリーと極致匯儀 CN123203675A の 2 件だけだった([Google Patents 全文 AND 検索](https://patents.google.com/?q=%28%22multi-link+device%22+OR+%22multi-link+operation%22+OR+EMLSR%29&q=%28%22device+under+test%22+OR+tester+OR+%22test+instrument%22+OR+%22test+equipment%22%29&q=%28WLAN+OR+%22Wi-Fi%22+OR+802.11be%29&after=priority:20200101))。日本語でも「マルチリンク」と「試験装置・測定装置・被試験・試験方法・測定器」の全文 AND は 28 ファミリーで、キヤノン 17、NTT 3 のほか Ericsson、InterDigital、Qualcomm などが占め、アンリツを含む測定器メーカーは 0 件である([Google Patents 日本語検索](https://patents.google.com/?q=%22%E3%83%9E%E3%83%AB%E3%83%81%E3%83%AA%E3%83%B3%E3%82%AF%22&q=%28%22%E8%A9%A6%E9%A8%93%E8%A3%85%E7%BD%AE%22+OR+%22%E6%B8%AC%E5%AE%9A%E8%A3%85%E7%BD%AE%22+OR+%22%E8%A2%AB%E8%A9%A6%E9%A8%93%22+OR+%22%E8%A9%A6%E9%A8%93%E6%96%B9%E6%B3%95%22+OR+%22%E6%B8%AC%E5%AE%9A%E5%99%A8%22%29&after=priority:20200101))。2 系統のデータベースと、出願人名に依存する検索・しない検索の双方が同じ結論に収束しており、「見当たらない」は検索漏れではなく、公開済み文献の範囲では実際に存在しないと判断する。

この不在は製品の状況と対照的である。Rohde & Schwarz は CMX500 が OFDMA マルチユーザーと MLO をサポートすると資料に記載し、「MLO が主要機能である Wi-Fi 7 では複数の RF チェーンを提供する試験環境が不可欠」と述べている([R&S 資料](https://cdn.rohde-schwarz.com/kr/downloads_31/MTSK2024_07_Wi-Fi_technologies_and_solution.pdf)、[R&S プレスリリース 2024-02-06](https://www.rohde-schwarz.com/us/about/news-press/all-news/rohde-schwarz-presents-its-wi-fi-7-multi-channel-single-box-test-solutions-for-r-d-and-production-at-mwc-2024-press-release-detailpage_229356-1460032.html))。LitePoint は 2021 年 9 月発表の IQxel-MX で multi-link operation を対象機能に挙げ、Spirent は OCTOBOX の MLO デモを公開し、Candela の Wi-Fi 7 ステーションは eMLSR を 2 リンクまでサポートし、アンリツのアプリケーションノートは MT8862A に 802.11be オプション MX886200A-003 を入れると Multi-Link Operation を評価できるとしている([Microwave Journal](https://microwavejournal.com/articles/36760-litepoint-announces-iqxel-mx-test-system-for-wi-fi-7)、[Spirent 動画](https://www.spirent.com/assets/video-octobox-wi-fi-7-demonstration-multi-link-operation-mlo-and-puncturing)、[Candela CT523c](https://wws.candelatech.com/product/ct523c-8w7i-2w7m4-10g-cu)、[Anritsu Application Note](https://dl.cdn-anritsu.com/en-en/test-measurement/files/Application-Notes/Application-Note/mt8862a-11be-ef2100.pdf))。なお、これら製品情報は Web 検索の要約レベルで確認したもので、原文全文の裏取りはしていない。R&S の CMX500 と Keysight の E7515W というシグナリング試験製品は 2024 年 2 月に発表されているため([Business Wire 2024-02-13](https://www.businesswire.com/news/home/20240213065621/en/Keysight-Launches-Wireless-Test-Platform-for-Wi-Fi-7))、中核出願があれば優先日は 2022〜2023 年で、すでに公開されている時期にあたる。それでも現れない以上、「まだ未公開」という説明だけでは足りず、MLO 試験機能を独立した特許群として出願していないか、請求項を「複数チャネル」「複数測定ユニット」といった一般語で書いているかのどちらかと読むのが妥当である。

## 測定器各社のWi-Fi 7出願は物理層の測定品質と操作画面に集中している

測定器ベンダーが Wi-Fi 7 で何も出願していないわけではない。「802.11be / Wi-Fi 7 / extremely high throughput / 320 MHz」のクエリでは各社の公報が現れるが、その中身は MLO という MAC・リンク管理層ではなく、物理層の測定とユーザーインタフェースである。

最も件数が多いのはアンリツで、同クエリの 9 ファミリーに 6 GHz 帯の接続手順 1 ファミリーを加えた **10 ファミリー(優先日 2022〜2025 年)** が Wi-Fi 7 対応測定器の UI と構成を押さえている。発明者は Yasuko Uda 氏が中心で、10 ファミリーとも multi-link・MLD・MLO・EMLSR の語は本文に 0 回である([Google Patents 検索(Anritsu、11be 系)](https://patents.google.com/?q=%28802.11be+OR+%22Wi-Fi+7%22+OR+%22extremely+high+throughput%22+OR+%22320+MHz%22%29&assignee=Anritsu&after=priority:20190101))。

| 公報(主なファミリー) | 優先日 | 状態(米国) | 請求項 1 の要点 |
|---|---|---|---|
| [US 12,634,763 B2](https://patents.google.com/patent/US12634763B2/en)(JP7548979B2、CN118019024A) | 2022-11-09 | 特許 2026-05-19 | チャネル帯域内の RU を図示し、MRU に対応する RU と非対応 RU を区別表示して測定対象を選ばせる |
| [US 12,526,710 B2](https://patents.google.com/patent/US12526710B2/en)(JP7652817B2、CN118509072A) | 2023-02-15 | 特許 2026-01-13 | 6 GHz 帯で Non-PSC が指定されたら PSC で接続し、切断せずにチャネル切替指示(CSA/ECSA)で移行させる |
| [US 2025/0247162 A1](https://patents.google.com/patent/US20250247162A1/en)(JP7826349B2) | 2024-01-29 | 審査中(日本は特許) | 帯域が所定値以上のとき 2 以上に分割し、一方の RU 表示部だけを表示する |
| [US 2025/0244856 A1](https://patents.google.com/patent/US20250244856A1/en)(JP7826350B2) | 2024-01-29 | 審査中(日本は特許) | 拡大表示ボタンで RU 構成画像を周波数方向に拡大する |
| [US 2025/0247163 A1](https://patents.google.com/patent/US20250247163A1/en)(JP7787920B2) | 2024-01-29 | 審査中(日本は特許) | カーソル位置を基準に所定数の RU 表示部を拡大選択部として表示する |
| [US 2026/0088917 A1](https://patents.google.com/patent/US20260088917A1/en)(特開2026-058662、CN121751234A) | 2024-09-25 | 審査中 | IEEE 802.11be 準拠通信の測定時、Capability Element の設定画面を SISO 用と MIMO 用で切り替える |
| [US 2026/0088857 A1](https://patents.google.com/patent/US20260088857A1/en)(特開2026-058663、CN121751233A) | 2024-09-25 | 審査中 | SISO を測る複数の測定装置と統合制御装置で MIMO DUT を測定し、各装置の機能から設定範囲を制限する |
| [US 2026/0281755 A1](https://patents.google.com/patent/US20260281755A1/en)(特開2026-152215) | 2025-03-14 | 審査中 | 2 系統のベースバンド変換・復号と相互相関 EVM 算出部を持つ信号解析 |
| [US 2026/0281754 A1](https://patents.google.com/patent/US20260281754A1/en)(特開2026-152214) | 2025-03-14 | 審査中 | 分配した 2 系統の相互相関 EVM と入力レベルのグラフから適正入力レベルを選ぶ |
| [US 2026/0304167 A1](https://patents.google.com/patent/US20260304167A1/en)(特開2026-162191) | 2025-03-27 | 審査中 | SG と SA の周波数変換部の設定値を、DUT 信号が IM2/HD2 と重ならないよう変更する |

このうち US 12,526,710 B2 は発明者が Yasuko Uda、Kazuyuki Koike の両氏、特許日が 2026 年 1 月 13 日であることを公報ページと PPUBS の双方で確認している([PPUBS US 12,526,710](https://ppubs.uspto.gov/pubwebapp/external.html?q=%2812526710%29.pn.))。

他社も同じ傾向を示す。Keysight と LitePoint は 802.11be を「320 MHz 帯域での EVM 測定限界」の文脈で引く信号解析特許が中心で、R&S の WLAN 試験器特許は規格世代を書かないローミング試験である。中国の測定器メーカーも復調アルゴリズムが主体で、リンク層を扱うものはない。

| 出願人 | 公報 | 内容(いずれも MLO 系の語は 0 回) |
|---|---|---|
| Keysight | [US 12,372,561 B2](https://patents.google.com/patent/US12372561B2/en)(特許 2025-07-29) | DUT 出力を 2 チャネルに分配し、誤差ベクトルの相互相関・平均で変調歪 EVM を得る。320 MHz の 802.11be 信号を測定例に記載 |
| Keysight | [US 2025/0377395 A1](https://patents.google.com/patent/US20250377395A1/en) | 繰返し波形のコヒーレント平均で測定器雑音を推定・補償する |
| Keysight | [US 2024/0069081 A1](https://patents.google.com/patent/US20240069081A1/en) | OFDM 信号の CCDF 計算(802.11be 320 MHz を例示) |
| Rohde & Schwarz | [US 12,363,566 B2](https://patents.google.com/patent/US12363566B2/en)(特許 2025-07-15) | テスタ内の 2 つの WLAN AP の出力を相補的に増減して DUT をハンドオーバさせ、前後で性能指標を測る。802.11be・Wi-Fi 7 の語も 0 回 |
| Rohde & Schwarz | [US 12,560,634 B2](https://patents.google.com/patent/US12560634B2/en)(特許 2026-02-24) | LO を変えた複数のミキシング信号からイメージ成分を除去する |
| Rohde & Schwarz | [US 12,578,372 B2](https://patents.google.com/patent/US12578372B2/en)(特許 2026-03-17) | 繰返し測定信号から基準信号を推定・反復更新するベクトル信号解析 |
| LitePoint | [US 11,817,913 B1](https://patents.google.com/patent/US11817913B1/en)(特許 2023-11-14) | 減衰量を変えた 2 点以上の EVM から VSA 雑音を除いた DUT の EVM を求める |
| LitePoint | [US 12,407,426 B2](https://patents.google.com/patent/US12407426B2/en)(特許 2025-09-02) | MIMO 機器のアンテナにリアクティブ近傍界で結合するプローブ |
| LitePoint | [US 12,362,867 B2](https://patents.google.com/patent/US12362867B2/en)(特許 2025-07-15) | 2 つの受信機が異なる時刻に同一スロット位置を取り込む時分割 MIMO 解析 |
| Advantest | [US 2025/0016085 A1](https://patents.google.com/patent/US20250016085A1/en) | サイクリックプレフィックスの自己相関でシンボルタイミングを求める「ヘッダ削減」試験信号処理 |
| Spirent | [US 12,549,467 B2](https://patents.google.com/patent/US12549467B2/en)(特許 2026-02-10) | 複数局・複数バンドの PCAP を 3 台以上の送信機に割り付けて同期再生する Wi-Fi 環境エミュレーション |

極致匯儀は 802.11be 系クエリで 9 ファミリー(パンクチャリング対応の信号同期、OFDM チャネル推定、単一アナライザでの多ストリーム解析、帯域幅自動検出、OFDMA 解析など)、中電科思儀は 8 ファミリー(802.11be PPDU 信号生成装置、位相雑音復調補償、IQ インバランス推定、シンボルクロック誤差補償など)を持つが、いずれも MLO 系クエリには該当しない([极致汇仪 11be 系](https://patents.google.com/?q=%28802.11be+OR+%22Wi-Fi+7%22+OR+%22extremely+high+throughput%22+OR+%22320+MHz%22%29&assignee=%E6%9E%81%E8%87%B4%E6%B1%87%E4%BB%AA&after=priority:20190101)、[思仪 11be 系](https://patents.google.com/?q=%28802.11be+OR+%22Wi-Fi+7%22+OR+%22extremely+high+throughput%22+OR+%22320+MHz%22%29&assignee=%E6%80%9D%E4%BB%AA&after=priority:20190101))。NI の 802.11be 言及は規格を列挙する定型文の 1 回だけで、WLAN 試験の発明ではない([US20260339627A1](https://patents.google.com/patent/US20260339627A1/en))。Teradyne、Ixia、octoScope、VIAVI、Candela、Bluetest、Emerson、星河亮点、中電科儀器儀表、大唐聯儀、信而泰は 802.11be 系クエリでも 0 件だった([Teradyne 11be 系](https://patents.google.com/?q=%28802.11be+OR+%22Wi-Fi+7%22+OR+%22extremely+high+throughput%22+OR+%22320+MHz%22%29&assignee=Teradyne&after=priority:20190101))。

構成の近さだけで言えば、MLO 測定に転用しやすい資産はすでにある。アンリツの US 2026/0088857 A1 は複数の測定ユニットを統合制御する構成で、リンクごとに測定ユニットを割り当てる MLO 測定と形が近い。US 2026/0088917 A1 の Capability Element 設定画面は、Multi-Link element や EML Capabilities の設定 UI と同種の課題を扱う。R&S US 12,363,566 B2 の「1 台のテスタ内に 2 つの AP をエミュレートして切替挙動を測る」構成は、リンク切替試験と装置構成が似る。ただしこれは請求項の構造からの筆者の推測であり、各明細書は MLO に触れていない。

## MLOを直接請求する試験発明は8ファミリー、担い手は中国の試験機関と米国のネットワーク機器大手

出願人を限定せず、試験系の分類(H04W24/06・24/08・24/10、H04B17、H04L43/50、G01R31)とマルチリンク用語、および英・中・日・韓のタイトル検索を掛け合わせると、母集団の大きさと試験発明の少なさの落差が際立つ。マルチリンク用語を含む公報は Google Patents で 29,413 件、USPTO で 5,463 公報あるのに対し、H04W24/06 との交差は 16 件、H04L43/50 は 6 件、G01R31 は 1 件(無関係)にすぎない。H04B17 との交差 178 件も大半はビームフォーミング、サウンディング、センシング測定、測定報告といったプロトコル特許だった([Google Patents 検索 API](https://patents.google.com/xhr/query?url=q%3D(%22multi-link%20device%22%20OR%20%22multi-link%20operation%22%20OR%20EMLSR)%26after%3Dpriority%3A20190101%26num%3D100&exp=)、[USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/))。公報ページで請求項まで確認できた「MLO に触れる試験・測定発明」は **18 ファミリー**、そのうち発明の名称または請求項が MLO を直接の試験対象とするものは次の **8 ファミリー**である。

| 出願人 | 公報 | 出願日 | 状態 | 請求項 1 の要点 |
|---|---|---|---|---|
| 国家无线电监测中心检测中心(中国の型式認証試験機関) | [CN118764112A](https://patents.google.com/patent/CN118764112A/zh) | 2024-07-11 | 審査中 | 被測機器と対向機器を接続し、スペクトル解析の時間変化図から動作周波数と多リンク同時送信能力を判定、単掃引で帯域上下限の最大 EIRP を測り MLO 特性要求への適合を判定 |
| 中国电信(技术创新中心) | [CN118175569A](https://patents.google.com/patent/CN118175569A/zh) | 2024-04-12 | 審査中 | 各試験帯域の多空間ストリーム信号を減衰器マトリクス、合成器、チャネルエミュレータの順に処理し、エミュレータの所要チャネル数を減らす多リンク性能試験装置 |
| 深圳东昇射频技术 | [CN119183144A](https://patents.google.com/patent/CN119183144A/zh) | 2024-08-21 | 審査中 | 試験項目別の校正係数と RF コントローラによる型式認証向け自動試験。請求項 2 が多リンク動作帯域の同時動作状態をスペクトラムアナライザで測る MLO 項目 |
| 深圳市共进电子 | [CN119421183A](https://patents.google.com/patent/CN119421183A/zh) | 2024-11-12 | 審査中 | ping とネットワーク試験ツールで疎通・安定性を確認し、無線設定コマンドで多リンクを切断・再接続させてリンク安定性を自動検証 |
| 灿芯技术(深圳) | [CN118984204A](https://patents.google.com/patent/CN118984204A/zh) | 2024-10-22 | 拒絶(2025-09-12) | 空間損失マッピングから帯域別の減衰補償パラメータを決め、補償後の信号で多リンクの性能試験を行う |
| 灿芯技术(深圳) | [CN119653427A](https://patents.google.com/patent/CN119653427A/zh) | 2025-02-17 | 拒絶(2026-01-02) | AP の多リンク総スループットと各リンクの伝送変化を、負荷分散ポリシーから求めた標準値と照合する負荷分散試験 |
| Cisco Technology | [US 12,647,807 B2](https://patents.google.com/patent/US12647807B2/en) | 2024-03-04 | 特許 2026-06-02 | スニファが 2 つのリンクでフレームを受信し、リンク MAC アドレスと MLD MAC アドレスの対応を生成して解析ツールに供給する |
| Hewlett Packard Enterprise | [US 12,598,664 B2](https://patents.google.com/patent/US12598664B2/en) | 2023-04-28 | 特許 2026-04-07 | モニタ AP が MLD の MAC アドレスから監視リンクを決め、全リンクでキャプチャしたパケットのヘッドルームに MLD MAC を挿入する |

残る 10 ファミリーは MLO を用途や背景として扱う周辺発明である。浙江剑桥通信设备 CN119211973B(2025-02-18 登録)は 2.4/5/6 GHz を経路ごとに個別減衰できる RF 汎用モジュールで、課題として「MLO 整機性能試験で帯域別の減衰制御ができない」ことを挙げるが、請求項に MLO の語はない([CN119211973A](https://patents.google.com/patent/CN119211973A/zh))。杭州永谐科技 CN120320875A は実 Wi-Fi 7 チップを積んだ AP/STA シミュレータで、従属請求項 3 が多リンク動作への対応を規定し、試験器側の発明としては本調査で最も測定器に近い([CN120320875A](https://patents.google.com/patent/CN120320875A/zh))。中国电信 CN120812632A は RF マトリクスとチャネルエミュレータで模擬クライアントを複数 AP に割り当てる試験で、接続方式に WiFi7-MLO を含む([CN120812632A](https://patents.google.com/patent/CN120812632A/zh))。このほか、工信部電子第五研究所(賽宝)の干渉・競合下性能試験 2 件(CN118317345A、登録済みの CN117614568B)、中检集团南方测试の実用新案 CN223786066U、極致匯儀 CN123203675A、共进电子 CN122052934A、中国移动 CN121643958A、Cisco の主・補助受信機校正 US 12,526,062 B2 がある([CN118317345A](https://patents.google.com/patent/CN118317345A/zh)、[CN117614568A](https://patents.google.com/patent/CN117614568A/zh)、[CN223786066U](https://patents.google.com/patent/CN223786066U/zh)、[CN122052934A](https://patents.google.com/patent/CN122052934A/zh)、[CN121643958A](https://patents.google.com/patent/CN121643958A/zh)、[US12526062B2](https://patents.google.com/patent/US12526062B2/en))。隣接領域として、運用ネットワーク側の MLD 診断に Cisco の「Client cooperative troubleshooting」US 12,574,764 B2 があり、これは WO・EP の対応出願を持つ唯一の多国展開例である([US12574764B2](https://patents.google.com/patent/US12574764B2/en))。

### 中国の型式認証要件が出願の引き金になった

中国勢が先行した理由は規制にある。東昇射頻の明細書は、中国の型式認証要件《采用IEEE 802.11be技术标准的无线局域网设备型号核准技术要求及测试方法》(国无办〔2023〕9号)が MLO 特性、MRU スペクトルマスク、EVM の 3 試験項目を新設したと説明し、型式認証試験機関自身の出願 CN118764112A は「実用性と操作性のある MLO 特性の具体的な試験方法がまだない」ことを課題に掲げる([CN119183144A](https://patents.google.com/patent/CN119183144A/zh)、[CN118764112A](https://patents.google.com/patent/CN118764112A/zh)、[湖南省工信庁掲載の通知](https://gxt.hunan.gov.cn/gxt/wxd_ycl/w_bszn_ycl/zcfg_ycl/202312/t20231221_32531702.html))。出願しているのは認証試験機関、通信事業者の受入試験部門、CPE の ODM、試験治具・試験システムの中小企業という「試験する側」であり、Huawei、荣耀、小米、OPPO、vivo、TP-Link、ZTE や Qualcomm、MediaTek、Broadcom、Intel 名義の MLO 試験発明はタイトル・分類ベースの検索では 1 件も確認できなかった。

時期と法域の偏りも明瞭である。18 ファミリーの優先年は 2019〜2022 年が 0、2023 年が 2(最先は HPE の 2023-04-28)、2024 年が 9、2025 年が 5、2026 年が 2 で、802.11be のプロトコル特許が 2019 年から大量に出たのに比べ約 4 年遅れて立ち上がった。法域は中国 15(うち実用新案 1)、米国 3 で、WO・EP・JP・KR・TW を第一国または対応国とする試験発明は確認されず、18 件すべてが単一国のファミリーである。法的状態は登録 6、審査中 10、拒絶 2 となっている(出典は上記の各公報ページ)。日本語と韓国語のタイトル検索は、Ericsson や Panasonic の測定報告プロトコルが出るだけで試験発明は 0 件だった([Google Patents 韓国語検索](https://patents.google.com/xhr/query?url=q%3D(%22%EB%8B%A4%EC%A4%91%20%EB%A7%81%ED%81%AC%22%20OR%20%22%EB%A9%80%ED%8B%B0%20%EB%A7%81%ED%81%AC%22)%20TI%3D(%EC%8B%9C%ED%97%98%20OR%20%ED%85%8C%EC%8A%A4%ED%8A%B8%20OR%20%EC%B8%A1%EC%A0%95%20OR%20%EA%B2%80%EC%82%AC)%26after%3Dpriority%3A20190101%26num%3D100&exp=))。

登録と拒絶の分かれ方には示唆がある。灿芯技术の 2 件は「減衰補償して試験する」「負荷分散を標準値と比べる」という一般的な方法クレームで、どちらも公開から 1 年以内に拒絶された。登録に至った 6 件は、具体的なハードウェア構成(剑桥通信の RF 汎用モジュール、賽宝の干渉試験系、中检南方の実用新案、Cisco の受信機校正)と、「リンクごとに MAC アドレスが異なるためキャプチャしたフレームを同一 MLD に紐づけられない」という MLO 固有の技術課題を解いた米国のスニファ・キャプチャ 2 件である。MLO 試験の権利化では、課題が MLO 固有であることと構成が具体的であることが要件になっていると読める。

## 既存発明は多バンド減衰系に偏り、時間領域のプロトコル挙動測定は空白である

18 ファミリーを技術テーマで分けると、分布は一つの山に偏る。最多は **MLO 性能試験系(スループット、RvR、安定性、負荷分散)の 8 件**で、中国电信、灿芯技术、共进电子、东昇射频、剑桥通信、賽宝の出願がここに入り、共通項は「複数帯域に同時に信号経路を用意し、帯域ごとに減衰を制御する」という配線と構成である。次が **マルチリンク対応のスニファ・パケットキャプチャの 2 件**(Cisco、HPE、いずれも米国登録)、**AP MLD/non-AP MLD を模擬する試験機器の 1〜2 件**(永谐科技、中国电信)、**規制適合・型式認定測定の 1 件**(国家无线电监测中心检测中心)と続き、残りは MLO を背景に置く一般的な Wi-Fi 7 RF 試験装置である。

裏返すと、MLO らしさの核心である時間領域のプロトコル挙動を測る発明がない。EMLSR は単一無線で複数リンクを待ち受け、初期制御フレームを受けたリンクへ切り替える方式で、EML Capabilities が符号化する Padding Delay と Transition Delay は最大 256 µs というマイクロ秒オーダーである([arXiv 2501.04149](https://arxiv.org/pdf/2501.04149)、[linux-wireless patchwork](https://patchwork.kernel.org/project/linux-wireless/patch/20250306062157.1185769-4-quic_ramess@quicinc.com/mbox))。この遷移を測定器で検証する方法を請求する文献は見つからなかった。中国語で EMLSR/EMLMR と「测试」を掛けた 16 件はすべて Huawei、Canon、Intel、Apple、Qualcomm などのプロトコル特許で、米国で請求項に試験機器の語を持つ EMLSR/MLD 文献は Keysight の LLM 試験計画 1 ファミリーだけである([Google Patents 検索 API(EMLSR × 测试)](https://patents.google.com/xhr/query?url=q%3D(EMLSR%20OR%20EMLMR)%20(%22%E6%B5%8B%E8%AF%95%22)%26after%3Dpriority%3A20190101%26num%3D100&exp=)、[USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/))。校正を題名に持つマルチリンク文献 33 件も TWT 校正、RTT 誤差校正、発振器温度校正といった運用時の調整で、MLD 無線の量産校正ではない。

空白領域を整理すると次の 6 つになる。第一に EMLSR/EMLMR のリンク切替・遷移遅延・パディング遅延の測定。第二に STR/NSTR の判定と、STR 時に一方のリンクの送信が他方の受信を劣化させるクロスリンク自己干渉(デセンス)の評価。第三に MLO 接続下でのリンク別 EVM・送信電力・PER・感度の測定と、実チップに頼らず測定器自身が AP MLD を複数バンドで同時にエミュレートするシグナリングテスタの構成。第四に TID-to-Link マッピングやリンク再構成の検証。第五に MLD 無線の量産向けノンシグナリング試験・校正と MLD の OTA 試験。第六に Wi-Fi 8 のマルチリンク拡張である。いずれも、マルチリンク用語と試験系の分類・題名を掛け合わせた出願人非限定の検索で該当文献が現れず、測定器ベンダー名義の検索でも 0 件だった。測定器メーカーにとっては出願余地が最も大きい領域であり、中国出願に外国の対応ファミリーがないため、日米欧ではこの領域の登録済み権利も見当たらない。

一方で、空白ではない領域には注意が要る。スニファ領域は Cisco と HPE が「リンク MAC と MLD MAC の対応付け」「キャプチャヘッダへの MLD MAC 挿入」という基本的な着想を米国で権利化済みである。Keysight は複数バンドを同時解析して Wireshark 等に統合データを渡す multi-link sniffer を自社ブログで紹介しており、マルチリンク対応のプロトコルアナライザを米国で製品化する場合は両特許の請求項 1 との対比が必要になる([Keysight ブログ](https://www.keysight.com/blogs/en/tech/automation-and-assurance/putting-advanced-wi-fi-7-features-to-the-test))。両特許とも米国単独ファミリーで、日本・欧州・中国の対応出願は確認されていない。

### Wi-Fi 8向けの試験特許は極致匯儀の1件が見えているだけ

802.11bn(Wi-Fi 8)は D2.0 が 2026 年 9 月にワーキンググループ投票を通過し、最終承認は 2028 年の計画である([IEEE 802.11 WG メール](https://ieee802.org/11/email/stds-802-11/msg09578.html)、[TGbn Meeting Update](https://grouper.ieee.org/groups/802/11/Reports/tgbn_update.htm))。マルチリンクの観点では、MLD アーキテクチャを土台に、旧接続を切る前に新接続を張るシームレスローミング(SMD)が加わる([Rohde & Schwarz「In-depth overview of Wi-Fi 8」](https://www.rohde-schwarz.com/us/_258502.html))。測定器側の Wi-Fi 8 関連発表は LitePoint が 2025 年 9 月、R&S(Broadcom との協業)が 2025 年 11 月、アンリツが 2026 年 10 月と続いた([Business Wire 2025-09-16](https://www.businesswire.com/news/home/20250916120769/en/LitePoint-Announces-Innovative-Test-Solution-for-Wi-Fi-8)、[R&S プレスリリース](https://www.rohde-schwarz.com/in/_229356-1596293.html)、[Anritsu ニュースリリース 2026-10-15](https://www.anritsu.com/en-us/test-measurement/news/news-releases/2026/2026-10-15-us01))。

特許側で 802.11bn に触れる試験発明として確認できたのは、極致匯儀 CN123203675A の 1 件である。同社は 2026 年 9 月出願で、Wi-Fi 8 が導入する干渉抑圧や協調ビームフォーミングの検証に向けた干渉入り試験信号の生成・解析を請求しており、中国の測定器メーカーが MLO を請求項にしないまま Wi-Fi 8 の物理層試験に進んでいることを示す([CN123203675A](https://patents.google.com/patent/CN123203675A/zh))。SMD ローミングやリンク単位の移行を対象とする測定器特許は見つからなかった。標準が 2028 年まで確定せず、2025〜2026 年の出願は公開途上にあるため、この領域は「空白」というより「まだ見えない」と評価すべきである。

## この結論が及ぶのは「公開済み・2系統のDB・Google表示の法的状態」まで

本調査の「0 件」と「空白」には明確な適用範囲がある。第一に、使えたデータベースは Google Patents と USPTO PPUBS の 2 つだけである。WIPO PATENTSCOPE、Espacenet、Justia はアクセスが拒否され、J-PlatPat はメンテナンス画面を返し、CNIPA と台湾 TIPO の公式検索も実施していない。日本・中国・欧州・韓国・PCT の公報は Google Patents の索引だけで確認しているため、アンリツの日本単独出願で公開直後のものなど、Google 未収録分は拾えていない。

第二に、公開ラグがある。PPUBS は 2026-12-15 発行分まで、Google Patents は 2026-12-10 公開分まで収録を確認したが、出願から公開までは通常 18 か月かかるため、中国の早期公開案件を除き **概ね 2025 年 6 月以降の出願は見えていない**。アンリツの出願が 2024〜2025 年に増えていること、各社が 2025 年秋以降に Wi-Fi 8 対応を発表していることを踏まえると、直近の動きはこの調査に反映されない。

第三に、語彙への依存がある。検索は multi-link、MLO、MLD、EMLSR などの語を軸にしており、「複数チャネル同時接続」「複数測定ユニットの統合制御」のような一般語だけで書かれた請求項は捕捉できない。802.11be 系のクエリには 802.11bn、UHR、Wi-Fi 8 の語を入れておらず、Wi-Fi 8 専用の網羅検索は行っていない。「最も近い」とした特許の評価も語の共起と請求項の構成に基づく判断であり、無効資料調査や侵害判断の精度ではない。

第四に、目視の深さに限りがある。英語の全文 AND 検索 426 ファミリーは先頭 300 件、H04W24/08(423 件)や H04W24/10(179 件)などの分類交差は先頭 100〜200 件とタイトル絞り込みまでの確認にとどまる。極致匯儀・中電科思儀の各公報は CN123203675A を除き検索結果の書誌(一部は機械翻訳の題名)のみ、Keysight US 12,659,051 B2 などは題名のみの確認である。Candela Technologies と Ixia は当該名義の近年の公報自体が 0 件で、別法人名での出願があれば拾えていない。チップ・端末大手については出願人名を指定した網羅検索をしていない。

第五に、法的状態は Google Patents の表示(Active、Pending、Ceased)と同ページの法的イベントに依拠しており、CNIPA の審査経過や USPTO の年金納付状況は確認していない。出願人の帰属にも動きがある。Keysight は 2025 年 10 月に Spirent の買収を完了し、チャネルエミュレーション事業などは VIAVI に移ったと報じられており、Spirent・octoScope 名義の特許の現在の権利者は譲渡記録で確認する必要がある([Business Wire 2025-10-15](https://www.businesswire.com/news/home/20251015993071/en/Keysight-Technologies-Completes-Acquisition-of-Spirent-Communications-PLC))。

最後に、規格・製品・市場に関する背景情報(標準化日程、各社製品の MLO 対応、認証要件)は、特許データベースに到達できなかった第 1 ラウンドで Web 検索の要約から集めたもので、原文全文での裏取りをしていない。Wi-Fi CERTIFIED 7 でどの MLO モードが必須かは二次資料間で食い違っており、本報告では扱っていない。また、第 1 ラウンドで候補に挙がったアンリツの同名題「測定装置および測定方法」2 件は、公報確認の結果、マイクロ波共振器による計測と GUI 操作の SCPI 記録であり、WLAN とも MLO とも無関係だったため対象から外した([JP2025105094A](https://patents.google.com/patent/JP2025105094A/ja)、[JP2023141912A](https://patents.google.com/patent/JP2023141912A/ja))。アンリツの公報は題名から分野を判定できないため、J-PlatPat で追跡する際は FI(H04W24、H04B17)や「IEEE802.11」との併用が欠かせない。

## 結論

この調査で変わった認識は、「測定器大手の MLO 特許が見つからない」が検索手段の制約による見かけではなく、公開文献の実態だと確定したことである。製品では各社が 2021〜2024 年に MLO 対応を打ち出しているのに、特許では MLO を名指しした権利がなく、Wi-Fi 7 世代の測定器特許は物理層と UI に張られている。MLO 試験の先願は、規制に押された中国の試験機関・事業者・ODM と、解析上の固有課題を突いた Cisco・HPE が作った。つまり現時点の MLO 試験の特許地図は、測定器メーカーではなく「試験する側」と「ネットワークを運用する側」が描いている。

実務上の含意は 3 つある。まず、EMLSR 遷移のマイクロ秒精度の測定、リンク別 RF 測定を伴う複数バンド同時シグナリング、クロスリンク自己干渉の評価、MLD の量産試験・OTA は、日米欧で公開先願が薄く、課題を MLO 固有に絞り構成を具体化すれば権利化の余地が大きい。灿芯技术の拒絶例が示すとおり、一般的な方法クレームは通りにくい。次に、中国出願は外国ファミリーを持たないため日米欧での権利行使リスクは小さいが、公開文献として新規性・進歩性の引例にはなるので、多バンド減衰構成やスペクトラムアナライザによる同時送信判定の周辺で出願する際は対比が要る。最後に、この空白は 2027 年前半に再評価すべきである。2025 年後半の出願が公開され始め、802.11bn が 2027 年 1 月予定の D3.0 投票を経て固まっていく時期に、J-PlatPat と CNIPA を含めて同じ検索式を再実行すれば、測定器各社が MLO を「語らずに」出願していたのか、本当に出願していなかったのかが判別できる。
