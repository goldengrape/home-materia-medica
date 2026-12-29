# Mapping｜sugar-free-gum

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 10-confections-nuts
entry_id: sugar-free-gum
research_ref: references/entries/sugar-free-gum/research.md
summary_ref: references/entries/sugar-free-gum/summary.md
summary_sha256: 752b8782279ea1ac5eda2a81e7a143ff5f46af6a5e7600d4b73067e6d9227bb3
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T12:07:08.710985+00:00
workflow_run_id: 35998620791
workflow_artifact_id: 10807635500
native_result_ref: qa/jev-entry-batches/10-confections-nuts/raw/sugar-free-gum.json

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
| 甘 | 0.31 | M-IV | 通常由多元醇或其他非糖甜味剂提供甜味，薄荷/果香等配料各异；“无糖”不代表无甜味剂。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.20 | 0.37 | 0.06 | 0.40 | 0.17 | M-0 |
| 肝 | 0.04 | 阴- | 0.27 | 0.46 | 0.02 | 0.45 | 0.07 | M-0 |
| 脾 | 0.11 | 阴- | 0.63 | 0.72 | 0.06 | 0.03 | 0.19 | M-0 |
| 肺 | 0.05 | 阴- | 0.35 | 0.52 | 0.12 | 0.29 | 0.07 | M-0 |
| 肾 | 0.04 | 阴- | 0.55 | 0.67 | 0.13 | 0.12 | 0.08 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：2021 综述中的微生物结局为 D1（口腔代理指标）；2024 儿童龋齿综述为 D0/D1（特定木糖醇胶和儿童），但研究质量、剂量和基线龋风险有限制。结果不支持将所有无糖甜味剂胶等同于木糖醇胶或推广为治疗。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.31 | 甘 |
| 主归经与方向 | 脾 0.11（阴-） | 无显著归经（局部生津） |

- 一致性判定：重大纠偏
- 失真类型：关键词误吸
- 复评依据：有明确降变形链球菌与促唾液证据，但作用完全限于口腔局部；Jev将其判为脾0.11(阴-，化湿消积)属定位错位。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
