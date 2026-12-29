# Mapping｜frozen-yogurt

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 14-fermented-dairy-cheese
entry_id: frozen-yogurt
research_ref: references/entries/frozen-yogurt/research.md
summary_ref: references/entries/frozen-yogurt/summary.md
summary_sha256: e516cc567f148128b4bb298195e5bc74bfe4e4cebc0823fc6d7fb80b0809b511
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T14:42:54.926248+00:00
workflow_run_id: 36014763775
workflow_artifact_id: 10813364495
native_result_ref: qa/jev-entry-batches/14-fermented-dairy-cheese/raw/frozen-yogurt.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.07 | M-0 |
| 凉 | 0.05 | M-0 |
| 平 | 0.88 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.85）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.26 | M-IV | 冻酸奶可呈酸、甜与乳香，甜度受配方影响；仅为感官描述。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴+ | 0.09 | 0.25 | 0.31 | 0.26 | 0.18 | M-0 |
| 肝 | 0.04 | 阴- | 0.29 | 0.47 | 0.08 | 0.35 | 0.10 | M-0 |
| 脾 | 0.09 | 阴- | 0.22 | 0.42 | 0.15 | 0.03 | 0.40 | M-0 |
| 肺 | 0.04 | 阴- | 0.17 | 0.37 | 0.35 | 0.20 | 0.08 | M-0 |
| 肾 | 0.05 | 阴+ | 0.23 | 0.41 | 0.41 | 0.10 | 0.08 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：特定冻酸奶短期菌群/粪便代谢物研究为D0，但样本仅9人、无平行对照且终点为替代指标（E-D）；本轮未检得常见商业成品的长期临床结局试验，不能推为疾病预防或治疗效果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.88） | 平(冷食) |
| 五味 | 甘 0.26、酸 0.15 | 甘、酸 |
| 主归经与方向 | 脾 0.09（阴-） | 无显著归经（中焦负荷） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：冷冻含糖酸奶，活菌存活性不定且无临床证据；不应判脾0.09(阴-)。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
