# 双面模板与排版

用同一份 `profile.json` 对照版式。请按照主图是近景头像、半身图或全身立绘，以及姓名和资料的长度来选。二十二套预设都提供独立正反面和可编辑的文字、照片、形状图层，纸页、暮紫、午夜和角色色板可以交叉使用。

| ID | 方向 | 正面 | 背面 |
| --- | --- | --- | --- |
| `folio` | 横 | 书页题签配右栏图片 | 题词和侧图 |
| `hero-left` | 横 | 左侧立绘，右侧姓名称谓 | 左侧题词，右侧近景 |
| `split-poster` | 横 | 独立大标题，下面是立绘和配布信息 | 安静的题词与侧图 |
| `cameo` | 横 | 圆形头像框配身份栏 | 小圆章配自介 |
| `ticket` | 横 | 主票根和人物副券 | 自介、右栏小窗，可放码 |
| `type-led` | 横 | 大字署名，右上角可放小图 | 书刊式题词和线饰 |
| `polaroid` | 竖 | 上照片或月相，下方独立题签 | 自介或照片 |
| `portrait-frame` | 竖 | 独立藏品框，人物下方排题签 | 长自介和小幅图片 |
| `vertical-caption` | 竖 | 立绘与竖排昵称并列，称谓横排 | 细边栏配题词 |
| `centered-seal` | 竖 | 居中圆章与对称文字 | 小圆章与居中短句 |
| `band-rail` | 横 | 左栏整幅色块配立绘，右栏右对齐排名字 | 顶栏署名、正文卡、底部联系方式行 |
| `stripe-label` | 竖 | 上下分栏，顶部题签区、下方头像色板 | 顶部署名带、正文卡、底部联系方式与圆照片 |
| `plate-corner` | 横 | 证书式画框，文字全部收在框内 | 同样画框，左下照片位、右侧正文、底部两栏联系方式 |
| `split-asym` | 横 | 左宽栏文字配右窄栏立绘，两栏上下沿不齐 | 左侧竖立绘条、右侧长自介与联系方式栏 |
| `slant-step` | 横 | 图片下沉压右，左缘竖条与出血色带 | 标题带、头像章、左自介与右联系方式窄栏 |
| `column-rail` | 横 | 左侧主栏配右侧标签窄栏 | 签名带、头像章、左自介与右联系方式栏 |
| `orbit-medal` | 横 | 偏心圆章配横穿轨道，文字集中在右列 | 长自介、右上圆章与右侧联系方式列 |
| `ring-array` | 横 | 同心环框住名字，称谓与组织分列左右 | 长自介、右上圆章与右侧联系方式列 |
| `badge-cascade` | 横 | 右上角方章配右侧递减圆章列 | 描述块、右侧联系方式列与左下小章 |
| `ribbon-sash` | 横 | 名字压在横贯的绶带色块上 | 正文与底边三栏（署名、邮箱、网址） |
| `tag-luggage` | 竖 | 穿孔吊牌承载名字 | 正文、吊牌下署名带与邮箱网址两栏 |
| `voucher-face` | 横 | 券面留右下盖章区，底边撕线下的存根条 | 正文与底边三栏（署名、邮箱、网址） |

后八套新增版式（`hero-left`、`split-poster`、`cameo`、`ticket`、`type-led`、`portrait-frame`、
`vertical-caption`、`centered-seal`）从名片墙 #434、#452、#750、#793、#846、#858、#938 等抽取双栏、
圆窗、标题和双面呼应的方式。再往后十二套从同好会与制作人名片的成品里抽象，分别覆盖色带栏、
上下题签、画框、不对称双栏、错位斜切、主栏加侧栏、圆章轨道、环阵分列、小章递减、绶带题名、
行李挂牌和单券盖章。每套详情的 `referenceCards` 便于回查。原图、文案和个人资料留在参考库。

```bash
python scripts/card_templates.py list --orientation landscape
python scripts/card_templates.py list vertical-caption
python scripts/card_templates.py instantiate hero-left --back-template ticket --palette P032 --profile work/profile.json --out work/design.json --report work/fit-report.json
```

混搭时正反面使用相同尺寸和同一套颜色，`fit-report.json` 记录 `template` 与 `backTemplate`。要比较不同结构，保留同一份资料、素材和配色，逐张生成并渲染 340 像素宽的预览。模板的新分区可独立容纳姓名和辅助信息。竖排题签根据字数和框高计算每列字数，并用可编辑的 `writingMode`、`columnLength` 保存结果。

## 字阶与间距

