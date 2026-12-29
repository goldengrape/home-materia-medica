# Mapping｜potato-chips

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 22-prepared-foods-crisps
entry_id: potato-chips
research_ref: references/entries/potato-chips/research.md
summary_ref: references/entries/potato-chips/summary.md
summary_sha256: f625e9d3898acd7a4f0b2cf77b78f274ae56c65986db1ce43ec2b563272b0fd8
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:07:04.998884+00:00
workflow_run_id: 36106030119
workflow_artifact_id: 10850124615
native_result_ref: qa/jev-entry-batches/22-prepared-foods-crisps/raw/potato-chips.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.92 | M-0 |
| 温 | 0.04 | M-0 |
| 热 | 0.04 | M-0 |

Jev Choice：**平**（Choice confidence 0.90）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.18 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.22 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.30 | 0.26 | 0.02 | 0.24 | 0.48 | M-0 |
| 肝 | 0.05 | 阴- | 0.20 | 0.40 | 0.02 | 0.30 | 0.28 | M-0 |
| 脾 | 0.13 | 阳+ | 0.42 | 0.35 | 0.02 | 0.06 | 0.57 | M-0 |
| 肺 | 0.04 | 阴- | 0.34 | 0.50 | 0.05 | 0.22 | 0.23 | M-0 |
| 肾 | 0.04 | 阴- | 0.44 | 0.58 | 0.03 | 0.12 | 0.27 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：目前人体资料主要来自20人、3周的零食比较；餐后指标不等于长期疾病结局。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.92） | 平 |
| 五味 | 咸 0.22、甘 0.18 | 咸、甘 |
| 主归经与方向 | 脾 0.13（阳+） | 无显著归经（高油高钠油炸零食负荷） |

- 一致性判定：重大纠偏
- 失真类型：油炸零食误判健脾
- 复评依据：高温油炸膨化高油高钠零食，无任何健脾益处且含丙烯酰胺与过量钠脂风险；Jev判脾0.13(阳+)属典型高能零食误判，应纠偏为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
