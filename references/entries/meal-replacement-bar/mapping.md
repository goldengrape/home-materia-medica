# Mapping｜meal-replacement-bar

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 31-nutrition-supplements
entry_id: meal-replacement-bar
research_ref: references/entries/meal-replacement-bar/research.md
summary_ref: references/entries/meal-replacement-bar/summary.md
summary_sha256: 9368563215d4353bedd5773a9b1c2c882ba5ae5c48d0dd9794a666e45bad6b5d
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:22:38.052751+00:00
workflow_run_id: 36112561528
workflow_artifact_id: 10853837240
native_result_ref: qa/jev-entry-batches/31-nutrition-supplements/raw/meal-replacement-bar.json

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
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.14 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.14 | 0.24 | 0.06 | 0.35 | 0.35 | M-0 |
| 肝 | 0.04 | 阳- | 0.25 | 0.39 | 0.03 | 0.43 | 0.15 | M-0 |
| 脾 | 0.12 | 阳+ | 0.48 | 0.33 | 0.04 | 0.02 | 0.61 | M-0 |
| 肺 | 0.04 | 阴- | 0.26 | 0.45 | 0.18 | 0.18 | 0.19 | M-0 |
| 肾 | 0.04 | 阴- | 0.42 | 0.57 | 0.10 | 0.12 | 0.21 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：临床试验中的蛋白原料、营养素或研究剂量与市售复合食品不是同一暴露；本条保留人群、配方和结局范围。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.14 | 甘 |
| 主归经与方向 | 脾 0.12（阳+） | 脾（阳+（便携代餐/留意糖醇与饱和脂肪）） |

- 一致性判定：部分修正
- 失真类型：条件性代餐边界提示
- 复评依据：便携代餐棒配方跨度大，常含糖醇或涂层面脂；Jev脾0.12(阳+)需限定为控能替代餐而非泛用健脾。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
