# ひすい（湊のカワセミキャラ）3Dモデル

![ひすい](hisui.png)

まるいちびキャラのカワセミ。高さ約 10 cm で作ってある（頭のてっぺんまで 96 mm、くちばしの先から尾まで 109 mm）。
[Bob](https://github.com/bndrwe/bob) のスクリプト `hisui.pipe` から書き出している。

## ファイル

| ファイル | 中身 | 使い道 |
|---|---|---|
| `hisui.glb` | 色つきモデル（パーツ・色ごとに分かれている） | Blender、three.js、Unity、Windows の 3D ビューアー、ブラウザのビューアーなど |
| `hisui.usdz` | 色つきモデル | iPhone・iPad でタップすると AR で机の上に置ける |
| `hisui_print.stl` / `hisui_print.3mf` | 1 つにつながった単色の立体（mm 単位） | 3D プリンタ用 |
| `hisui.png` | レンダリング画像 | |
| `hisui_turntable.gif` | ぐるっと一周する GIF | |
| `hisui.pipe` | 元のスクリプト | 色や形を直すとき |

## 色

| 部分 | 色 |
|---|---|
| 頭・体の背中側 | `#1688b3` |
| 翼・尾 | `#0f6a96` |
| 背中の筋・翼の点 | `#3fd3e3` |
| お腹・目の帯 | `#ee7b2c` |
| のど・首の横の白い点 | `#f7f3ea` |
| くちばし・目 | `#18181c` |
| 足 | `#e5503a` |

## 3D プリントするとき

- `hisui_print.stl` は胴体・頭・翼・尾・くちばし・目・足を 1 つにまとめた、すき間のない立体。
  色の模様（お腹、目の帯、のど、背中の筋）は塗装する前提で入れていない。
- 底は平らで、お腹の底と足で立つ。頭の下側が大きく張り出すので、FDM ならサポート（ツリーサポート推奨）が必要。
- 大きさを変えるときはスライサーで拡大・縮小すればよい。

## 直し方

```sh
bob eval --scene --out hisui.glb --out hisui.usdz --render hisui.png hisui.pipe
```

3D プリント用は、スクリプトの最後に全部をつなぐ 1 行を足して書き出す。

```sh
{ cat hisui.pipe; echo 'figure = body | add(head) | add(wings) | add(tail) | add(beak) | add(eyes) | add(feet) | mat("print", color="#1688b3")'; } \
  | bob eval --out hisui_print.stl --out hisui_print.3mf -
```

色は `hisui.pipe` の先頭の `def crown(m) = ...` などで変えられる。
