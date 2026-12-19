# 按主题构图和逐层用光

先看透明原图，确认要保留的表情、动作、道具和已有截边。需要手动保护的细节优先于自动建议。把用户给的主题词放在参数里，保留真实的姓名和职业。自动选择依靠关键词和轮廓测量，脚本无法判断画中人物的故事或身份。

## 两种输出

从 Skill 根目录执行。下面的示例使用随包的虚构人物洛潮，均为本地操作。替换人物时，使用自己的资料文件，其 `frontImageUrl` 指向相对路径下的透明立绘。

```bash
python scripts/card_studio.py compose --theme 棱镜 --profile assets/examples/sketchbook/tide_journal.json --orientation portrait --out result/poster
python scripts/card_studio.py print-card --style auto --theme 棱镜 --profile assets/examples/sketchbook/tide_journal.json --wordmark Flux --character-name 光谱漫游 --out result/stage
python scripts/card_studio.py print-card --style auto --theme 黑胶 --profile assets/examples/sketchbook/tide_journal.json --wordmark Swell --character-name 深海回声 --out result/record
python scripts/card_studio.py print-sheet result/stage result/record --out result/pair.png
python scripts/card_studio.py print-draft result/stage --out result/plan.json
```

- `compose --theme` 在通用语法中选版，适合强调可编辑文字、正反面信息、横竖版和二维码。主题也可用杂志、拼贴、蕾丝、偶像、海报、Y2K、极繁、赛博或酸性。双人传 `--partner` 后选双人语法。手选通用语法用 `compose --style`。通用稿另按[分层导出](layered-design.md)选择允许移动的图层。
- `print-card --style auto` 在下表四款中挑选，出分层校样、可换图 App 设计和 V2 草稿。可省略 `--theme`。指定印刷构图时直接用 `--style 构图ID`，十四款都可用。其余十款保留原来的默认视觉。
- 指定主题优先，随后看职业和人物宽高、重心、下沿截断及脸部候选。用 `selection.json` 检查推荐分数和轮廓信息。印刷稿另记选中构图与头像框。脚本会取脸部候选或轮廓上方的密集区域。帽子、手势、横向长发和多人画面可能导致误选。打开背面圆章检查，必要时按原图像素用 `--portrait-box 左 上 右 下` 重做，单独指定背面可加 `--detail-box`。

| 通用语法 | 印刷构图 | 人物与版式 | 正面 / 背面材质 |
| --- | --- | --- | --- |
| `vinyl_sleeve` 唱片封套 | `sound_press` 黑胶声场 | 电台或音乐主题，唱片标签取头肩像，按重心交换文字栏与唱片位置 | 沟纹局部反光 / 镭射弧线 |
| `prismatic_light` 棱镜光谱 | `prism_stage` 棱镜舞台 | 舞者或滑板运动，随姿态调整文字侧、光谱和全身框 | 镭射星轨 / 玻璃圆环 |
| `botanical_window` 植物花窗 | `glass_house` 琉璃花房 | 花艺或植物，圆形头像随下沿裁切调整窗口，人物色调影响花瓣 | 玻璃花枝 / 花瓣反光 |
| `moonlit_scroll` 月下长卷 | `lunar_gate` 月影回廊 | 古风与山水，纵长轮廓配合月轮，脚步前保留空隙 | 芦苇虚化 / 玻璃流云 |

## 动态材质

上述四款默认有材质。用 `--finish none` 保留纯视差，`--finish auto` 启用默认材质，旧款使用局部反光。指定下表任一 ID 可覆盖双面材质。不同图层需要不同效果时，修改 `layers.json`，再从原始稿导出。

```json
{
  "front": {
    "hero": 0.22,
    "light-trail": {"depth": 0.41, "effect": {"id": "holographic", "params": {"strength": 0.83}}}
  },
  "back": {
    "hero": 0.16,
    "halo": {"depth": 0.32, "effect": {"id": "glass", "params": {"strength": 0.65}}}
  }
}
```

```bash
python scripts/card_studio.py layers result/stage/design.json --profile result/stage/profile.json --plan result/stage/layers.json --out result/alternative
```

| 材质 ID | 实际效果 |
| --- | --- |
| `holographic` | 彩色光谱沿当前图层对角线移动 |
| `glass` | 冷色透光和双高光模拟玻璃表面，不扭曲背景 |
| `specular` | 较窄的暖白高光，仅照亮有墨的局部 |
| `depth_blur` | 根据倾斜幅度让指定图层逐渐虚化，最大模糊半径参数为 3 个逻辑像素 |

保留数字景深写法，或在每层设置一个效果和 0 到 1 的强度。倾角为零、强度为零或 App 开启减少动态效果时保持静态。姓名、联系字段、二维码和底稿保持清晰。检查 `v2/*-left.png`、`v2/*-right.png` 和 `v2/layer-report.json`，注意模糊边缘是否接近文字。

`card.kiraify` 的动态材质需要支持对应 ID 的客户端。旧版只能显示原图层和已有视差。换图模板把人物留在底稿，默认仅装饰带材质，避免替换后还有旧头像。单独导出的 alternative 草稿不会改动原模板。生成换图计划前复查原目录下的 `v2` 草稿、素材和文件名，参见[换图稿校验](print-release.md)。