字阶是预设里给每个槽位用的角色，写在 `assets/templates/catalog.json` 的 `typography`。字号、字重、行高和颜色都从角色取，槽位只声明用哪个角色和最多几行。

| 角色 | 字体 | 字号 / 最小 | 字重 | 用途 |
| --- | --- | --- | --- | --- |
| `heavyTitle` | Noto Sans SC | 52 / 30 | 900 | 巨字海报标题，同好卡的最高一级 |
| `typeTitle` | Noto Serif SC | 45 / 22 | 700 | 书刊式大字署名 |
| `heavyDisplay` | Noto Sans SC | 38 / 22 | 900 | 重磅主标题 |
| `posterTitle` | Noto Sans SC | 40 / 23 | 700 | 海报式活动标题 |
| `displaySans` | Noto Sans SC | 34 / 19 | 700 | 无衬线主名 |
| `display` | Noto Serif SC | 30 / 19 | 700 | 宋体主名 |
| `spineTitle` | Noto Serif SC | 30 / 19 | 700 | 竖排题签 |
| `body` | Noto Serif SC | 16 / 12 | 500 | 自介正文 |
| `role` | Noto Sans SC | 13 / 11 | 600 | 称谓、我担 |
| `numeral` | Noto Sans SC | 14 / 12 | 800 | 编号、序号 |
| `caption` | Noto Serif SC | 12 / 10 | 500 | 图注、题词小字 |
| `kicker` | Noto Sans SC | 11 / 9.5 | 700 | 章节标签、栏目标题，带 1.0 字距 |
| `detail` | Noto Sans SC | 11 / 10 | 500 | 机构、联系方式 |
| `micro` | Noto Sans SC | 10 / 8.5 | 600 | 极小注记、同好会编号 |

便携字体可选 `Noto Sans SC`、`Noto Serif SC`、`ChillRoundF`；需要 App 字体库里的其它家族时走[原生渲染](native-rendering.md)。

块与块之间的距离默认取预设的 `gap`。加上预设级 `"rhythm": "proportional"` 后，间距按相邻两块的较大字号伸缩：大标题下面留白更多，两行小注记之间更紧；空间不够时按比例压缩，不会挤掉整块。命令行可用 `--rhythm proportional` 或 `--rhythm fixed` 临时覆盖，`fit-report.json` 的 `rhythm` 字段记录实际使用的方式。

面级 `align` 给一面里所有未单独声明对齐的槽位一个共同的对齐方式，槽位自己的 `align` 优先。

## 装饰图层

预设里的 `decor` 画的是不可编辑的底色块、分隔线和角标，颜色同样取调色板 token。
支持的类型：

| 类型 | 可用样式键 | 用途 |
| --- | --- | --- |
| `shape` | `radius` | 圆角色块、底板、边框条 |
| `line` | — | 分隔线、细横线 |
| `polygon` | `sides` `isStar` `starRatio` `turn` | 星形角标、多边形徽记 |
| `circle` | `blur` | 同心圆、轨道环、小圆章 |
| `glow_circle` | `blur` | 圆形光晕底 |

装饰画在图片和文字之下，文字仍压在装饰之上。`withoutImage: true` 表示只在没有图片时绘制，
用来补位而不是叠在图上。渐变和花纹底纹需要在 App 原生渲染里做，便携渲染只支持上表几种。

## 角色配色库

Flutter 自由编辑器与应用内智能体共用的 100 套角色配色也随 Skill 打包。可按名称、标签或 `P001`–`P100` 编号查询，套用时保存实际色值与编号。

提供本地角色图时，模板默认从正面图的主体提取代表色，正面无可用颜色时读取背面图，并结合色板的主色、面板和点缀色选择编号。两面共用同一套背景、正文和装饰色。传 `--palette P032` 或基础主题名可以指定色板；没有可读图像时使用模板默认色。报告中的 `paletteSource`、`palette` 和 `themeRGB` 记录选择依据。远程图可在 profile 的 `assetMap` 中映射到本地文件。

```bash
python scripts/card_templates.py palettes 樱花
python scripts/card_templates.py palettes P032
python scripts/card_templates.py instantiate polaroid --palette P032 --profile work/profile.json --out work/design.json --report work/fit-report.json
```

自行搭建图层时，用 `canvas` 和 `panel` 承载 `text` / `textMuted`，主题色块上放对应的 `onPrimary` / `onSecondary` / `onAccent`。导出 `json_card_v1` 时将实际 HEX 转为 ARGB 整数写入现有属性。预设的 `origin` 记录参考来源，应用色值来自条目的 `roles`。使用原图、透明层或渐变时要按实际成图检查文字和背景。

