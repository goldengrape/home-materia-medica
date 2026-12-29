# Mapping｜okra

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 17-modern-fruits-and-vegetables
entry_id: okra
research_ref: references/entries/okra/research.md
summary_ref: references/entries/okra/summary.md
summary_sha256: 4c01d2c578ccad5dce7111822452102d1b496cadae7ce104eac5c085cd07971f
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T05:57:25.447708+00:00
workflow_run_id: 36100718549
workflow_artifact_id: 10849536041
native_result_ref: qa/jev-entry-batches/17-modern-fruits-and-vegetables/raw/okra.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.98）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.28 | M-IV | 秋葵嫩荚通常味淡带清甜，品种和熟度会改变感官；仅记录食味。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阴+ | 0.11 | 0.31 | 0.33 | 0.26 | 0.10 | M-0 |
| 肝 | 0.07 | 阴- | 0.34 | 0.51 | 0.23 | 0.22 | 0.04 | M-0 |
| 脾 | 0.20 | 阴- | 0.33 | 0.50 | 0.31 | 0.02 | 0.17 | M-0 |
| 肺 | 0.07 | 阴+ | 0.42 | 0.35 | 0.56 | 0.06 | 0.03 | M-0 |
| 肾 | 0.10 | 阴- | 0.30 | 0.48 | 0.42 | 0.07 | 0.03 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：秋葵粉末制剂在糖尿病人群有若干小型临床研究，但剂型和质量不一；普通熟秋葵的治疗效果尚未建立（E-C至E-0）。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 凉 |
| 五味 | 甘 0.28、酸 0.08 | 甘 |
| 主归经与方向 | 脾 0.20（阴-） | 脾（阴+（黏液纤维润养/微凉）） |

- 一致性判定：重大纠偏
- 失真类型：阴阳方向反转
- 复评依据：秋葵富含可溶性黏液多糖与膳食纤维，食性微凉甘润；Jev判脾0.20(阴-，化湿燥脾)将黏液润养与餐后血糖观察误判为阴-，应纠偏为轻度脾阴+或日常润养蔬菜。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
