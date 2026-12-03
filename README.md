# Kiraify Card Studio

绮迹名片工作室是 Kiraify Tech 的开源制卡 Skill。用文案、素材或参考图制作可编辑的双面名片，导出 `json_card_v1` 和正反面 PNG。**本地制作、预览和下载无需登录绮迹。**

Kiraify Card Studio is an open-source skill for creating editable, two-sided business cards. Export JSON and PNG locally without a Kiraify account.

[下载 Skill ZIP](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [查看 Skill 源码](kiraify-card-studio/) · [贡献指南](CONTRIBUTING.md) · [参与共创讨论](https://github.com/kiraify-tech/card-studio/discussions)

## 安装和使用

| 客户端 | 安装 |
| --- | --- |
| WorkBuddy | 打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，选择 Skill ZIP。 [官方说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | 解压后，把含 `SKILL.md` 的 `kiraify-card-studio` 文件夹放进项目的 `.agents/skills/`，在对话里用 `/` 选择 Skill。 [官方说明](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | 把解压后的 `kiraify-card-studio` 文件夹放进项目的 `.agents/skills/`，在对话里调用 `$kiraify-card-studio`。 |
| ChatGPT | 在账号和工作区提供的 Skills 上传入口选择 ZIP。 [安装说明](kiraify-card-studio/references/chatgpt.md) |

可以直接说「做一张深蓝和薄荷绿的双面名片。无需连接绮迹，请输出可编辑 JSON 和正反面 PNG。」宿主模型按所在平台的账号和额度规则使用。需要写入绮迹时，再连接 Kiraify MCP 并登录，可在绮迹选择新建或覆盖主名片设计。

## 在命令行试做一张卡

Python 3.9+。以下命令在仓库根目录运行，使用附带的名片示例和字体。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

Windows 使用 `.venv\Scripts\python.exe` 运行对应命令。输出包括正面、背面、并排预览和排版报告。

![可编辑双面名片的渲染示例](examples/preview.png)

## 可以一起做什么

- 用 [Discussions](https://github.com/kiraify-tech/card-studio/discussions) 讨论想做的名片风格、客户端体验或模板方向。
- 在 [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose) 报告问题或提议模板，附上可复现的示例。
- Fork 后提交 Pull Request，共创模板、设计语法、渲染器、翻译或测试。起点是 [JSON 格式](kiraify-card-studio/references/json-contract.md) 和 [设计语法](kiraify-card-studio/references/design-grammar.md)。

Kiraify 原创代码、文档和模板采用 [MIT 许可证](LICENSE)。字体、二维码库与检测模型的许可见 [第三方声明](THIRD_PARTY_NOTICES.md)。
