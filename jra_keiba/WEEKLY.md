# 毎週の手順（重賞の直前予想と答え合わせ）

netkeiba の取得はすべて GitHub Actions 経由です（トリガーファイルを push すると動きます）。
取得間隔は縮めないこと。HTTP 400 が出たら取得を止めて報告します。

## 2026-12-09 から: db.netkeiba.com が、実行するマシンによって取得を拒否する

- 12/9（2 回）・12/11: 最初のリクエストで HTTP 403。
- 12/14: 同じ実行の中で、結果（c0）と配当・オッズ（c1）のジョブは通り、12/5〜13 の 144 レースが入った。
  続く各馬の成績ページ（c2）のジョブは最初のリクエストで 403。ジョブごとに別のマシンで動くので、
  **拒否は実行元のアドレスによる**とみられる（GitHub Actions の共有アドレスの一部が拒否されている）。
- 12/21: 最初のリクエスト（結果の一覧 `race/list/20261205/`）で 403。結果のジョブ（c0）が止まり、後続
  （オッズ・血統・各馬の成績）は実行されなかった。12/19・20 の 72 レースは未取得のまま（再実行していない）。
- 12/28: 同じく最初のリクエスト（結果の一覧）で 403。12/19〜27 の結果は未取得のまま（再実行していない）。
- 方針は変えない: 回避策は取らない、失敗したジョブを通るまで再実行しない（アドレスを引き直すことになる）。
  週明けに 1 回だけ試し、通った分だけ使う。
- `"horse_pages": false` はそのまま（拒否されうるホストへのリクエストを増やさない）。
- 各馬の成績ページの読み直しが止まると、未読の馬が増える。`features.horse_runs_usable` が False に
  なったら（未読が全体の 0.5% 超）、地方・海外の特徴量が使えなくなるのでユーザーに相談する。

以下は拒否されていた間の記録と方針。

GitHub Actions からの `db.netkeiba.com`（結果・血統・各馬の成績ページ）へのリクエストに HTTP 403 が返る
（12/9 に 2 回、12/11 に 1 回確認）。`race.netkeiba.com`（出馬表・オッズ・当日の結果ページ）は応答する。

- 拒否を回避する変更（アクセス元・識別情報の変更、間隔の短縮）はしない。
- `predict_trigger.json` の `"horse_pages": false` を消さないこと（各馬の成績ページを読まない。
  地方・海外の出走は週次収集の分 `data/raw/horse_runs.csv.gz` を使う）。
- 週明けの `scrape_plan.json`（results / odds / horses）は、週に 1 回だけ試す。最初のリクエストで
  403 なら即停止するので、それ以上は再実行しない。
- 結果が入らない間は、モデルの特徴量に直近のレースが反映されない。直前予想・答え合わせ・オッズ記録は続けられる。

## 金曜の夜：準備

1. `git pull --rebase`。`python3 -c "import lightgbm"` が失敗したら `pip install -q -r jra_keiba/requirements.txt`。
2. **先週末の結果が入っているか確認**（`data/raw/results/` の今月分）。入っていなければ、
   `jra-data` が実行中でないことを確かめてから `scrape_plan.json` の `chunks` を次のようにして push、
   bot のコミットが止まるのを待って pull。

   ```json
   [{"cmd": "results", "from": "<今月 YYYY-MM>", "to": "<先月 YYYY-MM>", "max_minutes": 60},
    {"cmd": "odds", "from": "<今月>", "to": "<先月>", "max_minutes": 60, "args": "--op-class --types 1,4,5,7"},
    {"cmd": "pedigree", "from": "<今月>", "to": "<先月>", "max_minutes": 60},
    {"cmd": "horses", "from": "<今月>", "to": "2010-01", "max_minutes": 180}]
   ```

   `pedigree` は新しくデビューした馬の血統（毎週 200 頭前後）。これを回さないと網羅率が 99.5% を切り、
   再学習のときに血統が使えなくなる（予想は、学習済みモデルが血統を使っていればある分だけ使う）。

   3 つ目は JRA 以外（地方・海外）の出走の読み直しで、前回読んだあとに JRA で走った馬だけが対象
   （週に 1,000〜1,500 頭、1〜1.5 時間）。週明けの月曜〜木曜に回すのがよい。
