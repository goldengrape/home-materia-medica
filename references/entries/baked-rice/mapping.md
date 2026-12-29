# Mapping｜baked-rice

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 26-fried-baked-meals
entry_id: baked-rice
research_ref: references/entries/baked-rice/research.md
summary_ref: references/entries/baked-rice/summary.md
summary_sha256: 80da4b6f04033877d9c34e37dccf12f9e26e1d40bdb6818d1b5906d95fb8bc9f
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:49:39.730765+00:00
workflow_run_id: 36109625604
workflow_artifact_id: 10852765535
native_result_ref: qa/jev-entry-batches/26-fried-baked-meals/raw/baked-rice.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.01 | M-0 |

Jev Choice：**平**（Choice confidence 0.97）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.18 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.19 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.42 | 0.21 | 0.05 | 0.18 | 0.56 | M-0 |
| 肝 | 0.04 | 阴- | 0.26 | 0.45 | 0.03 | 0.23 | 0.29 | M-0 |
| 脾 | 0.10 | 阳+ | 0.58 | 0.27 | 0.02 | 0.02 | 0.68 | M-0 |
| 肺 | 0.05 | 阴- | 0.31 | 0.48 | 0.09 | 0.12 | 0.31 | M-0 |
| 肾 | 0.04 | 阴- | 0.40 | 0.54 | 0.08 | 0.08 | 0.30 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：资料来自食物成分数据库、商品及餐馆钠监测或食品污染物抽检；研究年份、食品类别和样品范围均按原来源保留。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 咸 0.19、甘 0.18 | 咸、甘 |
| 主归经与方向 | 脾 0.10（阳+） | 无显著归经（高脂芝士焗烤主食餐） |

- 一致性判定：重大纠偏
- 失真类型：高脂餐误判健脾
- 复评依据：精制米饭覆盖厚重芝士与浓酱焗烤，能量与饱和脂肪密度高；Jev判脾0.10(阳+)误归健脾，应纠偏为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
