[English](README.md) | 日本語

# 3Dモデル

GOTOKU-55の3Dモデルを置いているフォルダです。すべてをプリントする必要はありません。  
どの部品が必要かは、製作方法の[3Dプリント品](../docs/BUILD_ja.md#3dプリント品)を見て選んでください。

- **STL** は3Dプリント用です。GitHub上で開くと立体表示で形を確認することもできます。
- **STEP** はCADデータです。金属プリントを発注するときや、形状を変更したいときに使います。

## プリントする部品

### 腕

いずれか1つの版を選びます。2つの分割版は、同じ床（センサレンズのカバー）を使います。

| 名前 | 版 | 材料 | ファイル |
|---|---|---|---|
| `gotoku55-arm` | ボールベアリング用 一体版 | PLA | [STL](gotoku55-arm.stl)、[STEP](gotoku55-arm.step) |
| `gotoku55-arm-split-metal` | ボールベアリング用 分割版 | 金属 | [STL](gotoku55-arm-split-metal.stl)、[STEP](gotoku55-arm-split-metal.step) |
| `gotoku55-btu-arm` | BTU用 分割版 | 金属 | [STL](gotoku55-btu-arm.stl)、[STEP](gotoku55-btu-arm.step) |
| `gotoku55-arm-split-floor` | 分割版の床（2つの版で共通） | PLA | [STL](gotoku55-arm-split-floor.stl)、[STEP](gotoku55-arm-split-floor.step) |

### 筐体

この筐体の代わりに、公式のsmall-btu v4筐体も使えます。トップとボトムは組で使います。v4のトップやボトムとは組み合わせられません。

| 名前 | 部品 | ファイル |
|---|---|---|
| `gotoku55-case-top` | 筐体トップ | [STL](gotoku55-case-top.stl) |
| `gotoku55-case-bottom` | 筐体ボトム | [STL](gotoku55-case-bottom.stl)、[STEP](gotoku55-case-bottom.step) |

### 奥のボタン用の部品（任意）

奥の4つのボタンを12mm高くする部品です。ボタンの上に接着します。1つのファイルに4個分が入っています。

| 名前 | 組み合わせる腕 | ファイル |
|---|---|---|
| `btnplus` | ボールベアリング用 | [STL](btnplus.stl) |
| `btnplus-btu` | BTU用（外側の2個は、腕に当たらないように切り欠いてあります） | [STL](btnplus-btu.stl) |

## 参考用のモデル

プリント用ではありません。

| 名前 | 内容 | ファイル |
|---|---|---|
| `gotoku55-assembled` | GOTOKU筐体、一体版の腕、`btnplus`、55mm球を組み立てた状態です。ベアリングは含みません。 | [STL](gotoku55-assembled.stl) |
| `gotoku55-btu-assembled` | GOTOKU筐体、BTU用の腕と床、BTU、`btnplus-btu`、55mm球を組み立てた状態です。 | [STL](gotoku55-btu-assembled.stl) |
| `IS-05SNM` | 井口機工製作所の小型BTU、IS-05SNMのモックアップです。配置の検討用です。 | [STL](IS-05SNM.stl) |

## 位置と向き

`IS-05SNM` 以外のモデルは、すべて同じ座標で作ってあります。CADで複数のモデルを読み込むと、組み立てた状態の位置に並びます。

- 単位はmmです。
- +Yが奥、+Zが上です。
- ボールの中心は (0, -11.07, 59) です。

そのままではプリントに適した向きになっていないものもあります。たとえば筐体トップは、天面が下になるように裏返してプリントします。

## BTU用の腕を作るスクリプト

[gotoku55_btu_arm.py](gotoku55_btu_arm.py) は、[CadQuery](https://github.com/CadQuery/cadquery)で `gotoku55-btu-arm` を生成するスクリプトです。形状を変更したいときだけ使います。寸法はスクリプトの先頭にまとめてあります。

```sh
pip install cadquery shapely trimesh
python gotoku55_btu_arm.py
```

このフォルダの `gotoku55-arm-split-metal.step` を読み込み、その土台部分を使います。`gotoku55-btu-arm` のSTLとSTEPは上書きされます。

## ライセンス

このフォルダのファイルに適用されるライセンスです。全文は [LICENSE](../LICENSE) を見てください。

Copyright (C) 2026 Kotaro WAJIKI  
Based on ploopy-adept-small-btu v4 and v5, Copyright (C) Fabricio Bastian  
Licensed under the GNU General Public License v3.0
