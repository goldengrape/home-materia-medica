# Mapping｜buckwheat-noodles

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 20-grains-rice-pasta-legumes
entry_id: buckwheat-noodles
research_ref: references/entries/buckwheat-noodles/research.md
summary_ref: references/entries/buckwheat-noodles/summary.md
summary_sha256: ae2118f1cbff127cf2a4965755626d7a79869fd74671355fc37273c175f43d87
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:37:35.461059+00:00
workflow_run_id: 36103697354
workflow_artifact_id: 10850271525
native_result_ref: qa/jev-entry-batches/20-grains-rice-pasta-legumes/raw/buckwheat-noodles.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.01 | M-0 |
| 凉 | 0.03 | M-0 |
| 平 | 0.96 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.95）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.10 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.33 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.06 | 阳- | 0.37 | 0.26 | 0.06 | 0.53 | 0.15 | M-0 |
| 肝 | 0.07 | 阳- | 0.40 | 0.36 | 0.04 | 0.55 | 0.05 | M-0 |
| 脾 | 0.16 | 阳+ | 0.22 | 0.37 | 0.02 | 0.20 | 0.41 | M-0 |
| 肺 | 0.06 | 阴- | 0.26 | 0.45 | 0.12 | 0.36 | 0.07 | M-0 |
| 肾 | 0.06 | 阴- | 0.34 | 0.51 | 0.12 | 0.28 | 0.09 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：直接面条研究报告特定鞑靼荞麦面的40分钟血糖差异，但公开摘要未报告样本量和完整方法，结果不确定性较高。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.96） | 平 |
| 五味 | 甘 0.33、苦 0.10 | 甘、微苦 |
| 主归经与方向 | 脾 0.16（阳+） | 脾（阳+（全谷杂粮面食）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：荞麦面较精白面粉具更佳纤维与低GI潜力，但市售荞麦面常以小麦粉为主；Jev判平、甘微苦、脾0.16(阳+)基本合理。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
