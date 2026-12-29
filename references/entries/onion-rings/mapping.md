# Mapping｜onion-rings

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 26-fried-baked-meals
entry_id: onion-rings
research_ref: references/entries/onion-rings/research.md
summary_ref: references/entries/onion-rings/summary.md
summary_sha256: f356c2f9c0d5efa86a8f28eecfaddd192f7edf6268cf418c9fc57b58ff394082
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:49:37.577062+00:00
workflow_run_id: 36109625604
workflow_artifact_id: 10852765535
native_result_ref: qa/jev-entry-batches/26-fried-baked-meals/raw/onion-rings.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.89 | M-0 |
| 温 | 0.03 | M-0 |
| 热 | 0.08 | M-0 |

Jev Choice：**平**（Choice confidence 0.85）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.21 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.27 | 0.31 | 0.02 | 0.21 | 0.46 | M-0 |
| 肝 | 0.05 | 阴- | 0.29 | 0.46 | 0.02 | 0.33 | 0.19 | M-0 |
| 脾 | 0.08 | 阴- | 0.33 | 0.49 | 0.02 | 0.04 | 0.45 | M-0 |
| 肺 | 0.05 | 阴- | 0.39 | 0.54 | 0.03 | 0.14 | 0.28 | M-0 |
| 肾 | 0.04 | 阴- | 0.52 | 0.64 | 0.02 | 0.09 | 0.25 | M-0 |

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
| 四气 | 平（0.89） | 微温 |
| 五味 | 咸 0.21、辛 0.15 | 咸、微辛 |
| 主归经与方向 | 脾 0.08（阴-） | 无显著归经（裹糊油炸快餐小食） |

- 一致性判定：部分修正
- 失真类型：四气偏平/平线归脾
- 复评依据：洋葱裹厚面糊油炸，高油高钠；Jev判平、脾0.08(阴-)属平线误归，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
