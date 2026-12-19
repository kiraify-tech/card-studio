# 同一张立绘对照构图与设计语法

通用构图决定正面人物框、图案范围、刊头、姓名、身份和分隔线的位置。设计语法决定字体、色板、装饰、字段和背面样式。两者分别选定，横版和竖版分别排版。印刷构图仍然由 `print-card` 提供。

## 用包内的阿跃复现对照

从 Skill 目录运行。第一、二张只换构图，第一、三张只换语法。每次指定新的输出目录。

```bash
python scripts/card_studio.py grammars
python scripts/card_studio.py grammars --composition triptych
python scripts/card_studio.py compose --profile assets/examples/sketchbook/skate_notes.json --density rich --style vinyl_sleeve --composition left_folio --out demo-a
python scripts/card_studio.py compose --profile assets/examples/sketchbook/skate_notes.json --density rich --style vinyl_sleeve --composition triptych --out demo-b
python scripts/card_studio.py compose --profile assets/examples/sketchbook/skate_notes.json --density rich --style cybercore --composition left_folio --out demo-c
```

- 加 `--orientation portrait` 观察竖版。用同一份资料、画幅和 `--subject-scale` 比较。切换语法时，主图位置和大小保持不变，文字按实际字体度量。换正面构图时，背面继续使用当前语法。
- 普通单人卡默认会尝试自动构图。显式指定 `--composition auto` 时，先按人物比例、贴底需求、字号空间和重心筛出六个候选，再按语法偏好和可读性评分。长文案、半身图和两个人物需逐张检查。
- 指定某个 ID 时，只在这套布局内重试。装饰干扰正文时尝试加入纸色衬底。仍无法通过高清与 340 像素校验时，报告错误，不会暗中换构图或删字段。用 `fit-report.json` 的 `candidates.front` 查看选中行与淘汰原因。
- 单人试排 `dual_character` 时显式选择一个共享构图，沿用双人风格的重叠圆环和配色。实际双人用 `--partner` 提供第二张图。未指定构图的双人 CP 预设仍需两张图。连续追影与底片连格仅为单人版生成复像。
- `--composition edition` 复现上一版的风格专属构图。`--classic` 使用更早的色板与布局。八个旧布局 ID 见 `legacyCompositions`。原语参数和旧色板模式沿用原版管线。新建通用风格只需在语法文件中定义 `edition` 等设计字段。
- 主图切口应贴底时使用 `--subject-anchor bottom`。带底部文字栏的布局可能无法满足强制贴底，可换左图右刊。用 `--subject-anchor frame` 可主动保留画框边距。

## 上图下文

用户说「图在上、字在下」「人物下面只放名字」「手伸出相框但不要压字」时，使用这一组。上方保留主图和装饰，正面所有可见文字都在下方。没有装饰刊头，人物大字报也不在图内重复姓名。背面继续由所选语法排版。

| 构图 | 适用内容 | 推荐语法 | 默认图高（竖 / 横） |
| --- | --- | --- | --- |
| 留白签名 `signature_footer` | 居中署名，随文字宽度收放两侧的线与星 | `japanese_editorial` | 75% / 70% |
| 相纸题注 `photo_caption` | 相纸留边，姓名、身份、可选账号分层排列 | `scrapbook` | 68% / 65% |
| 跨线徽章 `crest_bridge` | 徽章骑在交界线上，人物和文字分别给徽章留位 | `neo_y2k` | 69% / 66% |
| 应援票根 `ticket_footer` | 昵称与身份分栏，可选账号和格旗放在票根内 | `acid_graphics` | 72% / 68% |

上表仅给出搭配建议。固定构图后换 `--style`，日系杂志、拼贴手账、Neo-Y2K 和酸性平面分别提供落日、城市、星环和速度线。其他通用语法也可以独立选用。相纸和票根会显示非空的 `socialLinks[0].identifier`，其余正面字段遵循语法的 `frontFields`。需要正面只有姓名时，选留白签名或跨线徽章，保留完整资料，在自定义语法中把 `content.frontFields` 设为 `["name"]`。

```bash
python scripts/card_studio.py grammars --composition caption
python scripts/card_studio.py compose --profile assets/examples/sketchbook/skate_notes.json --style scrapbook --orientation portrait --density rich --composition photo_caption --out photo
python scripts/card_studio.py compose --profile assets/examples/sketchbook/skate_notes.json --style scrapbook --orientation portrait --density rich --composition photo_caption --image-share 70% --divider wave --framing breakout --out photo-wave
```

- 只指定 `--composition caption` 时，在四种下栏中自动选择。锁定构图用上表 ID。只指定下列图文参数也会进入这一组。普通 `auto` 延续原有 30 种构图的推荐范围。
- `--image-share` 接受 `0.5` 至 `0.8` 或 `50%` 至 `80%`，表示从卡顶到分界线的高度比例，包含上边距。省略时先试表中比例，排不下时每次让出 7 个百分点给正文，最低 50%。指定比例时保持不变，排不下就报错。长昵称、多行称谓先留 30% 至 40% 的文字空间。
- `--divider` 可选 `seamless` 无分隔线、`line` 直线、`fade` 渐隐、`diagonal` 斜切、`wave` 波浪或 `torn` 撕边。分界装饰位于人物下层，渐隐和撕边在有色背景上更明显。
- `--framing contained` 将人物限制在上方画框内。`--framing breakout` 允许手脚跨过背景框的侧边或上边，保留文字净区。实际越界程度取决于素材比例。半身切口默认贴住图底或徽章上沿。用 `--subject-anchor frame` 可改为框内居中。强制贴卡底的 `bottom` 和 `--masthead` 均与这组构图冲突。
- 换人物或改文案后，用新资料重新运行 `compose`。对照 `fit-report.json` 选中行的 `parameters.panel` 与 `design-ir.json` 的 `faces.front.compositionSlots.splitY`，检查人物底边、徽章和全部文字。编辑器内直接替换图片不会触发这个求解过程。

