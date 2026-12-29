# ひすい（湊のカワセミキャラ）3Dモデル

| ふつう | ぬいぐるみ | メカ |
|---|---|---|
| ![ひすい](hisui.png) | ![ひすい（ぬいぐるみ）](hisui_plush.png) | ![ひすい（メカ）](hisui_mech.png) |

まるいちびキャラのカワセミ。高さ約 10 cm で作ってある（頭のてっぺんまで 96 mm、くちばしの先から尾まで 109 mm）。
[Bob](https://github.com/bndrwe/bob) のスクリプト `hisui.pipe` から書き出している。

## ファイル

| ファイル | 中身 | 使い道 |
|---|---|---|
| `hisui.glb` | 色つきモデル（パーツ・色ごとに分かれている） | Blender、three.js、Unity、Windows の 3D ビューアー、ブラウザのビューアーなど |
| `hisui.usdz` | 色つきモデル | iPhone・iPad でタップすると AR で机の上に置ける |
| `hisui_plush.glb` | ぬいぐるみ版。起毛した布の凹凸（ノーマルマップ）と布の光沢（sheen）つき | 同上 |
| `hisui_print.stl` / `hisui_print.3mf` | 1 つにつながった単色の立体（mm 単位） | 3D プリンタ用 |
| `hisui.png` | レンダリング画像 | |
| `hisui_turntable.gif` | ぐるっと一周する GIF | |
| `hisui_plush.png` / `hisui_plush_turntable.gif` | ぬいぐるみ版の画像と GIF | |
| `hisui.pipe` | 元のスクリプト（`PLUSH=1` でぬいぐるみ版） | 色や形を直すとき |
| `plush_tex.py` | ぬいぐるみ版 GLB に布の凹凸を貼るスクリプト | |
| `hisui_mech.glb` / `hisui_mech.usdz` | メカ版のモデル（パーツ・色ごとに分かれている） | GLB と USDZ はふつう版と同じ使い道 |
| `hisui_mech.png` / `hisui_mech_turntable.gif` | メカ版の画像と GIF | |
| `hisui_mech.pipe` | メカ版のスクリプト | |

## 色

| 部分 | 色 |
|---|---|
| 頭・体の背中側 | `#1688b3` |
| 翼・尾 | `#0f6a96` |
| 背中の筋・翼の点 | `#3fd3e3` |
| お腹・目の帯 | `#ee7b2c` |
| のど・首の横の白い点 | `#f7f3ea` |
| くちばし・目 | `#18181c`（ぬいぐるみ版のくちばしは `#2a2a30` のフェルト） |
| 足 | `#e5503a` |

## ぬいぐるみ版

- 画像と GIF の毛並みは、Bob が短い毛（約 1 mm）を実際に生やしてレンダリングしたもの。
  体と頭は毛が下・後ろ向きに流れ、くちばしと足はフェルト、目はつやのあるプラスチックの目玉。
- GLB には毛そのものは入らない（入れると 4 万本で 25 MB になり、ぬいぐるみより毛むくじゃらに見える）。
  代わりに、毛足の凹凸を描いた画像（ノーマルマップ）を貼り、布の光沢（sheen）をつけている。
  近くで見ると起毛した布に見える。光沢の効き方はビューアーによって違う。
- 色の模様は上に重ねたシールではなく、はめ込みのパーツにしてある（下の毛が突き抜けないように）。

## メカ版

ひすいを鳥型のロボットにしたオリジナルデザイン。高さ約 15 cm（アンテナの先まで 157 mm）。

- 頭は角ばったヘルメット。オレンジの帯は装甲板、目はその中の八角形のカメラ（水色に光る）。
  くちばしはひし形断面のブレードで、根元に六角形のカラーがある。のどは白い装甲板。
- 胸と腹にオレンジの装甲板（ボルトと通気口つき）。背中にブースターパック、2 つのノズル、
  水色に光る背筋のライン、右肩に黄色と黒の警告ストライプのミサイルポッド。
- 翼は 3 枚重ねの装甲ブレードで、水色の点と「HISUI」の文字。尾は 3 枚の安定翼。
- 脚は逆関節（太もも → ひざは前、すね → かかとは後ろ）で、ピストンと関節軸がむき出し。足先は赤、爪は黒い金属。
- 装甲には使い込んだ汚れとこすれ（レンダリングのみ。GLB は色だけ）。
- 腕はない。翼の付け根に肩アーマーがある。

```sh
bob eval --scene --out hisui_mech.glb --out hisui_mech.usdz --render hisui_mech.png hisui_mech.pipe
```

## 3D プリントするとき

- `hisui_print.stl` は胴体・頭・翼・尾・くちばし・目・足を 1 つにまとめた、すき間のない立体。
  色の模様（お腹、目の帯、のど、背中の筋）は塗装する前提で入れていない。
- 底は平らで、お腹の底と足で立つ。頭の下側が大きく張り出すので、FDM ならサポート（ツリーサポート推奨）が必要。
- 大きさを変えるときはスライサーで拡大・縮小すればよい。

## 直し方

```sh
bob eval --scene --out hisui.glb --out hisui.usdz --render hisui.png hisui.pipe
```

ぬいぐるみ版は `--set PLUSH=1` をつける。GLB は Bob の `tools/glb_uv.py` で UV をつけてから布の凹凸を貼る。

```sh
bob eval --set PLUSH=1 --render hisui_plush.png hisui.pipe
bob eval --set PLUSH=1 --scene --out plush_bare.glb hisui.pipe
python3 path/to/bob/tools/glb_uv.py plush_bare.glb plush_uv.glb --scale 0.012
python3 plush_tex.py plush_uv.glb hisui_plush.glb
```

3D プリント用は、スクリプトの最後に全部をつなぐ 1 行を足して書き出す。

```sh
{ cat hisui.pipe; echo 'figure = _head | add(bodyshape(1) - _below) | add(_wings) | add(tail) | add(beak) | add(eyes) | add(feet) | mat("print", color="#1688b3")'; } \
  | bob eval --out hisui_print.stl --out hisui_print.3mf -
```

色は `hisui.pipe` の先頭の `def crown(m) = ...` などで変えられる。
