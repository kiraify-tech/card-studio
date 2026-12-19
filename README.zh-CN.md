# Kiraify 绮迹名片工作室

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

绮迹名片工作室是 Kiraify Tech 提供的开源 Agent Skill。用文案、素材或参考图制作、复刻和修改双面名片，导出可编辑的 `json_card_v1` 和正反面 PNG。**本地制作、预览和导出无需登录绮迹。**

[下载 Skill ZIP](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [查看源码](kiraify-card-studio/) · [贡献指南](CONTRIBUTING.md) · [参与共创](https://github.com/kiraify-tech/card-studio/discussions)

![随包示例渲染出的可编辑名片正反面](examples/preview.png)

本地渲染可参考[字体原始下载地址](kiraify-card-studio/references/font-sources.md)。

## 安装和使用

| 客户端 | 安装 |
| --- | --- |
| WorkBuddy | 打开 **技能 → 添加技能 → 上传技能**，选择 Skill ZIP。 [官方说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | 解压后，将含 `SKILL.md` 的 `kiraify-card-studio` 文件夹放进项目的 `.agents/skills/`，在对话中用 `/` 选择 Skill。 [官方说明](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | 将解压后的 `kiraify-card-studio` 放进项目的 `.agents/skills/`，在对话中调用 `$kiraify-card-studio`。 |
| ChatGPT | 若账号和工作区开放 Skills 上传入口，可直接上传 ZIP。 [安装说明](kiraify-card-studio/references/chatgpt.md) |

支持 [Skills CLI](https://www.skills.sh/docs) 的客户端也可从 GitHub 直接安装。

```sh
npx skills add kiraify-tech/card-studio --skill kiraify-card-studio
```

> 做一张深蓝和薄荷绿的双面名片。无需连接绮迹，请导出可编辑 JSON 和正反面 PNG。

宿主平台的账号和模型额度按各平台规则使用。要保存到绮迹时，连接 [Kiraify MCP](https://mcp.kiraify.com/mcp) 并登录，即可选择新建名片或覆盖主名片设计。绮迹免费账号支持导入双面卡面，使用默认列表样式，并自定页面纯色背景和列表底色。

## 在本地渲染示例

需要 Python 3.9 或更新版本。在仓库根目录运行以下命令，使用随包附带的示例和字体。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

Windows 使用 `.venv\Scripts\python.exe` 运行相应 Python 命令。输出包括正面、背面、并排预览和排版报告。

## 试做上图下文名片

[34 种通用构图](kiraify-card-studio/references/compositions.md)可独立搭配 14 套设计语法。使用 `--composition caption`，可以从四种落款中自动选择，正面文字全部留在图下。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py compose \
  --profile kiraify-card-studio/assets/examples/sketchbook/skate_notes.json \
  --orientation portrait --style scrapbook --composition photo_caption \
  --image-share 70% --divider wave --framing breakout --out output/photo-wave
```

## 试做手绘名片

[按主题选构图和材质](kiraify-card-studio/references/optical-layouts.md)

![六款手绘示例名片](examples/sketchbook.png)

随包提供十四款双面印刷构图和六位由 ImageGen 生成的虚构角色。按上文安装依赖后，在仓库根目录运行以下命令。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-example --style tide_journal --out output/tide
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-draft output/tide --out output/tide-plan.json
```

打开 `output/tide/v2/proof.png` 查看分层校样。第二条命令生成正反面联动换图的本地模板计划。两条命令都不会上传文件。

[示例目录](kiraify-card-studio/references/print-release.md) · [印刷构图](kiraify-card-studio/references/print-studio.md)

## 参与共创

- 在 [Discussions](https://github.com/kiraify-tech/card-studio/discussions) 讨论名片风格、模板和使用体验。
- 在 [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose) 报告问题或提交模板提案，方便时附上可复现的示例。
- Fork 后发 Pull Request，共创模板、设计规则、渲染器、翻译或测试。可参考 [JSON 格式](kiraify-card-studio/references/json-contract.md) 和 [设计语法](kiraify-card-studio/references/design-grammar.md)。

Kiraify 原创代码、文档和模板自 v2.4.1 起采用 [Apache-2.0 许可](LICENSE)。此前按 [MIT 许可](https://github.com/kiraify-tech/card-studio/blob/b387cbd1b7907e74810072c4c0f2f3dbb2226040/LICENSE) 发布的内容仍适用原许可。随包字体、二维码库和检测模型保留各自的 [第三方许可](THIRD_PARTY_NOTICES.md)。