```bash
python scripts/card_templates.py list
python scripts/card_templates.py list polaroid
python scripts/card_templates.py instantiate polaroid --palette lilac --profile work/profile.json --out work/design.json --report work/fit-report.json
python scripts/card_studio.py render work/design.json --profile work/profile.json --out work/output
```

`name` 必填。正面可选 `title`、`company`、`avatar`，背面可选 `description`、`email`、`website`、`backImageUrl`。`hero-left`、`split-poster`、`portrait-frame` 和 `vertical-caption` 优先使用 `frontImageUrl` 放置立绘，未提供时使用头像。背面没有自介时，用较大的姓名作为主体。空槽会省略，后续需要增加原先留空的内容时，可重新套用模板或添加到已有稿。其他资料字段可继续放在 profile 里，通过自由设计添加对应元素。模板默认无二维码。图片路径以 `design.json` 所在目录为基准。

要求二维码时，在 profile 中填入 `qrValue` 或 `shareUrl`，生成时加 `--qr`。已留出二维码空间的构图优先保留图框，再按静区检查必要的调整。书页和拍立得会根据原图比例尝试横幅、侧栏或镜像布局。除书页和拍立得外的预设固定主构图，换图时主要调整框内取景。圆窗按圆形蒙版显示，其余立绘预设用 `contain` 保留轮廓。可从各面的 `composition`、`imageAnalysis` 与 `qrLayout` 查看结果。

```bash
python scripts/card_templates.py instantiate band-rail --profile work/profile.json --rhythm proportional --out work/design.json --report work/fit-report.json
```

| 版式结果 | 排版动作 |
| --- | --- |
| `compact` | 用预设字号排单行槽位。 |
| `expanded` | 按内容槽的行数上限换行。拍立得可收短照片框，给题签或自介增加高度。 |
| `fit` | 在各文字样式的最低字号内继续适配。 |

脚本用实际字体测量，按安全边距、图片间距和文字堆叠约束落位。`fitPassed: false` 时，查看对应元素的 `fits`、`requiredLines`、`lineLimit` 和 `missingGlyphs`。可放宽文字区、换模板，或在用户允许时修改文案。原文保留在 `profile.json`。`fallbackGlyphs` 记录便携预览中由日文回退字体绘制的字符。App 使用自身的字体解析与回退，需核对重要日文、生僻字或表情的实际显示。

样式和排版源数据位于 `assets/templates/catalog.json`。`palettes` 维护底色、墨色、次要文字和装饰色，`typography` 维护字号范围与字重，`templates` 定义文字区、照片区、槽位与装饰。脚本将这些数据解析为 App 已支持的元素和具体颜色。日文回退字体源自仓库里的 Noto Sans JP，随包附 OFL 许可。维护字库时可在仓库内用 FontTools 执行 `scripts/build_fallback_font.py`。

## 二维码样式

`--qr` 默认沿用名片色板，从手机预览可读的紧凑尺寸开始排。横版默认直角，拍立得默认轻微圆角。可独立指定码点颜色、码底颜色、底板圆角、码点圆度和期望边长。例如给竖卡放一个小的紫色圆角码：

```bash
python scripts/card_templates.py instantiate polaroid --qr --qr-color '#4D316B' --qr-background '#FAF4FF' --qr-radius 10 --qr-roundness 0.85 --qr-size 54 --profile work/profile.json --out work/design.json --report work/fit.json
```

两种颜色用六位 RGB。只指定一种时，另一种自动匹配。深码浅底、浅码深底均可，配色检查采用 4.5∶1 的亮度对比阈值。显式指定的颜色组合低于阈值时，命令返回实测比值。浅码深底的扫码器需要支持反相识别。

默认 `--qr-plate auto`。脚本检查二维码和静区下方的实际卡面像素，并解码整卡及其缩略图。背景干净、对比度足且解码通过时仅绘制码点，否则使用实色底板。`--qr-plate on` 固定使用底板，单独指定 `--qr-background` 也会启用底板。`--qr-plate off` 要求直接使用卡面底色，遇到复杂背景或对比不足时返回诊断。旧稿可给 `arrange` 传 `{"back":{"qrPlate":"auto"}}` 切换，省略规则时沿用稿件的底板选择。

