# Mapping｜lactic-acid-bacteria-drink

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 05-functional-beverages
entry_id: lactic-acid-bacteria-drink
research_ref: references/entries/lactic-acid-bacteria-drink/research.md
summary_ref: references/entries/lactic-acid-bacteria-drink/summary.md
summary_sha256: a2e556fe93179dcb8003268ce1752bee83d7dd28412d32d2daaf08fccc2f85bf
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T10:16:20.404461+00:00
workflow_run_id: 35986228691
workflow_artifact_id: 10802148312
native_result_ref: qa/jev-entry-batches/05-functional-beverages/raw/lactic-acid-bacteria-drink.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.01 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.98）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.29 | M-IV | 发酵酸味来自有机酸等，但酸度随发酵和配方变化，仅属感官类推。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.23 | M-IV | 许多产品另加糖或甜味剂，甜感不能代表菌株或功效，仅属感官类推。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴- | 0.14 | 0.35 | 0.18 | 0.26 | 0.21 | M-0 |
| 肝 | 0.05 | 阴- | 0.38 | 0.54 | 0.04 | 0.32 | 0.10 | M-0 |
| 脾 | 0.21 | 阴- | 0.40 | 0.55 | 0.06 | 0.01 | 0.38 | M-0 |
| 肺 | 0.06 | 阴- | 0.33 | 0.51 | 0.22 | 0.19 | 0.08 | M-0 |
| 肾 | 0.06 | 阴- | 0.48 | 0.61 | 0.25 | 0.05 | 0.09 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：研究对象限特定发酵乳、菌株和结局；不同试验人群与设计差异大，支持产品/菌株特异的探索，不建立类别普遍疗效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 酸 0.29、甘 0.23 | 酸、甘 |
| 主归经与方向 | 脾 0.21（阴-） | 脾（阳+(助运)） |

- 一致性判定：部分修正
- 失真类型：方向偏差
- 复评依据：特定活菌株（如Shirota）有改善硬便的有限开放标签证据，属温和调运中焦；Jev判脾0.21准确，但阴-（燥湿）不如阳+贴切。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
