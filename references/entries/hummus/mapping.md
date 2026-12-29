# Mapping｜hummus

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 20-grains-rice-pasta-legumes
entry_id: hummus
research_ref: references/entries/hummus/research.md
summary_ref: references/entries/hummus/summary.md
summary_sha256: 57fac60d88969683e30abe11dbf951cdb674b98a9b663627793ca39599e9e792
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:37:37.016631+00:00
workflow_run_id: 36103697354
workflow_artifact_id: 10850271525
native_result_ref: qa/jev-entry-batches/20-grains-rice-pasta-legumes/raw/hummus.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 1.00 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 1.00）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.18 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.51 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.09 | 0.29 | 0.13 | 0.26 | 0.32 | M-0 |
| 肝 | 0.06 | 阴- | 0.34 | 0.51 | 0.10 | 0.15 | 0.24 | M-0 |
| 脾 | 0.17 | 阳+ | 0.53 | 0.26 | 0.08 | 0.02 | 0.64 | M-0 |
| 肺 | 0.04 | 阴- | 0.33 | 0.50 | 0.18 | 0.12 | 0.20 | M-0 |
| 肾 | 0.05 | 阴- | 0.31 | 0.48 | 0.24 | 0.05 | 0.23 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：鹰嘴豆泥直接餐食证据来自10名健康成人的短时剂量试验；GI结果不表示长期代谢获益，零食研究测量的是复合零食。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 咸 0.51、甘 0.18 | 甘、咸 |
| 主归经与方向 | 脾 0.17（阳+） | 脾（阳+（豆类植物蛋白与纤维）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：以鹰嘴豆泥和芝麻酱为主体的豆类抹酱，富含植物蛋白、纤维与不饱和脂肪，市售品需留意钠含量；Jev判平、咸甘、脾0.17(阳+)基本合理。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
