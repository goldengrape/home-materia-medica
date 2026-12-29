# Mapping｜processed-cheese

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 14-fermented-dairy-cheese
entry_id: processed-cheese
research_ref: references/entries/processed-cheese/research.md
summary_ref: references/entries/processed-cheese/summary.md
summary_sha256: 5f884477e01225ea2bd444cba08ccb66342d1ca9895163dffa571eeab2454f72
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T14:42:57.251144+00:00
workflow_run_id: 36014763775
workflow_artifact_id: 10813364495
native_result_ref: qa/jev-entry-batches/14-fermented-dairy-cheese/raw/processed-cheese.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.99）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.35 | M-IV | 咸味随盐分、乳化配方与品牌不同，仅作感官描述。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴- | 0.09 | 0.32 | 0.14 | 0.25 | 0.29 | M-0 |
| 肝 | 0.04 | 阴- | 0.30 | 0.47 | 0.08 | 0.29 | 0.16 | M-0 |
| 脾 | 0.07 | 阴- | 0.29 | 0.46 | 0.17 | 0.03 | 0.34 | M-0 |
| 肺 | 0.04 | 阴- | 0.37 | 0.53 | 0.23 | 0.12 | 0.12 | M-0 |
| 肾 | 0.10 | 阴- | 0.60 | 0.70 | 0.13 | 0.07 | 0.10 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：未检得再制奶酪类别的长期人体结局干预（E-0）。直接产品证据为美国零售269份再制奶酪的成分分析（D0）：平均钠约1,242 mg/100 g，产品范围显著；法规身份定义不等于健康效果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 平 |
| 五味 | 咸 0.35、甘 0.11 | 咸 |
| 主归经与方向 | 肾 0.10（阴-） | 无显著归经（高钠负荷） |

- 一致性判定：重大纠偏
- 失真类型：关键词误吸
- 复评依据：高钠与磷酸盐乳化再制奶酪，无健康获益；Jev把高钠/磷酸盐安全警示误判为肾0.10(阴-，利水渗湿)！
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
