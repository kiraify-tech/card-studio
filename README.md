# Kiraify Card Studio

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

Kiraify Card Studio is an open-source Agent Skill from Kiraify Tech. Design, recreate, and edit two-sided business cards from a brief, assets, or a reference image. Export editable `json_card_v1` and PNGs for both sides. **Local design, preview, and export work without a Kiraify account.**

[Download the Skill ZIP](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [Browse the source](kiraify-card-studio/) · [Contribution guide (Chinese)](CONTRIBUTING.md) · [Join the discussion](https://github.com/kiraify-tech/card-studio/discussions)

![Front and back of an editable business card rendered from the included example](examples/preview.png)

[Original font downloads](kiraify-card-studio/references/font-sources.md) are available for local rendering.

## Install and use

| Client | Install |
| --- | --- |
| WorkBuddy | Open **Skills → Add Skill → Upload Skill** and select the Skill ZIP. [WorkBuddy documentation](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | Unzip the package, copy the `kiraify-card-studio` folder containing `SKILL.md` into your project's `.agents/skills/`, then select the skill with `/` in chat. [TRAE documentation](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | Copy the extracted `kiraify-card-studio` folder into your project's `.agents/skills/` and invoke `$kiraify-card-studio` in chat. |
| ChatGPT | Upload the ZIP through the Skills entry point if your account and workspace provide one. [Installation notes (Chinese)](kiraify-card-studio/references/chatgpt.md) |

For agents supported by the [Skills CLI](https://www.skills.sh/docs), install directly from GitHub.

```sh
npx skills add kiraify-tech/card-studio --skill kiraify-card-studio
```

> Make a two-sided business card in deep navy and mint. Export editable JSON and PNGs of both sides without connecting to Kiraify.

Your agent's account and model usage follow its own platform rules. To save a design to Kiraify, connect [Kiraify MCP](https://mcp.kiraify.com/mcp) and sign in. You can create a card or replace the design on your primary card. The free Kiraify plan supports both card faces, the default list layout, and solid colors for the page background and the list surface.

## Render the example locally

With Python 3.9 or newer, run this from the repository root. It uses the included example and fonts.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

On Windows, use `.venv\Scripts\python.exe` for commands that invoke Python from the virtual environment. The output includes a front image, a back image, a combined preview, and a layout report.

## Place text below the illustration

Pair any of [34 front layouts](kiraify-card-studio/references/compositions.md) with any of 14 design grammars. Use `--composition caption` to choose automatically among four layouts that keep all front text below the illustration.

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py compose \
  --profile kiraify-card-studio/assets/examples/sketchbook/skate_notes.json \
  --orientation portrait --style scrapbook --composition photo_caption \
  --image-share 70% --divider wave --framing breakout --out output/photo-wave
```

## Try a hand-drawn card

[Choose a layout and layer finishes](kiraify-card-studio/references/optical-layouts.md)

![Six hand-drawn example cards](examples/sketchbook.png)

The Skill includes fourteen two-sided print layouts and six fictional characters created with ImageGen. After installing the dependencies above, run these commands from the repository root.

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-example --style tide_journal --out output/tide
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-draft output/tide --out output/tide-plan.json
```

Open `output/tide/v2/proof.png` to check the layers. The second command writes a local plan for a replaceable portrait on both sides. Neither command uploads anything.

[Example catalog](kiraify-card-studio/references/print-release.md) · [Print layouts](kiraify-card-studio/references/print-studio.md)

## Contribute

- Share design ideas and feedback in [Discussions](https://github.com/kiraify-tech/card-studio/discussions).
- Report a bug or propose a template in [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose). Include a reproducible example when possible.
- Fork the repo and open a pull request for templates, design rules, rendering, translations, or tests. See the [JSON format](kiraify-card-studio/references/json-contract.md) and [design grammar](kiraify-card-studio/references/design-grammar.md).

Original Kiraify code, documentation, and templates are under the [Apache License 2.0](LICENSE) starting with v2.4.1. Earlier distributions under [MIT](https://github.com/kiraify-tech/card-studio/blob/b387cbd1b7907e74810072c4c0f2f3dbb2226040/LICENSE) retain that license. Bundled fonts, the QR library, and the detection model retain their [third-party licenses](THIRD_PARTY_NOTICES.md).
