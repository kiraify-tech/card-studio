# Kiraify 綺跡名片工作室

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md)

綺跡名片工作室是 Kiraify Tech 提供的開放原始碼 Agent Skill。可用文案、素材或參考圖片製作、重製與編輯雙面名片，匯出可編輯的 `json_card_v1` 和正反面 PNG。**在本機製作、預覽及匯出皆無須登入綺跡。**

[下載 Skill ZIP](https://github.com/kiraify-tech/card-studio/releases/latest/download/kiraify-card-studio-skill.zip) · [檢視原始碼](kiraify-card-studio/) · [貢獻指南（簡體中文）](CONTRIBUTING.md) · [參與共創](https://github.com/kiraify-tech/card-studio/discussions)

![隨附範例輸出的可編輯名片正反面](examples/preview.png)

本機渲染可參考[字型原始下載連結](kiraify-card-studio/references/font-sources.md)。

## 安裝與使用

| 用戶端 | 安裝方式 |
| --- | --- |
| WorkBuddy | 開啟 **技能 → 新增技能 → 上傳技能**，選擇 Skill ZIP。 [官方說明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) |
| TRAE | 解壓縮後，將包含 `SKILL.md` 的 `kiraify-card-studio` 資料夾放進專案的 `.agents/skills/`，在對話中用 `/` 選擇 Skill。 [官方說明](https://docs.trae.cn/ide_skills?lang=zh) |
| Codex | 將解壓縮後的 `kiraify-card-studio` 放進專案的 `.agents/skills/`，在對話中呼叫 `$kiraify-card-studio`。 |
| ChatGPT | 若帳號和工作區提供 Skills 上傳入口，即可上傳 ZIP。 [安裝說明（簡體中文）](kiraify-card-studio/references/chatgpt.md) |

支援 [Skills CLI](https://www.skills.sh/docs) 的用戶端也可以直接從 GitHub 安裝。

```sh
npx skills add kiraify-tech/card-studio --skill kiraify-card-studio
```

> 做一張深藍與薄荷綠的雙面名片。無須連線至綺跡，請匯出可編輯 JSON 和正反面 PNG。

各用戶端的帳號和模型用量依平台規則而定。要將設計儲存到綺跡時，請連線至 [Kiraify MCP](https://mcp.kiraify.com/mcp) 並登入，即可建立新名片或覆蓋主名片的設計。綺跡免費帳號可匯入雙面卡面，使用預設清單樣式，並自訂頁面純色背景與清單底色。

## 在本機輸出範例

需要 Python 3.9 或更新版本。在儲存庫根目錄執行以下指令，即可使用隨附的範例與字型。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r kiraify-card-studio/scripts/requirements.txt
.venv/bin/python kiraify-card-studio/scripts/card_studio.py render \
  kiraify-card-studio/assets/examples/minimal.json \
  --profile kiraify-card-studio/assets/examples/profile.json \
  --out output
```

Windows 請使用 `.venv\Scripts\python.exe` 執行相應的 Python 指令。輸出包含正面、背面、並排預覽與版面報告。

## 試做上圖下文名片

[34 種通用構圖](kiraify-card-studio/references/compositions.md)可自由搭配 14 套設計語法。使用 `--composition caption`，可自動從四種落款中挑選，將正面文字全部排在圖片下方。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py compose \
  --profile kiraify-card-studio/assets/examples/sketchbook/skate_notes.json \
  --orientation portrait --style scrapbook --composition photo_caption \
  --image-share 70% --divider wave --framing breakout --out output/photo-wave
```

## 試做手繪名片

![六款手繪名片範例](examples/sketchbook.png)

套件提供十四款雙面印刷構圖與六位由 ImageGen 生成的虛構角色。依照上文安裝相依套件後，在儲存庫根目錄執行以下指令。

```sh
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-example --style tide_journal --out output/tide
.venv/bin/python kiraify-card-studio/scripts/card_studio.py print-draft output/tide --out output/tide-plan.json
```

開啟 `output/tide/v2/proof.png` 查看分層校樣。第二個指令會建立正反面同步換圖的本機範本計畫。兩個指令都不會上傳檔案。

[範例目錄](kiraify-card-studio/references/print-release.md) · [印刷構圖](kiraify-card-studio/references/print-studio.md)

## 參與共創

- 在 [Discussions](https://github.com/kiraify-tech/card-studio/discussions) 討論名片風格、範本及使用體驗。
- 在 [Issues](https://github.com/kiraify-tech/card-studio/issues/new/choose) 回報問題或提出範本提案，可附上可重現的範例。
- Fork 後送出 Pull Request，共同開發範本、設計規則、渲染器、翻譯或測試。請參考 [JSON 格式](kiraify-card-studio/references/json-contract.md) 與 [設計語法](kiraify-card-studio/references/design-grammar.md)。

Kiraify 原創程式碼、文件與範本自 v2.4.1 起採用 [Apache-2.0 授權](LICENSE)。先前以 [MIT 授權](https://github.com/kiraify-tech/card-studio/blob/b387cbd1b7907e74810072c4c0f2f3dbb2226040/LICENSE) 發布的內容仍適用原授權。隨附字型、QR Code 函式庫與偵測模型保留各自的 [第三方授權](THIRD_PARTY_NOTICES.md)。
