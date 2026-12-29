# Mapping｜electrolyte-drink

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 05-functional-beverages
entry_id: electrolyte-drink
research_ref: references/entries/electrolyte-drink/research.md
summary_ref: references/entries/electrolyte-drink/summary.md
summary_sha256: 5b7958622cc9f80fcccbc4b087a2f4891ac36e538d3a9b9615739ef469485d78
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T10:16:19.786094+00:00
workflow_run_id: 35986228691
workflow_artifact_id: 10802148312
native_result_ref: qa/jev-entry-batches/05-functional-beverages/raw/electrolyte-drink.json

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
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.27 | M-IV | 含葡萄糖或糖的配方可有甜味，具体依产品，仅属感官类推。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.25 | M-IV | 钠盐可能带咸感，含糖/香料产品差异很大，仅属感官类推。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.08 | 阴+ | 0.37 | 0.27 | 0.53 | 0.09 | 0.11 | M-0 |
| 肝 | 0.05 | 阴- | 0.32 | 0.48 | 0.17 | 0.30 | 0.05 | M-0 |
| 脾 | 0.12 | 阴+ | 0.23 | 0.42 | 0.43 | 0.01 | 0.14 | M-0 |
| 肺 | 0.06 | 阴+ | 0.41 | 0.36 | 0.55 | 0.06 | 0.03 | M-0 |
| 肾 | 0.15 | 阴+ | 0.32 | 0.48 | 0.48 | 0.01 | 0.03 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：本条重点是类别身份和补液场景边界；未检得能代表所有零售电解质饮料的直接人体试验。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.27、咸 0.25 | 甘、咸 |
| 主归经与方向 | 肾 0.15（阴+） | 肾（阴+(补液)） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：水液与钠钾电解质补充场景（虽不等同医疗ORS）；Jev判肾0.15(阴+)与体液代谢定位基本吻合。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