## 其余 30 种构图

下表描述横版。竖版沿用相应的图文关系，上图下文的动态框位可用 `grammars --composition caption` 查看。其余位置见[构图库](../grammar/compositions.json)。

| 组别 | 名称 | ID | 布局 |
| --- | --- | --- | --- |
| 分栏 | 左图右刊 | `left_folio` | 人物占左侧大栏，右栏依次排刊头与署名。 |
| 分栏 | 右图书脊 | `right_spine` | 用一条窄书脊隔开人物与靠边排齐的文字。 |
| 分栏 | 三分交点 | `thirds` | 人物落在右侧三分线，左上刊头与左下署名拉开。 |
| 分栏 | 三联画 | `triptych` | 刊头、人物和身份分别放入三栏，让人物占据中轴。 |
| 分栏 | 侧边索引 | `side_index` | 窄竖刊头、偏左主图和右下索引构成不等宽栏。 |
| 中轴 | 中轴冠题 | `axis_crown` | 刊头居上，主体与落款沿中央纵轴排列。 |
| 中轴 | 双翼舞台 | `axis_wings` | 人物贯穿中央，两侧文字沿水平中线对望。 |
| 中轴 | 台座落款 | `base_stage` | 大人物立在宽台座上，刊名、姓名和身份沿底边并列。 |
| 中轴 | 顶栏横幅 | `sky_band` | 身份和刊名排成顶栏，下方宽画幅留给人物动作。 |
| 中轴 | 双折门 | `gatefold` | 左右窄边包围主体，刊头与身份分居卡面两端。 |
| 动势 | 上升对角 | `ascending` | 人物向右上跃起，左下署名压住重心。 |
| 动势 | 下落对角 | `descending` | 人物靠左下，右上形成紧凑的文字块。 |
| 动势 | 对角夹角 | `cross_corner` | 主图夹在左上刊头与右下署名之间，视线穿过卡面。 |
| 动势 | 连续追影 | `speed_trail` | 两道浅色动作残影向左展开，主图完整留在最前。 |
| 动势 | 斜坡破框 | `slope` | 斜带横贯画面，人物跨出底图，刊头与落款沿坡错开。 |
| 取景 | 圆形取景 | `aperture` | 圆形大框限定视觉中心，外侧上下分置刊头与落款。 |
| 取景 | 越界相框 | `breakout` | 人物大于背景画框，手脚伸进留白。 |
| 取景 | 底片连格 | `contact_strip` | 三个连续画格以浅色复像引出主角，下方保留整行资料。 |
| 取景 | 留边装裱 | `inner_mat` | 人物缩进宽白边，签名在框外独立成栏。 |
| 取景 | 撕口副券 | `ticket_stub` | 以虚线隔开窄副券，竖向刊头与主票的姓名相互独立。 |
| 留白 | 角落小印 | `quiet_seal` | 缩小图像置于右下角，左侧文字舒展，大面积保留纸色。 |
| 留白 | 藏书签 | `bookplate` | 小幅居中图与侧边书签构成长短对照。 |
| 留白 | 巨型刊头 | `headline` | 刊头先占据大半版心，人物与姓名错落在相对的角落。 |
| 留白 | 低地平线 | `low_horizon` | 将画面压低，在地平线两端分配人物与落款。 |
| 留白 | 页边批注 | `margin_note` | 图像悬在左上，身份压至右下，用引线连接两区。 |
| 编排 | L 形围合 | `l_frame` | 竖刊头和横向署名沿两条相邻的边围合主图。 |
| 编排 | 模块拼版 | `mosaic` | 以宽窄方格分别容纳人物、刊头、姓名与身份。 |
| 编排 | 叠页错位 | `stacked_sheets` | 稿纸向左上错开，人物贴近纸边，资料留在右侧。 |
| 编排 | 折线导读 | `zigzag` | 刊头在左上，人物偏右居中，署名与身份分置折线的两端。 |
| 编排 | 穿心横带 | `center_ribbon` | 一条横带贯穿画面。人物在左侧越出色块，右侧姓名落在带内。 |

## 调整布局

每份配方只定义位置和图形结构。横版按 340 × 214，竖版按 214 × 340 标注。实际画布使用名片的精确比例。矩形数组依次为左上角坐标、宽和高。

- `subject` 是主图可用范围，`motif` 是语法图案范围。人物超出装饰框时仍保留完整轮廓。
- `masthead` 是刊头可见框，`rotation` 可转 90 或 −90 度。`identity` 排署名，`caption` 存在时单独排其余字段。
- `rules` 指定线段两端和可选线宽。`panels` 使用矩形、顶点列表、外框、圆环或撕线，颜色由语法提供。`echo` 记录水平偏移、垂直偏移和不透明度。
- `design-ir.json` 中的 `faces.front.compositionSlots` 保存选中的位置参数，`design.json` 只输出可编辑卡面。重新生成预览时检查四周圆角、手脚和小字。
