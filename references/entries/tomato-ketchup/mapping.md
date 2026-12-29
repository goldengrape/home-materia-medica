# Mapping｜tomato-ketchup

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 28-condiments
entry_id: tomato-ketchup
research_ref: references/entries/tomato-ketchup/research.md
summary_ref: references/entries/tomato-ketchup/summary.md
summary_sha256: 3c6fdfabf7386793675aa1494d61ab88cf324216a00dde7d7358fa0635c43a71
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:00:41.737774+00:00
workflow_run_id: 36110585806
workflow_artifact_id: 10852880984
native_result_ref: qa/jev-entry-batches/28-condiments/raw/tomato-ketchup.json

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
| 酸 | 0.40 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.39 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.14 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.35 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.29 | 0.26 | 0.14 | 0.46 | 0.14 | M-0 |
| 肝 | 0.05 | 阳- | 0.32 | 0.39 | 0.07 | 0.49 | 0.05 | M-0 |
| 脾 | 0.07 | 阴- | 0.34 | 0.51 | 0.11 | 0.07 | 0.31 | M-0 |
| 肺 | 0.04 | 阴- | 0.21 | 0.42 | 0.20 | 0.33 | 0.05 | M-0 |
| 肾 | 0.04 | 阴- | 0.52 | 0.64 | 0.11 | 0.17 | 0.08 | M-0 |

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
| 四气 | 平（0.99） | 平 |
| 五味 | 酸 0.40、甘 0.39 | 酸、甘 |
| 主归经与方向 | 脾 0.07（阴-） | 无显著归经（含糖含钠基础调味酱） |

- 一致性判定：部分修正
- 失真类型：平线塌缩默认归脾
- 复评依据：番茄酱常含较多添加糖与钠，仅作佐餐调味，无独立脏腑药效；Jev脾0.07(阴-)属平线噪声，归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
