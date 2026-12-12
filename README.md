# 令和6年能登半島地震・奥能登豪雨の建設型応急住宅団地

[災害復興GISデータアーカイブ](https://masumura-lab.jp/dr_gis/) のデータセットです。令和6年能登半島地震と令和6年奥能登豪雨で石川県が整備した建設型応急住宅（いわゆる仮設住宅）を、**164団地・7,168戸**（能登半島地震159団地・6,882戸、奥能登豪雨5団地・286戸）収録しています。すべて完成済みです。

- 最新版のダウンロード：[Releases](../../releases/latest)
- ダッシュボード（地図・一覧）：https://masumura-lab.jp/dr_gis_test/dashboards/2024noto/（GitHub Pages 版：https://masumura-lab.github.io/drgis-2024-noto-peninsula-eq-temporaryhousing/）
- ライセンス：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)
- DOI：[10.5281/zenodo.25114643](https://doi.org/10.5281/zenodo.25114643)（すべての版に共通）
- 引用：このリポジトリの「Cite this repository」または上の DOI を使ってください
- 列の説明：[metadata.yml](metadata.yml)

## ファイル

| ファイル | 内容 |
| --- | --- |
| [data/housing-sites.geojson](data/housing-sites.geojson) | 団地の位置。164団地のポイント（JGD2011）。工期が複数ある団地は最初の工期の点。属性は位置に関する列と施工状況（status）に絞り、戸数・建築タイプなどは `estate_ids` で団地一覧と結合して得る |
| [data/housing-sites.csv](data/housing-sites.csv) | 団地一覧164行。工期をまとめた戸数・建築タイプ・着工日・完成日と代表点の緯度経度 |
| [data/construction-phases.csv](data/construction-phases.csv) | 工期別一覧189行。石川県「着工済み団地一覧」の1行ごとに、戸数・建築タイプ・着工日・完成見込み・完成日・メモと、工期ごとの点の緯度経度。工期が1つだけの団地は「一括」 |
| [data/municipality-summary.csv](data/municipality-summary.csv) | 市町別の団地数・戸数（災害別）と合計 |

## 作成について

2024年1月〜2026年3月のデータ作成・更新は作成者が行いました。アーカイブ形式への移行とダッシュボードの作成には Claude（Anthropic）を使用し、作成者が確認しました。

<!-- drgis:metadata:start -->
<!-- この範囲は metadata.yml から自動生成されます。直接編集せず、metadata.yml を直して `drgis.py meta` を実行してください。 -->

## データの概要

令和6年能登半島地震と令和6年奥能登豪雨（2024年9月20日からの大雨）で石川県が整備した建設型応急住宅（いわゆる仮設住宅）の団地について、石川県の公表資料と市町の資料、現地確認をもとに、所在地・建築タイプ・戸数・着工日・完成日などを整理したデータです。

164団地・7,168戸（能登半島地震159団地・6,882戸、奥能登豪雨5団地・286戸）を収録しています。すべて完成済みです。

団地の位置（164点）、団地一覧、工期別一覧（石川県「着工済み団地一覧」の1行ごと、189行）、市町別集計の4つで構成します。2024年1月から作成者が個人のGitHubリポジトリで公開・更新してきたデータを、アーカイブの形式に移行したものです。

| 項目 | 内容 |
|---|---|
| 対象災害 | 令和6年能登半島地震（2024年） |
| 対象地域 | 七尾市、輪島市、珠洲市、羽咋市、内灘町、志賀町、宝達志水町、中能登町、穴水町、能登町 |
| 対象時期 | 2024- |
| 座標系（正本・GeoPackage） | EPSG:6668（GeoJSON は EPSG:4326） |
| 版 | 1.1.1 |
| 作成者 | 益邑明伸（工学院大学） |
| ライセンス | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) |
| DOI | [10.5281/zenodo.25114643](https://doi.org/10.5281/zenodo.25114643) |

### ファイル

| ファイル | 内容 | ジオメトリ |
|---|---|---|
| `drgis-2024-noto-peninsula-eq-temporaryhousing.gpkg` のレイヤー `housing_sites_points` / `drgis-2024-noto-peninsula-eq-temporaryhousing_housing_sites_points.geojson` | 団地の位置 | Point |
| `drgis-2024-noto-peninsula-eq-temporaryhousing.gpkg` のテーブル `housing_sites` / `drgis-2024-noto-peninsula-eq-temporaryhousing_housing_sites.csv` | 団地一覧 | 表（CSV） |
| `drgis-2024-noto-peninsula-eq-temporaryhousing.gpkg` のテーブル `construction_phases` / `drgis-2024-noto-peninsula-eq-temporaryhousing_construction_phases.csv` | 工期別一覧 | 表（CSV） |
| `drgis-2024-noto-peninsula-eq-temporaryhousing.gpkg` のテーブル `municipality_summary` / `drgis-2024-noto-peninsula-eq-temporaryhousing_municipality_summary.csv` | 市町別集計 | 表（CSV） |

## 元のデータ（出典資料）

- 石川県「応急仮設住宅（建設型）について（災害救助法：令和6年（2024年）能登半島地震）」掲載の「着工済み団地一覧」「応急仮設住宅の進捗状況」（2024年1月〜2024年12月の各回） https://www.pref.ishikawa.lg.jp/kenju/saigai/r6oukyuukasetsujyuutaku.html
- 石川県「応急仮設住宅（建設型）について（災害救助法：令和6年（2024年）奥能登豪雨）」掲載の「応急仮設住宅の進捗状況」（2024年11月〜2025年3月の各回） https://www.pref.ishikawa.lg.jp/kenju/saigai/r6okunotogouukensetsugataoukyuu.html
- 石川県 建築住宅課の記者発表資料（令和5年度） https://www.pref.ishikawa.lg.jp/kisya/r5/kentikuzyuutaku.html
- 石川県「石川県復旧状況見える化マップ」の「仮設住宅設置箇所」（2025年12月確認、位置の更新に使用） https://experience.arcgis.com/experience/f36fb743bcac4a1a979d93be3dcf0bd2
- 石川県提供資料（県管理仮設住宅団地ID・建築タイプの分類、2026年1月）
- 石川県資料「戸あたり単価_R6能登半島地震建設型仮設住宅関係」（2025年11月28日、団地IDの照合に使用）
- ゼンリン「石川県応急仮設住宅マップ」（団地名） https://www.zenrin.co.jp/product/article/noto_kasetsu_map/index.html
- 穴水町「応急仮設住宅（建設型）について」（団地名） https://www.town.anamizu.lg.jp/site/r6notohantojishin/104081.html
- 七尾市「建設型応急住宅について」（団地名・建築タイプ） https://www.city.nanao.lg.jp/toshikenchiku/oukyuukasetujuutaku.html
- 内灘町「建設型応急住宅の申込受付について」（位置図・団地名・建築タイプ） https://www.town.uchinada.lg.jp/site/earthquake/15940.html
- 志賀町「応急仮設住宅の入居申込について」（位置図・団地名・建築タイプ） https://www.town.shika.lg.jp/machiseibi/toshikeikaku/kasetsu_moushikomi.html
- 珠洲市「応急仮設住宅」（各団地の現場写真） https://www.city.suzu.lg.jp/life/3/30/174/
- 珠洲市「復興公営住宅の整備」（珠洲市賃貸住宅への転用予定団地） https://www.city.suzu.lg.jp/soshiki/5/21278.html
- 羽咋市「建設型応急住宅(プレハブ住宅)の入居申込みについて」（間取り図） https://www.city.hakui.lg.jp/sumai_kankyou_anzen/sumai/4/15125.html
- 能登町「応急仮設住宅建設情報」 https://www.town.noto.lg.jp/www/info/detail.jsp?common_id=20932

## データ作成方法

石川県が公表する「着工済み団地一覧」「応急仮設住宅の進捗状況」（PDF）の各回を、2024年1月から毎週程度確認し、1行ずつ位置を付けてGISデータ化した。データの単位は県の一覧の区分にそろえ、同じ建設地でも着工日・完成日が異なる場合は別の行（工期）とした（2024年4月9日更新分から。それ以前は住所が同じ用地を1か所としていた）。

団地名と建築タイプは県の一覧に記載がないため、現地確認、新聞記事、県・市町のウェブサイト掲載資料で確認できたものを記載した。2026年1月に石川県提供資料に基づき県管理仮設住宅団地IDを追加し、建築タイプの分類を修正した。位置は2025年12月に石川県復旧状況見える化マップの「仮設住宅設置箇所」に基づき更新した。

アーカイブへの移行にあたり、列名を英語にそろえ、座標を Web メルカトル（EPSG:3857）から JGD2011（EPSG:6668）の緯度経度に変換し、日付を YYYY-MM-DD 形式に統一した。県の一覧の1行を工期別一覧（construction-phases.csv）の1行とし、同じ市町・同じ団地名の行を1団地にまとめて団地一覧（housing-sites.csv）と団地の位置（housing-sites.geojson）を作った（「ヶ」と「ケ」の表記ゆれは同じ団地とみなした）。団地の位置は最初の工期の点とし、工期ごとの点の緯度経度は工期別一覧に残した。

2024年1月〜2026年3月のデータ作成・更新は作成者が行った。アーカイブ形式への移行、ダッシュボードの作成には Claude（Anthropic）を使用し、作成者が確認した。

### 精度・利用上の注意

点・緯度経度は団地（工期）の敷地の代表点であり、敷地の範囲や住戸の位置を示すものではない。

完成見込み（expected_completion）は県の一覧の記載の変遷をそのまま残しており、「◯月下旬（YYYY/MM/DD）」の括弧内の日付はその時点の県の一覧によることを示す。「←」の右側はそれ以前の見込み。

first_listed は作成者が県の一覧で当該団地の記載を最初に確認した際の一覧の日付で、必ずしも初出とは限らない。

県管理仮設住宅団地ID（pref_estate_id）は、石川県資料「戸あたり単価_R6能登半島地震建設型仮設住宅関係」（2025年11月28日）の団地ID（184件）と、市町・建設地・所在地・戸数で照合して一致を確認した。旧データで W-18 となっていた小伊勢町第1団地は、この資料により W-13 に訂正した。奥能登豪雨の5団地はIDがない。

建築タイプ（structure）の「従来型」「まちづくり型」「ふるさと回帰型」は石川県の区分で、括弧内は作成者が確認した工法・供給団体。奥能登豪雨の5団地は「木造」とのみ記載。

供与終了時期（provision_end）は団地ごとの公表がないため空欄。

賃貸型応急住宅（みなし仮設）、自治体が独自に整備した住宅、産業用仮設施設は対象外。

2026年3月5日の更新（珠洲市賃貸住宅への転用予定団地の注記）以降の変更は反映していない。

## 属性の定義

### 表「団地一覧」（`housing_sites`）の列

1行が1団地。工期が複数ある団地は1行にまとめ、代表点は最初の工期の点とする

行を一意に識別する列：`estate_id`

| 列名 | 型 | 説明 |
|---|---|---|
| `estate_id` | 文字列 | 団地ID（この一覧での照合用） |
| `site_id` | 文字列 | 敷地ID。housing-sites.geojson（団地の位置）と結合できる |
| `event` | 文字列 | 災害コード（アーカイブ共通。2024-noto-peninsula-eq） |
| `disaster_name` | 文字列 | 災害名（令和6年能登半島地震 / 令和6年奥能登豪雨） |
| `prefecture` | 文字列 | 都道府県 |
| `municipality` | 文字列 | 市町 |
| `name` | 文字列 | 団地名 |
| `facility` | 文字列 | 建設地（工期で異なる場合はセミコロン区切り） |
| `address` | 文字列 | 所在地（工期で異なる場合はセミコロン区切り） |
| `units` | 整数 | 戸数（全工期の合計）（単位：戸） |
| `units_completed` | 整数 | 完成戸数（単位：戸） |
| `n_phases` | 整数 | 工期の数（石川県の一覧の行数） |
| `phases` | 文字列 | 工期（セミコロン区切り） |
| `pref_estate_ids` | 文字列 | 県管理仮設住宅団地ID（セミコロン区切り） |
| `structure` | 文字列 | 建築タイプ（複数はセミコロン区切り） |
| `structure_type` | 文字列 | 石川県の区分（従来型 / まちづくり型 / ふるさと回帰型） |
| `start_date` | 日付 | 着工日（複数工期は最初） |
| `completion_date` | 日付 | 完成日（複数工期は最後） |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `status` | 文字列 | 施工状況（全期完成 / 整備中） |
| `has_meeting_room` | 文字列 | 集会所の有無（いずれかの工期にあれば 有） |
| `lat` | 数値 | 緯度（JGD2011、十進度。最初の工期の点） |
| `lon` | 数値 | 経度（JGD2011、十進度。最初の工期の点） |
| `as_of` | 日付 | データの更新日 |
| `progress_source_url` | URL | 進捗の出典（石川県のページ） |
| `map_url` | URL | 地理院地図で位置を表示するURL |

### 表「工期別一覧」（`construction_phases`）の列

1行が石川県「着工済み団地一覧」の1行（団地・工期）。工期が1つだけの団地は「一括」

行を一意に識別する列：`phase_id`

| 列名 | 型 | 説明 |
|---|---|---|
| `phase_id` | 文字列 | 工期ID（団地ID-連番） |
| `estate_id` | 文字列 | 団地ID |
| `pref_estate_id` | 文字列 | 県管理仮設住宅団地ID（石川県資料による。奥能登豪雨分は空欄） |
| `event` | 文字列 | 災害コード（アーカイブ共通。2024-noto-peninsula-eq） |
| `disaster_name` | 文字列 | 災害名 |
| `prefecture` | 文字列 | 都道府県 |
| `municipality` | 文字列 | 市町 |
| `name` | 文字列 | 団地名（団地内の看板や市町の資料による） |
| `facility` | 文字列 | 建設地（石川県の一覧の「建設地」） |
| `phase` | 文字列 | 工期（一括 / 第1期 / 第2期 …。同じ団地名で複数行あり工期の記載がない場合は空欄） |
| `address` | 文字列 | 所在地（石川県の一覧による） |
| `units` | 整数 | 戸数（単位：戸） |
| `structure` | 文字列 | 建築タイプ（例 従来型（プレハブ）、まちづくり型（木住協）） |
| `structure_type` | 文字列 | 石川県の区分（従来型 / まちづくり型 / ふるさと回帰型。記載がない場合は空欄） |
| `start_date` | 日付 | 着工日 |
| `expected_completion` | 文字列 | 完成見込み（県の一覧の記載の変遷。表現のまま） |
| `completion_date` | 日付 | 完成日 |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `stage` | 文字列 | 施工状況（完成） |
| `has_meeting_room` | 文字列 | 集会所の有無（有 / 無） |
| `first_listed` | 文字列 | 作成者が石川県の一覧で最初に記載を確認した一覧の日付（例 石川県（2024/1/10）） |
| `note` | 文字列 | メモ（新聞記事などの関連情報、作成時の注釈） |
| `lat` | 数値 | 緯度（JGD2011、十進度。この工期の点） |
| `lon` | 数値 | 経度（JGD2011、十進度。この工期の点） |
| `as_of` | 日付 | データの更新日 |
| `progress_source_url` | URL | 進捗の出典（石川県のページ） |
| `map_url` | URL | 地理院地図で位置を表示するURL |

### 表「市町別集計」（`municipality_summary`）の列

行を一意に識別する列：`municipality`

| 列名 | 型 | 説明 |
|---|---|---|
| `municipality` | 文字列 | 市町または合計 |
| `row_type` | 文字列 | 行の種類（municipality / total） |
| `estates` | 整数 | 団地数 |
| `units` | 整数 | 戸数（単位：戸） |
| `estates_earthquake` | 整数 | 団地数（能登半島地震） |
| `units_earthquake` | 整数 | 戸数（能登半島地震）（単位：戸） |
| `estates_heavy_rain` | 整数 | 団地数（奥能登豪雨） |
| `units_heavy_rain` | 整数 | 戸数（奥能登豪雨）（単位：戸） |
| `estates_meeting_room` | 整数 | 集会所のある団地数 |
| `as_of` | 日付 | データの更新日 |

### 団地の位置（`housing_sites_points`）の属性

| 列名 | 型 | 説明 |
|---|---|---|
| `site_id` | 文字列 | 敷地ID（このデータでは団地IDと同じ） |
| `name` | 文字列 | 団地名 |
| `facility` | 文字列 | 建設地（工期で異なる場合はセミコロン区切り） |
| `location_municipality` | 文字列 | 所在地の市町 |
| `address` | 文字列 | 所在地（工期で異なる場合はセミコロン区切り） |
| `estate_ids` | 文字列 | この敷地にある団地のID。housing-sites.csv（団地一覧）の estate_id と結合すると、戸数・建築タイプなどが得られる |
| `event` | 文字列 | 災害コード（アーカイブ共通。2024-noto-peninsula-eq。奥能登豪雨分も同じ） |
| `disaster_name` | 文字列 | 災害名（令和6年能登半島地震 / 令和6年奥能登豪雨） |
| `prefecture` | 文字列 | 都道府県 |
| `status` | 文字列 | 施工状況（全期完成 / 整備中。団地一覧の status と同じ） |
| `completion_date` | 日付 | 完成日（全工期完成の最後の完成日） |
| `provision_end` | 文字列 | 供与終了時期（未公表のため現在は空欄） |
| `as_of` | 日付 | データの更新日 |
| `map_url` | URL | 地理院地図で位置を表示するURL |

## 関連情報

- 地図：[令和6年能登半島地震・奥能登豪雨の建設型応急住宅団地（ダッシュボード）](https://masumura-lab.jp/dr_gis_test/dashboards/2024noto/)

## 引用

出典として「災害復興GISデータアーカイブ」と記載してください。論文等では CITATION.cff（GitHub の「Cite this repository」）または DOI を使ってください。

<!-- drgis:metadata:end -->

## 旧リポジトリとの対応

2024年1月から [a-masumura/R06-Noto-Peninsula-EQ-temporary-housing](https://github.com/a-masumura/R06-Noto-Peninsula-EQ-temporary-housing) で公開してきたデータ（2026年3月5日更新版）を移行しました。旧データの1地物は工期別一覧（construction-phases.csv）の1行に当たります。列の対応は次のとおりです。

| 旧データの列 | この形式の列 |
| --- | --- |
| 都道府県 / 自治体名 / 団地名 | `prefecture` / `municipality` / `name` |
| 名称_非公式_（建設地） | `facility` |
| 工期（1, 2 …） | `phase`（第1期, 第2期 …。工期が1つだけの団地は「一括」） |
| 住所 / 戸数 | `address` / `units` |
| 着工日_ / 完成見込み / 完成日_ | `start_date` / `expected_completion` / `completion_date`（日付は YYYY-MM-DD） |
| 完成フラグ | `stage` |
| 建築タイプ | `structure`（石川県の区分は `structure_type`） |
| 災害名 | `disaster_name` |
| 県管理仮設住宅団地ID | `pref_estate_id` |
| 集会所の有無 | `has_meeting_room` |
| 出典 / メモ | `first_listed` / `note` |
| 座標（EPSG:3857） | `lat` / `lon`（JGD2011 の緯度経度） |
| ObjectId / GlobalID | 削除（工期別一覧の `phase_id` で識別） |

仮設住宅データの共通列（`event`・`disaster_name`・`prefecture`・`completion_date`・`provision_end`）は、令和8年熊本地震のデータ（[drgis-2026-kumamoto-eq-temporaryhousing](https://github.com/masumura-lab/drgis-2026-kumamoto-eq-temporaryhousing)）とそろえています。
