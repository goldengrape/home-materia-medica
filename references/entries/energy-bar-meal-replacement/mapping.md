# Mapping｜energy-bar-meal-replacement

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 37-office-and-fitness-scenes
entry_id: energy-bar-meal-replacement
research_ref: references/entries/energy-bar-meal-replacement/research.md
summary_ref: references/entries/energy-bar-meal-replacement/summary.md
summary_sha256: a9f4c1032a9e633596e7133da8e7ff165ba8ae5e1379457f359fb0ffa66ebbcd
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:44:06.072998+00:00
workflow_run_id: 36120250267
workflow_artifact_id: 10857540243
native_result_ref: qa/jev-entry-batches/37-office-and-fitness-scenes/raw/energy-bar-meal-replacement.json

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
| 甘 | 0.12 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.16 | 0.23 | 0.05 | 0.34 | 0.38 | M-0 |
| 肝 | 0.04 | 阴- | 0.30 | 0.47 | 0.02 | 0.35 | 0.16 | M-0 |
| 脾 | 0.10 | 阴- | 0.29 | 0.47 | 0.03 | 0.03 | 0.47 | M-0 |
| 肺 | 0.04 | 阴- | 0.31 | 0.48 | 0.15 | 0.21 | 0.16 | M-0 |
| 肾 | 0.04 | 阴- | 0.53 | 0.65 | 0.08 | 0.10 | 0.17 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列配方、食品组合、人群、进食时间和结局；本条是生活场景条目，不代表固定份量或长期健康效果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.12 | 甘 |
| 主归经与方向 | 脾 0.10（阴-） | 无显著归经（应急能量棒代餐场景（微量营养与蔬菜缺口）） |

- 一致性判定：部分修正
- 失真类型：场景条目误判脾阴-
- 复评依据：偶发加班以能量棒应急可行，但多数能量棒偏高糖或高糖醇、缺乏鲜蔬与均衡蛋白，不宜常年代餐；Jev判脾0.10(阴-)方向不当，归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
