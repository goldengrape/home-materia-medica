# Mapping｜high-protein-ice-cream

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 31-nutrition-supplements
entry_id: high-protein-ice-cream
research_ref: references/entries/high-protein-ice-cream/research.md
summary_ref: references/entries/high-protein-ice-cream/summary.md
summary_sha256: 135402f209f7d7e4650f9a3b028585af9eae93c29dcc11a4517b98b50f549b77
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:22:38.600067+00:00
workflow_run_id: 36112561528
workflow_artifact_id: 10853837240
native_result_ref: qa/jev-entry-batches/31-nutrition-supplements/raw/high-protein-ice-cream.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.05 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.94 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.92）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.26 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.22 | 0.16 | 0.32 | 0.11 | 0.41 | M-0 |
| 肝 | 0.04 | 阴- | 0.21 | 0.41 | 0.13 | 0.27 | 0.19 | M-0 |
| 脾 | 0.10 | 阳+ | 0.54 | 0.20 | 0.13 | 0.01 | 0.66 | M-0 |
| 肺 | 0.04 | 阴+ | 0.25 | 0.30 | 0.45 | 0.09 | 0.16 | M-0 |
| 肾 | 0.05 | 阴+ | 0.45 | 0.23 | 0.58 | 0.04 | 0.15 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：临床试验中的蛋白原料、营养素或研究剂量与市售复合食品不是同一暴露；本条保留人群、配方和结局范围。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.94） | 寒 |
| 五味 | 甘 0.26 | 甘 |
| 主归经与方向 | 脾 0.10（阳+） | 无显著归经（寒凉低糖高蛋白冰品（糖醇慎胃肠）） |

- 一致性判定：重大纠偏
- 失真类型：四气偏平/冰品误判健脾
- 复评依据：冷冻冰品性质偏寒凉且常含较高糖醇，易刺激脾胃；Jev判平0.94、脾0.10(阳+，健脾)既忽略寒凉又误归健脾，应纠偏为寒、甘、无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
