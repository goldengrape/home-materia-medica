# Mapping｜milk-chocolate

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 06-nuts-cocoa-chocolate
entry_id: milk-chocolate
research_ref: references/entries/milk-chocolate/research.md
summary_ref: references/entries/milk-chocolate/summary.md
summary_sha256: 64fb0c92348d065742f86db7a156331fff13c3ff287d39c7d10d28a185436a5a
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T10:44:20.725944+00:00
workflow_run_id: 35988940964
workflow_artifact_id: 10803037445
native_result_ref: qa/jev-entry-batches/06-nuts-cocoa-chocolate/raw/milk-chocolate.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.97 | M-0 |
| 温 | 0.02 | M-0 |
| 热 | 0.01 | M-0 |

Jev Choice：**平**（Choice confidence 0.95）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.62 | M-IV | 糖与乳成分带来明显甜味和奶香，甜度随品牌配方而异，仅作感官描述。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.10 | 阳+ | 0.38 | 0.10 | 0.17 | 0.19 | 0.54 | M-0 |
| 肝 | 0.06 | 阳- | 0.28 | 0.30 | 0.10 | 0.46 | 0.14 | M-0 |
| 脾 | 0.10 | 阴+ | 0.14 | 0.26 | 0.36 | 0.03 | 0.35 | M-0 |
| 肺 | 0.05 | 阴- | 0.11 | 0.34 | 0.31 | 0.26 | 0.09 | M-0 |
| 肾 | 0.05 | 阴+ | 0.21 | 0.30 | 0.40 | 0.15 | 0.15 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：可可黄烷醇研究往往使用专门配制的高黄烷醇食品；试验剂量和研究人群不足以说明常规牛奶巧克力有长期心血管或其他临床获益。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.97） | 平 |
| 五味 | 甘 0.62、苦 0.13 | 甘、微苦 |
| 主归经与方向 | 心 0.10（阳+） | 无显著归经（中焦负荷） |

- 一致性判定：重大纠偏
- 失真类型：方向错乱
- 复评依据：高糖高脂+稀释可可，临床证据薄弱；Jev竟给心0.10(阳+)与黑巧(心阳-)方向完全相反，且判脾阴+过誉。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