3. **血統のカバー率を確認**。

   ```bash
   python3 -W ignore -c "from keiba import features as f; r=f.load_raw()[1]; print(f.pedigree_usable(r, f.load_pedigree()))"
   ```

   - `True` になっていたら全体を再学習（`pipeline.fit_all()` → `save_artifacts` → `write_report` /
     `strategy.write_strategy_report` / `summary.write_all`、約 50 分）。テストを通し、
     `cp data/work/model.pkl models/model.pkl` して reports とともにコミット。
     回収率が急に跳ね上がった場合は情報の漏れを疑い、採用しない。
   - `False` のままで `jra-data` が動いていなければ、`scrape_plan.json` に
     `{"cmd": "pedigree", "from": "<今月>", "to": "2010-01", "max_minutes": 330}` を数個入れて月曜以降に回す。
     金〜日は週末の取得と重なるので血統収集を始めない。
4. 未精算の予想があれば `python3 -W ignore -m keiba.settle`。
5. **今週末の出馬表**: `predict_trigger.json` を `dates: ""`（今後 6 日の開催日すべて）、`grades: "G1,G2,G3"`、
   `cards_only: true`、`results: ""`、`requested_at: <今>` にして push →「Update race cards and odds」の
   コミットを待って pull → `data/cards/*.json` から今週末の重賞（race_id・レース名・日付・発走時刻）を列挙。
   日曜分がまだ無ければ土曜の夜に再確認。
6. 重賞ごとに予約を 2 つ入れる: **発走 17 分前（直前予想）** と **発走 25 分後（答え合わせ）**。
   あわせて **土曜・日曜の 9:15** に「オッズの記録開始」の予約を入れる（下の節）。
7. 対象レースと予想を出す時刻を報告。

## 土曜・日曜の 9:15：オッズの記録開始

`watch_trigger.json` を `{"date": "", "lead": "30,15,10,5", "requested_at": "<今>"}` にして push する
（`date` が空ならその日）。`jra-odds-watch` がその日の全レースについて発走 30・15・10・5 分前の単勝オッズを
`data/raw/odds_snapshots/` に記録する（1 レース 1 リクエスト）。確定オッズは翌週の結果取り込みで入るので、
データがたまったら「予想時→確定」のずれをオッズ帯ごとに集計し、`reports/experiments.md` の
「1 割ずれ・2 割ずれ」のどちらが実態に近いかを確かめる。

## 発走 17 分前：直前予想

時刻は 17 分前のままにしている（12/1 集計、11/28–29 の 46 レース）。10 分前・5 分前に遅らせても、
確定オッズで選ぶ買い目との重なりは 13 点中 11 → 12 点とほぼ変わらず、5 分前では買う時間が残らないため。
オッズの記録が増えたら `python3 -W ignore -m keiba.lab drift` で `reports/experiments.md` の 6 を見直す。

1. `git pull --rebase`。
2. `predict_trigger.json` を `dates: "<YYYYMMDD>"`、`cards_only: true`、`results: ""`、`requested_at: <今>` にして push。
3. 「Update race cards and odds」のコミットを待って pull（約 1 分半）。
4. `python3 -W ignore -m keiba.predict --budget 5000 --race-ids <race_id>`（モデルは `models/model.pkl`）。
5. `reports/predictions/<日付>_<race_id>.md` を読んですぐ報告:
   オッズの時刻、買い目 A（単勝・期待値 1.10 以上。無ければ「見送り」と明言）、モデル 1 位の馬と期待値、
   単勝の期待値 0.95 以上の馬、買い目 B（5,000 円、まとめ買いの形で、過去検証の回収率も添える）。
6. reports をコミット・プッシュ。

## 発走 25 分後：答え合わせ

1. `git pull --rebase`。
2. `predict_trigger.json` の `results` を `"<race_id>"` にして push →「Update race cards and odds」を待って pull。
   `data/cards/results/<race_id>.json` が無ければ数分後にもう一度。
3. `python3 -W ignore -m keiba.settle`。
4. 報告: 1〜3 着、買い目 A・B の当たり外れと払戻、通算成績、モデル上位馬の着順、
   予想時から確定までのオッズの動き。外れても事実をそのまま伝える。
5. reports をコミット・プッシュし、`results` を `""` に戻してコミット・プッシュ。