`--qr-radius` 和 `--qr-size` 以卡面逻辑单位计。`--qr-radius 0` 保留直角底板，`--qr-roundness 0` 使用方形码点，圆度可取 0 到 1。静区随实际码点数计算，每边留四个模块。圆角底板另留刚好容纳静区四角的距离。[DENSO WAVE 的静区说明](https://www.qrcode.com/en/howto/code.html)

旧稿的 `arrange` 默认保留已有的合格尺寸与配色。要把原来的大码缩小，可在规则文件中写 `{"back":{"qrSize":"compact"}}`，也可用数字指定期望边长。模板和旧稿均会实际检查 340 像素宽的完整卡面及高清图的 340 像素缩略图，只对读不出的码增加尺寸。 `qrScan.status` 记录 `passed`、`failed` 或 `unavailable`，其中 `unavailable` 表示本机缺少 OpenCV。最终尺寸以二维码图层的 `w`、`h` 为准。

## 字体选择

先看文案语种和实际字形，再确定标题的风格。姓名和短标题可以突出个性，正文、联系方式和细小标签优先保证辨认。两面尽量沿用同一套字号、字重和家族关系。已有设计沿用原字体，只为用户要求修改的文字层换字。`style.fontFamily` 写确切 family，例如 `Noto Serif SC`，远程字体写 App 确认的 `ext.*` ID。

随包名录来自 App 第 12 版字体目录，收录 4 款内置及 136 款在选字体。优先通过 `fonts` 按语种、风格和用途找候选，用输出的 `family` 写入作品。`language` 表示主要排版语种，最终用实际文案核对繁简、日文字形、韩文和生僻字。

```bash
python scripts/card_templates.py fonts --language chinese --style pixel --use title
python scripts/card_templates.py fonts --language japanese --style serif --use body
python scripts/card_templates.py fonts "源泉圆体"
python scripts/card_templates.py fonts --portable
```

| 用途 | App 字体候选 | 筛选方式 |
| --- | --- | --- |
| 商务、极简、资料正文 | Noto Sans SC、更纱黑体 SC、霞鹜新晰黑、IBM Plex Sans SC。西文可看 Inter、DM Sans、Manrope | `sans` + `body` |
| 书页、典雅、艺术档案 | 思源宋体、文津宋体、霞鹜新致宋、源云明体。西文标题可看 Bodoni Moda、Playfair Display、Cormorant Garamond | `serif` + `title` 或 `body` |
| 角色、应援、软萌短标题 | 寒蝉全圆体、寒蝉半圆体、江城圆体、源泉圆体、jf open 粉圆。强调标题可看得意黑、霞鹜漫黑 | `rounded` 或 `display` + `title` |
| 手账、署名、题签 | 悠哉字体、芫荽 Iansui、芫茜雅楷、霞鹜文楷 TC、猫啃硬笔楷书。日文可看 Klee One、Yomogi，西文可看 Caveat | `handwritten` + `signature` |
| 像素、电玩 | 俐方体 11 号、精品点阵体 9×9。日文可看缝合像素或 DotGothic16，纯西文可看 Pixelify Sans、Press Start 2P | `pixel` + `title` 或 `label` |
| 科技、编号、海报窄标题 | 未来荧黑、Space Grotesk 做科技标题，Maple Mono NF CN 或 JetBrains Mono 排编号。窄标题可看 Oswald、Barlow Condensed、Bebas Neue | `tech`、`mono` 或 `condensed` |
| 日文／韩文正文与标题 | 日文正文看 Noto Sans JP、BIZ UD 黑体、LINE Seed JP，标题看 Shippori 明朝或 Mochiy Pop One。韩文正文看 Pretendard、Noto Sans KR，标题看 Black Han Sans、Hahmlet 或 Jua | `japanese`／`korean` + `body` 或 `title` |

便携渲染自带 `Noto Sans SC`、`Noto Serif SC` 和寒蝉全圆体 `ChillRoundF`，另有日文字形回退。需要 App 字体库里的其他家族时，用[原生渲染](native-rendering.md)或在 App 里核对。仅改姓名字体时，可用下面的 `patch` 流程提交 `{"face":"front","id":"front_name","set":{"style":{"fontFamily":"Noto Serif SC"}}}`。换字后重新检查渲染报告里的 `missing_glyphs`、`text_overflow` 和 `text_too_wide`。优先换覆盖字形的字体或调整文本框，保留用户原文。

## 修改已有名片

绑定字段的值从 profile 读取。若只改一个已有图层的属性，先读取当前元素 ID，再用 `patch` 输出新设计。样式按键合并，保留其他元素及原有 ID。

```json
[
  {"face": "back", "id": "back_description", "set": {"style": {"fontSize": 15, "maxLines": 4}}},
  {"face": "front", "id": "front_image", "set": {"style": {"cropAlignY": -0.3}}}
]
```

```bash
python scripts/card_studio.py patch work/design.json --changes work/changes.json --out work/revised.json
python scripts/card_studio.py render work/revised.json --profile work/profile.json --out work/revised-output
```

将新 JSON 保存在同一素材目录下，或者同步调整相对素材路径。可以修改位置、大小、旋转、透明度、层级、绑定、fallback、空值显示及 `style`。用 `binding: null` 和 `fallback` 可把该图层改为固定文案。

## 自动排版规则

`arrange` 接受一张完整名片。普通避让无需规则文件。它先确定码框和四周各四个模块的静区，再将文字移入剩余空间，必要时按实测字宽调整换行、文本框和字号。以 340 像素整卡宽度计算二维码的最小尺寸，同时修正透明底色、过低的码点对比度及覆盖码区的装饰。规则和识别数据保存在旁路报告中，App JSON 只写入原协议已有属性。原素材的相对路径仍以设计所在目录为基准。

```bash
python scripts/card_studio.py arrange work/design.json --profile work/profile.json --face front --rules work/layout-rules.json --out work/arranged.json --report work/layout.json
python scripts/card_studio.py render work/arranged.json --profile work/profile.json --rules work/layout-rules.json --width 340 --out work/mobile
```

规则里的 ID 取自当前名片。以下规则把昵称与标题左边对齐，并保护照片左上方的脸和发饰。

```json
{
  "front": {
    "groups": [{"mode": "left", "ids": ["front_name", "front_title"]}],
    "regions": {"front_image": [[0.12, 0.08, 0.58, 0.55]]},
    "margin": 8,
    "gap": 4
  }
}
```

支持 `left`、`center-x`、`center-y`、`baseline`、`space-x`、`space-y`。对齐使用组内首个 ID 作为基准；等距分布沿指定轴保留两端位置。基线对齐适用于未旋转的横排文字。避让时同组元素整体移动。边距和间距使用画布单位。

默认从原图检测真人或动画人脸，结合透明轮廓或前景细节估计主体。检测框投影到实际取景与旋转后的卡面。遮脸、多人画面、细小道具或高纹理背景可用 `regions` 指定保护范围，每个框是原图坐标归一化后的 `[左, 上, 右, 下]`；同一图层的多个框都受保护。`$background` 指卡面底图，空数组表示该图层是装饰纹理。人脸识别和主体边界均可用报告和成图复核。[动画人脸模型及许可](https://github.com/nagadomi/lbpcascade_animeface/blob/4433ab1ae1166ea75acfe99eb0f18709dac329a0/lbpcascade_animeface.xml)

成功时输出新 JSON 和变更 ID。没有合适的留白时返回非零退出码，报告列出 `no_clear_space` 及相关 ID，源稿可继续编辑。`render` 接受相同的保护区，便于在相同条件下审查精确复刻或已排好的稿件。

## 检查排版

查看 `render-report.json` 中每张卡的 `layoutReview.findings`。报告给出 `face`、`elementId` 和问题代码。

| 问题 | 报告数据 |
| --- | --- |
| `text_overflow` / `text_too_wide` | 所需行数、可见行数、首个被截断的行、文字和框的宽高，或单个字形超出的宽度。 |
| `missing_glyphs` | 字体名、缺失字符和 Unicode 码位。 |
| `content_overlap` | 后绘制的图层 ID 及其与文字或二维码实绘像素重叠的比例。 |
| `low_contrast` | 在文字实际落点采样得到的前景和背景对比度。 |
| `subject_overlap` | 受保护的角色图层与压到该区域的文字或二维码 ID。 |
| `qr_quiet_zone_overlap` / `qr_symbol_overlap` | 涉及的二维码及侵入图层 ID。即使只有一个可见像素，也会检查；卡边或边框用 `$cardEdge` 标记。 |
| `qr_transparent_background` / `qr_low_contrast` | 码底透明、码点透明或明暗对比不足。 |
| `qr_busy_background` | 底板关闭时，码下卡面出现透明像素或颜色变化过大。 |
| `qr_scan_failed` | 在尝试的紧凑尺寸内，手机原图或高清缩略图仍读不出指定内容。报告给出二维码 ID。 |

检查结果对应所选分辨率的便携预览。低对比提示使用 4.5:1 作为阈值，描边字与透明底面需要目视查看。透明装饰、有意叠印、图片主体取景和原生字形仍要在预览中确认。若有现成 Flutter 环境，可按[原生渲染](native-rendering.md)检查真实 App 框内换行、相对位置和裁切。
