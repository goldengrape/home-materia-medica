# Mapping｜croissant

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 08-cakes-frozen-desserts
entry_id: croissant
research_ref: references/entries/croissant/research.md
summary_ref: references/entries/croissant/summary.md
summary_sha256: ceafaab9c0d8795bc33a94c0a7474ef78097c482ba0578d6c6a31fdb217d4c19
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T11:33:56.274108+00:00
workflow_run_id: 35993741889
workflow_artifact_id: 10804164780
native_result_ref: qa/jev-entry-batches/08-cakes-frozen-desserts/raw/croissant.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.01 | M-0 |

Jev Choice：**平**（Choice confidence 0.98）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.20 | M-IV | 面团和夹馅可能含糖；黄油香、发酵香与夹馅改变感官甜度。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.18 | 0.26 | 0.04 | 0.32 | 0.38 | M-0 |
| 肝 | 0.04 | 阴- | 0.27 | 0.46 | 0.02 | 0.35 | 0.17 | M-0 |
| 脾 | 0.11 | 阳+ | 0.35 | 0.42 | 0.03 | 0.05 | 0.50 | M-0 |
| 肺 | 0.05 | 阴- | 0.32 | 0.49 | 0.14 | 0.16 | 0.21 | M-0 |
| 肾 | 0.04 | 阴- | 0.42 | 0.56 | 0.11 | 0.12 | 0.21 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：该随机交叉研究为 D0/D1（研究中指定产品及近似特定配方），但样本小、持续两周且终点有限；一般可颂长期健康效果证据仍不足。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 甘 0.20、酸 0.11 | 甘 |
| 主归经与方向 | 脾 0.11（阳+） | 无显著归经（中焦负荷） |

- 一致性判定：重大纠偏
- 失真类型：关键词误吸
- 复评依据：常规黄油起酥面包，Jev因摘要中“高纤酸面团实验款改善空腹血糖”误判常规可颂为脾0.11(阳+，健脾)。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
