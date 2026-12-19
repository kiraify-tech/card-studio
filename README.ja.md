# Kiraify Card Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md)

Kiraify Card Studio は、Kiraify Tech が公開するオープンソースの Agent Skill です。文章や素材、参考画像から両面の名刺を制作・再現・編集し、編集可能な `json_card_v1` と表裏の PNG を書き出せます。**ローカルでの制作、プレビュー、書き出しに Kiraify アカウントは不要です。**

[Skill ZIP をダウンロード](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [ソースコード](kiraify-card-studio/) · [コントリビューションガイド（中国語）](CONTRIBUTING.md) · [ディスカッションに参加](https://github.com/kiraify-tech/card-studio/discussions)

![同梱のサンプルから書き出した編集可能な名刺の表面と裏面](examples/preview.png)

ローカルでのレンダリングには、[フォントの公式ダウンロード先](kiraify-card-studio/references/font-sources.md)を参照できます。

## インストールと使い方

| クライアント | インストール方法 |
| --- | --- |
| WorkBuddy | **Skills → Add Skill → Upload Skill** から Skill ZIP を選択します。 [公式ドキュメント](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | ZIP を展開し、`SKILL.md` を含む `kiraify-card-studio` フォルダーをプロジェクトの `.agents/skills/` に置きます。チャットの `/` メニューで Skill を選択します。 [公式ドキュメント](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | 展開した `kiraify-card-studio` フォルダーをプロジェクトの `.agents/skills/` に置き、チャットで `$kiraify-card-studio` を呼び出します。 |
| ChatGPT | アカウントとワークスペースで Skills のアップロードが利用できる場合は、ZIP をアップロードします。 [インストール手順（中国語）](kiraify-card-studio/references/chatgpt.md) |

[Skills CLI](https://www.skills.sh/docs) に対応するエージェントでは、GitHub から直接インストールできます。

```sh
npx skills add kiraify-tech/card-studio --skill kiraify-card-studio
```

> ネイビーとミントグリーンで両面の名刺を作ってください。Kiraify に接続せず、編集可能な JSON と表裏の PNG を書き出してください。

エージェントのアカウントとモデルの利用枠は、各プラットフォームのルールに従います。Kiraify に保存するときは、[Kiraify MCP](https://mcp.kiraify.com/mcp) に接続してログインします。新しい名刺を作成するか、メインの名刺のデザインを上書きできます。Kiraify の無料プランでは表裏のデザインを取り込めます。リストは既定のレイアウトを使い、ページ背景とリストの背景色を単色で指定できます。

## サンプルをローカルでレンダリング

Python 3.9 以降が必要です。リポジトリのルートで次のコマンドを実行すると、同梱のサンプルとフォントを使って画像を出力できます。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

Windows では仮想環境の Python として `.venv\Scripts\python.exe` を使います。表面、裏面、両面を並べたプレビュー、レイアウトレポートが生成されます。

## イラストの下に文字を配置する

[34 種類のレイアウト](kiraify-card-studio/references/compositions.md)と 14 種類のデザインを自由に組み合わせられます。`--composition caption` を指定すると、表面の文字をすべてイラストの下に配置する 4 種類のレイアウトから自動で選びます。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py compose \
  --profile kiraify-card-studio/assets/examples/sketchbook/skate_notes.json \
  --orientation portrait --style scrapbook --composition photo_caption \
  --image-share 70% --divider wave --framing breakout --out output/photo-wave
```

## 手描き風の名刺を試す

![手描き風の名刺の作例 6 点](examples/sketchbook.png)

両面印刷用のレイアウト 14 種と ImageGen で作成した架空のキャラクター 6 人を同梱しています。依存パッケージをインストールし、リポジトリのルートで以下を実行します。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-example --style tide_journal --out output/tide
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-draft output/tide --out output/tide-plan.json
```

`output/tide/v2/proof.png` でレイヤーの仕上がりを確認できます。2 番目のコマンドは、両面の人物画像を一度に差し替えられるテンプレートの下書きを保存します。いずれもファイルをアップロードしません。

[作例一覧](kiraify-card-studio/references/print-release.md) · [印刷レイアウト](kiraify-card-studio/references/print-studio.md)

## コントリビューション

- 名刺のスタイルやテンプレート、使い勝手については [Discussions](https://github.com/kiraify-tech/card-studio/discussions) で話し合えます。
- 不具合の報告やテンプレートの提案には [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose) を利用できます。可能であれば再現用のサンプルを添えてください。
- テンプレート、デザインルール、レンダラー、翻訳、テストへの変更は、Fork して Pull Request を送ってください。 [JSON の仕様](kiraify-card-studio/references/json-contract.md) · [デザイン文法](kiraify-card-studio/references/design-grammar.md)

Kiraify が作成したコード、ドキュメント、テンプレートは v2.4.1 から [Apache License 2.0](LICENSE) が適用されます。以前に [MIT ライセンス](https://github.com/kiraify-tech/card-studio/blob/b387cbd1b7907e74810072c4c0f2f3dbb2226040/LICENSE) で公開した配布物には引き続き同ライセンスが適用されます。同梱のフォント、QR コードライブラリ、検出モデルには [それぞれのライセンス](THIRD_PARTY_NOTICES.md) が適用されます。
