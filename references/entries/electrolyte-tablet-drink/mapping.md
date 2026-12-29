# Mapping｜electrolyte-tablet-drink

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 32-microbiome-sports-nutrition
entry_id: electrolyte-tablet-drink
research_ref: references/entries/electrolyte-tablet-drink/research.md
summary_ref: references/entries/electrolyte-tablet-drink/summary.md
summary_sha256: 32d1ed10efc4d590a9819625c061954a7c42deb2498aa41f724e392fdd2cf563
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:34:04.458007+00:00
workflow_run_id: 36113611688
workflow_artifact_id: 10853449193
native_result_ref: qa/jev-entry-batches/32-microbiome-sports-nutrition/raw/electrolyte-tablet-drink.json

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
| 甘 | 0.17 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.31 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.07 | 阴+ | 0.13 | 0.27 | 0.35 | 0.18 | 0.20 | M-0 |
| 肝 | 0.04 | 阴- | 0.35 | 0.52 | 0.08 | 0.31 | 0.09 | M-0 |
| 脾 | 0.08 | 阴- | 0.26 | 0.45 | 0.27 | 0.02 | 0.26 | M-0 |
| 肺 | 0.05 | 阴+ | 0.39 | 0.32 | 0.54 | 0.09 | 0.05 | M-0 |
| 肾 | 0.12 | 阴- | 0.38 | 0.54 | 0.39 | 0.02 | 0.05 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列菌株、成分、剂量、人群和结局；本条是商品类别，不代表任一品牌的固定配方或已证实功效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 咸 0.31、甘 0.17 | 咸、甘 |
| 主归经与方向 | 肾 0.12（阴-） | 肾（阴+（补液生津/电解质平衡）） |

- 一致性判定：重大纠偏
- 失真类型：阴阳方向反转
- 复评依据：泡腾电解质饮品核心功能为大量出汗或脱水时补充水分与钠钾离子（补液生津属肾阴+）；Jev判肾0.12(阴-，泄水/利水)方向完全相反，应重大纠偏为肾阴+。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
