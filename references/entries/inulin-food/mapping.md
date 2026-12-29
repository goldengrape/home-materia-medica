# Mapping｜inulin-food

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 31-nutrition-supplements
entry_id: inulin-food
research_ref: references/entries/inulin-food/research.md
summary_ref: references/entries/inulin-food/summary.md
summary_sha256: 4bc969961b6224983ff5f17d428ff3b85eec9b337434008d51398e2d6b7221b3
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:22:39.089748+00:00
workflow_run_id: 36112561528
workflow_artifact_id: 10853837240
native_result_ref: qa/jev-entry-batches/31-nutrition-supplements/raw/inulin-food.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.99）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.24 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.12 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴- | 0.29 | 0.46 | 0.14 | 0.22 | 0.18 | M-0 |
| 肝 | 0.06 | 阴- | 0.48 | 0.60 | 0.07 | 0.25 | 0.08 | M-0 |
| 脾 | 0.39 | 阴- | 0.60 | 0.70 | 0.06 | 0.00 | 0.24 | M-0 |
| 肺 | 0.21 | 阴- | 0.68 | 0.76 | 0.13 | 0.05 | 0.06 | M-0 |
| 肾 | 0.07 | 阴- | 0.65 | 0.74 | 0.17 | 0.03 | 0.06 | M-0 |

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
| 四气 | 平（0.99） | 平 |
| 五味 | 甘 0.24、咸 0.12 | 甘 |
| 主归经与方向 | 脾 0.39（阴-） | 肺（兼脾）（阴+（益生元润通/高FODMAP慎胀气）） |

- 一致性判定：重大纠偏
- 失真类型：归经与阴阳方向反转
- 复评依据：菊粉可促进双歧杆菌增殖并轻度改善排便频率，但高剂量易产气腹胀；Jev判脾0.39(阴-)/肺0.21(阴-)将通便与产气不适混判为阴-，应纠偏为肺（大肠）阴+润通兼慎胀气。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
