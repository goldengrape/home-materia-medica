# Mapping｜prepared-rice-bowl

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 22-prepared-foods-crisps
entry_id: prepared-rice-bowl
research_ref: references/entries/prepared-rice-bowl/research.md
summary_ref: references/entries/prepared-rice-bowl/summary.md
summary_sha256: 6a1428d62c24b06eaf5851f965874cf620eaf35b92097cc11b666ebddb23037a
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:07:04.627248+00:00
workflow_run_id: 36106030119
workflow_artifact_id: 10850124615
native_result_ref: qa/jev-entry-batches/22-prepared-foods-crisps/raw/prepared-rice-bowl.json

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
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.21 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.31 | 0.21 | 0.04 | 0.27 | 0.48 | M-0 |
| 肝 | 0.03 | 阳- | 0.26 | 0.37 | 0.02 | 0.44 | 0.17 | M-0 |
| 脾 | 0.09 | 阳+ | 0.61 | 0.24 | 0.03 | 0.02 | 0.71 | M-0 |
| 肺 | 0.04 | 阴- | 0.22 | 0.41 | 0.14 | 0.15 | 0.30 | M-0 |
| 肾 | 0.04 | 阴- | 0.37 | 0.52 | 0.07 | 0.10 | 0.31 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：预制盖饭资料来自韩国32款带浇头米饭的商品标签调查，尚无整类长期人体结局证据。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.21、咸 0.11 | 甘、咸 |
| 主归经与方向 | 脾 0.09（阳+） | 无显著归经（预制盖饭（高钠碳水为主）） |

- 一致性判定：部分修正
- 失真类型：弱信号默认归脾
- 复评依据：料理包盖饭以精制白米配高钠重汁浇头为主；Jev脾0.09(阳+)属弱信号默认归脾，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
