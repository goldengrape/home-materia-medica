# Mapping｜gummy-candy

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 09-chilled-confections
entry_id: gummy-candy
research_ref: references/entries/gummy-candy/research.md
summary_ref: references/entries/gummy-candy/summary.md
summary_sha256: 686f39d1e33c760ded1deb0cdd3f7fe8fff63a3952f218de8213046e1039c9b1
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T11:48:45.810303+00:00
workflow_run_id: 35995198753
workflow_artifact_id: 10805867273
native_result_ref: qa/jev-entry-batches/09-chilled-confections/raw/gummy-candy.json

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
| 酸 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.59 | M-IV | 糖、糖浆或糖醇赋予甜味，酸味剂和香精会改变甜酸平衡。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.08 | 0.28 | 0.18 | 0.31 | 0.23 | M-0 |
| 肝 | 0.04 | 阴- | 0.23 | 0.43 | 0.08 | 0.37 | 0.12 | M-0 |
| 脾 | 0.07 | 阳+ | 0.19 | 0.31 | 0.23 | 0.06 | 0.40 | M-0 |
| 肺 | 0.04 | 阴- | 0.26 | 0.44 | 0.21 | 0.28 | 0.07 | M-0 |
| 肾 | 0.04 | 阴- | 0.40 | 0.55 | 0.24 | 0.12 | 0.09 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：该 RCT 为 D1（特定糖醇软糖及儿童口腔代理指标），持续六周；不适用于普通含糖软糖，也未以龋齿为终点。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.59、酸 0.11 | 甘、微酸 |
| 主归经与方向 | 脾 0.07（阳+） | 无显著归经（无） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：凝胶糖果，五脏≤0.07属底噪，不应判脾阳+。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
