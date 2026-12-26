# 東京都と関東の緑のネットワーク（試算）

関東1都6県の生きものの流れ（Omniscape）と、つながりに効いている樹林（dIIC、東京都の中・関東の中）を重ねた静的な WebGIS（MapLibre GL JS・PMTiles）。研究途中の試算。

| ファイル | 中身 |
|---|---|
| `data/flow_kanto.pmtiles` | 1都6県の Omniscape の累積電流（JAXA 2024、30m、半径 390m、抵抗 R2）を5段に塗った画像タイル |
| `data/norm_kanto.pmtiles` | 同じ計算の正規化電流（flow potential > 0.1 の所だけ）を4段に塗った画像タイル |
| `data/diic.pmtiles` | dIIC（400m、重みは 1ha 以上だけ、山地の主成分を除く平地ネットワーク）を塗った画像タイル |
| `data/diic_kanto.pmtiles` | 関東の dIIC（1,000ha 以上の樹林 23 か所を外したネットワーク、400m）の順位を5段に塗った画像タイル |
| `data/net_kanto.pmtiles`・`top_kanto.json` | 関東のクリック用の樹林（1ha 以上）、県ごとの上位10 |
| `data/net.pmtiles` | クリック用の樹林（400m・250m の dIIC・順位・役割）、つながりの線、小さなつなぎ役 |
| `data/top.json` | 市区町村ごとの dIIC 上位5 |
| `data/reach.pmtiles`・`reach_cap.pmtiles`・`patches.pmtiles` | 参考: 届く樹冠の面積（Σ a_j·exp(−最短経路の距離/400m)、ha）。cap は1つの樹林を 1,000ha（仮の値）までとして数える |
| `data/pref.geojson` | 都県界（表示用に 100m で単純化） |
| `data/muni.geojson` | 市区町村の境界・樹冠率・届く樹冠の面積の中央値 |

作り方: 計算済みの結果を切り出す（流れ `newtown_greennet/44_kanto_flow_web.py`、東京都の dIIC `43_tokyo_network_web.py`）。関東の dIIC は `45_kanto_patches.py` → `46_kanto_diic.py` → `47_kanto_diic_web.py`。届く樹冠は `41_tokyo_reach.py` → `42_tokyo_web.py`。
ローカルで見るとき: `python serve.py . 8766`（PMTiles は HTTP Range が必要なので `http.server` では動かない）。
出典はページの「データと出典」に記載。
