# 東京都の樹冠のつながり（試算）

東京都本土の樹冠パッチごとに「届く樹冠の面積」（Σ a_j·exp(−最短経路の距離/400m)、ha）を色にした静的な WebGIS（MapLibre GL JS・PMTiles）。研究途中の試算。

| ファイル | 中身 |
|---|---|
| `data/reach.pmtiles` | 届く樹冠の面積を7段に塗った画像タイル（z8〜13）。そのまま数えた値 |
| `data/reach_cap.pmtiles` | 同じ。ただし1つの樹林を 1,000ha までとして数える（初期表示。1,000ha は仮の値） |
| `data/patches.pmtiles` | クリック用のパッチ（z12） |
| `data/muni.geojson` | 市区町村の境界・樹冠率・届く樹冠の面積の中央値 |

作り方: `newtown_greennet/41_tokyo_reach.py`（計算）→ `42_tokyo_web.py`（書き出し）。解析は EPSG:6677、表示は EPSG:3857。
ローカルで見るとき: `python serve.py . 8766`（PMTiles は HTTP Range が必要なので `http.server` では動かない）。
出典はページの「データと出典」に記載。
