# 参与 Kiraify Card Studio 共创

欢迎改进模板、设计语法、排版渲染、文档翻译和客户端使用体验。中文、英文都可以。

## 开始讨论

- 有风格想法、使用问题或作品想分享时，打开 [Discussions](https://github.com/kiraify-tech/card-studio/discussions)。
- 遇到可复现的问题或准备提出模板时，使用 [Issue 模板](https://github.com/kiraify-tech/card-studio/issues/new/choose)。
- 准备提交修改时，Fork 仓库，使用普通分支提交 Pull Request。大型改动可以先开讨论对齐设计。

## 提交一个模板

从 [最小示例](kiraify-card-studio/assets/examples/minimal.json) 出发，按 [JSON 约定](kiraify-card-studio/references/json-contract.md) 制作 front 和 back。姓名、机构及联系方式使用虚构数据和可编辑文字图层。提交设计 JSON、预览和必要的素材来源。使用原创或允许再分发的素材，并保留对应的许可证。

想把版式加入预设时，参考 [预设目录](kiraify-card-studio/assets/templates/catalog.json)。建议检查正常尺寸和 340 px 宽度下的姓名、联系方式和裁切。

## 本地验证

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python -m unittest discover -s kiraify-card-studio/scripts -p 'test_*.py'
.venv/bin/python kiraify-card-studio/scripts/card_studio.py validate path/to/design.json
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render path/to/design.json --out output --strict
```

设计使用绑定字段时，渲染时加上 `--profile path/to/profile.json`。请在 Pull Request 里说明如何验证，以及使用了哪些外部素材。本仓库的新增原创贡献按 [Apache-2.0](LICENSE) 授权。第三方素材保持其原有许可。

## 从源码打包

用于本地安装和测试的 Skill ZIP 可以从当前分支生成。

```sh
.venv/bin/python kiraify-card-studio/scripts/package_skill.py \
  --format skill --out output/kiraify-card-studio-skill.zip
```
