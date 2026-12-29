# Mapping｜hyaluronic-acid-food

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 33-beauty-and-plant-foods
entry_id: hyaluronic-acid-food
research_ref: references/entries/hyaluronic-acid-food/research.md
summary_ref: references/entries/hyaluronic-acid-food/summary.md
summary_sha256: 5559640acc6b367cd82d20b6a2d1977a00e530469361722aefde6c4b3f2a0abd
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:48:12.849883+00:00
workflow_run_id: 36114893186
workflow_artifact_id: 10854542230
native_result_ref: qa/jev-entry-batches/33-beauty-and-plant-foods/raw/hyaluronic-acid-food.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 1.00 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 1.00）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴+ | 0.71 | 0.10 | 0.78 | 0.08 | 0.04 | M-0 |
| 肝 | 0.05 | 阴+ | 0.51 | 0.24 | 0.63 | 0.10 | 0.03 | M-0 |
| 脾 | 0.06 | 阴+ | 0.66 | 0.15 | 0.75 | 0.02 | 0.08 | M-0 |
| 肺 | 0.07 | 阴+ | 0.89 | 0.06 | 0.91 | 0.02 | 0.01 | M-0 |
| 肾 | 0.07 | 阴+ | 0.87 | 0.08 | 0.90 | 0.01 | 0.01 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列配方、成分、剂量、人群和结局；本条是商品类别，不代表任一品牌的固定配方或已证实功效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.13 | 甘 |
| 主归经与方向 | 肺 0.07（阴+） | 无显著归经（口服透明质酸食品（临床证据薄弱）） |

- 一致性判定：部分修正
- 失真类型：弱信号误归肺阴+
- 复评依据：食品级口服透明质酸的皮肤或关节获益证据仍较薄弱且存在异质性；Jev肺0.07(阴+)属平线噪声，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
