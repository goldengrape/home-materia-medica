# Mapping｜sesame-nut-mix-butter

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 13-pistachio-and-dairy
entry_id: sesame-nut-mix-butter
research_ref: references/entries/sesame-nut-mix-butter/research.md
summary_ref: references/entries/sesame-nut-mix-butter/summary.md
summary_sha256: 08a43d291d4c3a1a709f888912963a9cdbbaeb44a3b98ad90bae5389fcec7124
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T14:02:36.761981+00:00
workflow_run_id: 36010531585
workflow_artifact_id: 10812197530
native_result_ref: qa/jev-entry-batches/13-pistachio-and-dairy/raw/sesame-nut-mix-butter.json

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
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.20 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阴+ | 0.39 | 0.17 | 0.54 | 0.08 | 0.21 | M-0 |
| 肝 | 0.06 | 阴+ | 0.44 | 0.22 | 0.57 | 0.11 | 0.10 | M-0 |
| 脾 | 0.11 | 阳+ | 0.24 | 0.14 | 0.42 | 0.01 | 0.43 | M-0 |
| 肺 | 0.05 | 阴+ | 0.54 | 0.24 | 0.65 | 0.05 | 0.06 | M-0 |
| 肾 | 0.08 | 阴+ | 0.75 | 0.14 | 0.81 | 0.02 | 0.03 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：芝麻坚果混合酱成品：未检得D0人体研究，健康效应为E-0。纯芝麻酱属于D2邻近证据：单次50克前后比较（20名男性、4小时）和一项41人、6周小型研究均无法代表芝麻加坚果的固定成品。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.20、咸 0.08 | 甘 |
| 主归经与方向 | 脾 0.11（阳+） | 无显著归经（平补） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：多坚果复配抹酱，无固定配方及临床试验，Jev判脾0.11(阳+)系默认漂移。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
