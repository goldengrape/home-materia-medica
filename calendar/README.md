# 《居家本草》每日日历（2027 年 1 月）

独立于 `entries/*.md` 与 `docs/` 的静态日历前端，部署于 GitHub Pages，按访问者本地日期自动同步显示当日条目（宣纸宋体风手机一屏卡片）。

## 目录结构

- `index.html`：手机一屏日历主页面（顶部日期与动态 SVG 月相、居中彩铅插图位、完整自明性性味归经与正文、`食用与选择`、真实参考文献与 DOI 链接）。
- `data/2027-01.json`：2027 年 1 月 1–31 日完整排期与正文数据（从 `entries/<slug>.md` 原文提取，含 68 条真实参考文献）。
- `assets/2027-01-XX.jpg`（亦兼容 `.png`）：单日彩铅小品插图，前端以 `mix-blend-mode: multiply` 融入宣纸底色；缺图时自动隐藏 `<img>` 并显示极简宣纸线条徽章占位。
- `scripts/slice_sheets.py`：按网格切割无文字彩铅合图并自动裁除多余纸白边缘的工具脚本。

## 日期同步机制

- 默认读取访问者设备本地日期：若处于 `2027-01-01` ~ `2027-01-31`，自动显示当天条目；其余日期默认展示 `2027-01-01`（卡布奇诺）。
- 支持通过 URL 参数直接跳转任意一天：`?date=2027-01-15`，页面底部提供简洁的 `← 上一日` / `下一日 →` 翻页链接。

## 后续补图：4 组彩铅合图清单（8+8+8+6）

`2027-01-01`（`cappuccino` 卡布奇诺）插图已就绪；其余 30 天建议按从左到右、从上到下生成 4 张无文字、暖白纸底彩铅合图：

- **第 1 组（`4×2`，`2027-01-02` ~ `01-09`）**
  `kimchi`（韩式泡菜）、`high-protein-yogurt-snack`（高蛋白酸奶加餐）、`freeze-dried-coffee`（冻干咖啡）、`cranberry`（蔓越莓）、`high-protein-yogurt`（高蛋白酸奶）、`electrolyte-tablet-drink`（电解质片饮料）、`cinnamon-roll`（肉桂卷）、`pistachio`（开心果）
- **第 2 组（`4×2`，`2027-01-10` ~ `01-17`）**
  `curry-cube`（咖喱块）、`energy-drink`（能量饮料）、`hot-sour-vermicelli`（酸辣粉）、`pine-nut-kernels`（松子仁）、`meat-skewers`（烤肉串）、`mixed-grain-rice`（杂粮饭）、`late-night-barbecue`（夜间烧烤）、`butter`（黄油）
- **第 3 组（`4×2`，`2027-01-18` ~ `01-25`）**
  `black-pepper-sauce`（黑胡椒酱）、`durian`（榴莲）、`hotpot`（火锅）、`flaxseed`（亚麻籽）、`french-fries`（薯条）、`grilled-fish`（烤鱼）、`yogurt-fruit-bowl`（酸奶水果碗）、`americano`（美式咖啡）
- **第 4 组（`3×2`，`2027-01-26` ~ `01-31`）**
  `arugula`（芝麻菜）、`probiotic-beverage`（益生菌饮料）、`greek-yogurt`（希腊酸奶）、`dark-chocolate`（黑巧克力）、`honey-roasted-nuts`（蜂蜜坚果）、`miso`（味噌）

### 切片命令示例

```bash
python3 calendar/scripts/slice_sheets.py sheet1.png --rows 2 --cols 4 \
  --dates 2027-01-02,2027-01-03,2027-01-04,2027-01-05,2027-01-06,2027-01-07,2027-01-08,2027-01-09

python3 calendar/scripts/slice_sheets.py sheet4.png --rows 2 --cols 3 \
  --dates 2027-01-26,2027-01-27,2027-01-28,2027-01-29,2027-01-30,2027-01-31
```
