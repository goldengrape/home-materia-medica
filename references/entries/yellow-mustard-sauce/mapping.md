# Mapping｜yellow-mustard-sauce

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 28-condiments
entry_id: yellow-mustard-sauce
research_ref: references/entries/yellow-mustard-sauce/research.md
summary_ref: references/entries/yellow-mustard-sauce/summary.md
summary_sha256: 2a35739502d99484843a06a94e11ca74daebee1c5430a06e84bb4cb6ac79b751
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:00:44.247603+00:00
workflow_run_id: 36110585806
workflow_artifact_id: 10852880984
native_result_ref: qa/jev-entry-batches/28-condiments/raw/yellow-mustard-sauce.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.96 | M-0 |
| 温 | 0.03 | M-0 |
| 热 | 0.01 | M-0 |

Jev Choice：**平**（Choice confidence 0.94）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.35 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.09 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.29 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.19 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.23 | 0.23 | 0.01 | 0.33 | 0.43 | M-0 |
| 肝 | 0.06 | 阳- | 0.18 | 0.36 | 0.01 | 0.39 | 0.24 | M-0 |
| 脾 | 0.07 | 阴- | 0.34 | 0.50 | 0.02 | 0.08 | 0.40 | M-0 |
| 肺 | 0.05 | 阴- | 0.25 | 0.44 | 0.02 | 0.28 | 0.26 | M-0 |
| 肾 | 0.04 | 阴- | 0.36 | 0.53 | 0.02 | 0.19 | 0.26 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：调味料证据主要来自商品包装营养标签汇总和餐馆菜品配方估算；数据不等同于每个品牌的实验室检测、人体试验或实际用量。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.96） | 微温 |
| 五味 | 酸 0.35、辛 0.29 | 酸、辛 |
| 主归经与方向 | 脾 0.07（阴-） | 无显著归经（低脂但偏高钠酸辛调味酱） |

- 一致性判定：部分修正
- 失真类型：四气偏平/平线归脾
- 复评依据：美式黄芥末酱由芥末籽、醋、姜黄与盐制成，热量低于蛋黄酱但含钠较高，微温酸辛；Jev判平、脾0.07(阴-)属平线噪声，归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
