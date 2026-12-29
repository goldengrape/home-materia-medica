# Mapping｜brown-rice

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 20-grains-rice-pasta-legumes
entry_id: brown-rice
research_ref: references/entries/brown-rice/research.md
summary_ref: references/entries/brown-rice/summary.md
summary_sha256: a43f6e9ae75ec911dcc01863ff9163c247146a6979a3e7ccb306726e10dd5811
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:37:36.201456+00:00
workflow_run_id: 36103697354
workflow_artifact_id: 10850271525
native_result_ref: qa/jev-entry-batches/20-grains-rice-pasta-legumes/raw/brown-rice.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.98）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.52 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.18 | 0.20 | 0.12 | 0.30 | 0.38 | M-0 |
| 肝 | 0.05 | 阴- | 0.24 | 0.43 | 0.07 | 0.28 | 0.22 | M-0 |
| 脾 | 0.33 | 阳+ | 0.63 | 0.19 | 0.05 | 0.04 | 0.72 | M-0 |
| 肺 | 0.06 | 阴- | 0.14 | 0.36 | 0.26 | 0.06 | 0.32 | M-0 |
| 肾 | 0.07 | 阴- | 0.21 | 0.40 | 0.26 | 0.07 | 0.27 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：糙米饭的短期比较证据来自15名超重无糖尿病成人的5日随机交叉喂养，观察到连续血糖指标差异，长期临床结局未知。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 平 |
| 五味 | 甘 0.52 | 甘 |
| 主归经与方向 | 脾 0.33（阳+） | 脾（阳+（全谷主食养中）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：保留糠层与胚芽的全谷稻米，膳食纤维与B族维生素高于白米，适合日常替代部分精白米；Jev判平、甘0.52、脾0.33(阳+)合理。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
