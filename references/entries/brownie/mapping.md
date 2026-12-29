# Mapping｜brownie

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 08-cakes-frozen-desserts
entry_id: brownie
research_ref: references/entries/brownie/research.md
summary_ref: references/entries/brownie/summary.md
summary_sha256: bb910c6c8fd855bef4e2b865a8c612eedc2a3db30ef3e7d954103f849cdd2da0
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T11:33:55.872905+00:00
workflow_run_id: 35993741889
workflow_artifact_id: 10804164780
native_result_ref: qa/jev-entry-batches/08-cakes-frozen-desserts/raw/brownie.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.97 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.02 | M-0 |

Jev Choice：**平**（Choice confidence 0.97）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.45 | M-IV | 糖和巧克力通常提供甜味，可可的苦味及坚果会改变整体风味。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.17 | 0.22 | 0.13 | 0.27 | 0.38 | M-0 |
| 肝 | 0.04 | 阳- | 0.23 | 0.36 | 0.07 | 0.42 | 0.15 | M-0 |
| 脾 | 0.06 | 阳+ | 0.31 | 0.33 | 0.15 | 0.04 | 0.48 | M-0 |
| 肺 | 0.04 | 阴- | 0.29 | 0.47 | 0.20 | 0.18 | 0.15 | M-0 |
| 肾 | 0.04 | 阴- | 0.24 | 0.44 | 0.24 | 0.16 | 0.16 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：组成分析和配方试验分别为 D0（指定抽样品）与 D1（特定实验配方），不构成人体功效证据。一般布朗尼成品的长期临床结局证据不足（E-0）。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.97） | 平 |
| 五味 | 甘 0.45、苦 0.11 | 甘、微苦 |
| 主归经与方向 | 脾 0.06（阳+） | 无显著归经（中焦负荷） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：致密巧克力甜点，五脏≤0.06属底噪，不应判脾阳+。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
