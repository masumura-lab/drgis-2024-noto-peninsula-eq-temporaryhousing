# 更新履歴

## 1.0.0 - 2026-12-12

- 災害復興GISデータアーカイブの形式に移行（旧リポジトリ a-masumura/R06-Noto-Peninsula-EQ-temporary-housing の 2026年3月5日更新版から）
- 列名を英語に統一し、日本語の説明は metadata.yml に記載。座標を Web メルカトル（EPSG:3857）から JGD2011（EPSG:6668）に変換し、日付を YYYY-MM-DD に統一
- 工期ごとの点（construction-phases.geojson、189点）に加え、団地一覧（housing-sites.csv、164団地）と市町別集計（municipality-summary.csv）を追加
- 仮設住宅データの共通列 event・disaster_name・prefecture・completion_date・provision_end（供与終了時期、現在は空欄）を追加
- 県管理仮設住宅団地ID を石川県資料（2025年11月28日）と照合し、小伊勢町第1団地を W-18 から W-13 に訂正（ほかの183件は一致）
- ダッシュボード（地図・団地一覧・市町別集計）を追加
