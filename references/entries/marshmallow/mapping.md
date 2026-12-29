# Mapping｜marshmallow

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 09-chilled-confections
entry_id: marshmallow
research_ref: references/entries/marshmallow/research.md
summary_ref: references/entries/marshmallow/summary.md
summary_sha256: a82b75d964e35b8a41b2f447a5360d5a060f877bc4e0b613386170e1d1f14299
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T11:48:46.607349+00:00
workflow_run_id: 35995198753
workflow_artifact_id: 10805867273
native_result_ref: qa/jev-entry-batches/09-chilled-confections/raw/marshmallow.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 1.00 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.99）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.03 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.59 | M-IV | 糖浆或其他甜味剂为主要甜味来源，夹心和表面材料会改变口感。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴+ | 0.07 | 0.21 | 0.30 | 0.23 | 0.26 | M-0 |
| 肝 | 0.04 | 阴- | 0.16 | 0.37 | 0.16 | 0.33 | 0.14 | M-0 |
| 脾 | 0.07 | 阴+ | 0.17 | 0.28 | 0.38 | 0.04 | 0.30 | M-0 |
| 肺 | 0.04 | 阴+ | 0.41 | 0.31 | 0.56 | 0.08 | 0.05 | M-0 |
| 肾 | 0.04 | 阴- | 0.24 | 0.43 | 0.39 | 0.08 | 0.10 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：食品数据库记录为 D0（指定条目组成）；对市场整体仅为有限参考，糖果成品临床效果证据未建立（E-0）。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.59 | 甘 |
| 主归经与方向 | 脾 0.07（阴+） | 无显著归经（无） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：打发充气糖果（非药用蜀葵根），五脏≤0.07属底噪。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
