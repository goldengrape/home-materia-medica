# Mapping｜light-meal-bowl

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 18-vegetables-and-salads
entry_id: light-meal-bowl
research_ref: references/entries/light-meal-bowl/research.md
summary_ref: references/entries/light-meal-bowl/summary.md
summary_sha256: 7addb9b3ca855fdcf6ca0cd46651773f81faedc1c06f722cf04c598c0c60dfeb
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:14:09.439697+00:00
workflow_run_id: 36101936949
workflow_artifact_id: 10848839478
native_result_ref: qa/jev-entry-batches/18-vegetables-and-salads/raw/light-meal-bowl.json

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
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.22 | 0.29 | 0.05 | 0.41 | 0.25 | M-0 |
| 肝 | 0.04 | 阳- | 0.35 | 0.40 | 0.03 | 0.50 | 0.07 | M-0 |
| 脾 | 0.06 | 阴- | 0.30 | 0.47 | 0.03 | 0.04 | 0.46 | M-0 |
| 肺 | 0.04 | 阴- | 0.25 | 0.44 | 0.14 | 0.32 | 0.10 | M-0 |
| 肾 | 0.04 | 阴- | 0.46 | 0.60 | 0.09 | 0.16 | 0.15 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：直接人体结局证据不足（E-0）；该名称没有固定食品身份，无法从某个成分或其他餐型推导统一效果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.08 | 淡、微咸 |
| 主归经与方向 | 脾 0.06（阴-） | 无显著归经（外卖轻食组合（配方离散）） |

- 一致性判定：部分修正
- 失真类型：弱信号强行归脾
- 复评依据：商业轻食碗配料与酱汁差异极大，无统一药性；Jev脾0.06(阴-)属平线噪声，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
