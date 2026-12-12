# 更新履歴

## 1.2.1 - 2026-12-12

- 作成方法・精度と注意事項を箇条書きにした（データの変更なし）

## 1.2.0 - 2026-12-12

- 作成者に前山倫子を追加
- 旧リポジトリの README の内容（県資料の変遷、データの単位、団地名・建築タイプの確認方法、主な経過、更新情報）を metadata.yml の作成方法・注意事項と README に移した（データの変更なし）

## 1.1.1 - 2026-12-12

- Zenodo 連携を開始し、DOI を発行するためのリリース（データの変更なし）

## 1.1.0 - 2026-12-12

- ファイル構成を令和8年熊本地震のデータにそろえた。工期ごとの点（construction-phases.geojson）を、団地の位置（housing-sites.geojson、164点、属性は位置に関する列と施工状況 status）と工期別一覧（construction-phases.csv、189行、工期ごとの緯度経度つき）に分けた。データの内容は変更なし
- 旧データからの変換スクリプトをリポジトリから外した

## 1.0.0 - 2026-12-12

- 災害復興GISデータアーカイブの形式に移行（旧リポジトリ a-masumura/R06-Noto-Peninsula-EQ-temporary-housing の 2026年3月5日更新版から）
- 列名を英語に統一し、日本語の説明は metadata.yml に記載。座標を Web メルカトル（EPSG:3857）から JGD2011（EPSG:6668）に変換し、日付を YYYY-MM-DD に統一
- 工期ごとの点（construction-phases.geojson、189点）に加え、団地一覧（housing-sites.csv、164団地）と市町別集計（municipality-summary.csv）を追加
- 仮設住宅データの共通列 event・disaster_name・prefecture・completion_date・provision_end（供与終了時期、現在は空欄）を追加
- 県管理仮設住宅団地ID を石川県資料（2025年11月28日）と照合し、小伊勢町第1団地を W-18 から W-13 に訂正（ほかの183件は一致）
- ダッシュボード（地図・団地一覧・市町別集計）を追加
