# Mapping｜ready-to-eat-chicken-breast

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 34-low-carb-and-modern-foods
entry_id: ready-to-eat-chicken-breast
research_ref: references/entries/ready-to-eat-chicken-breast/research.md
summary_ref: references/entries/ready-to-eat-chicken-breast/summary.md
summary_sha256: f0c83b6b3ab4b6fcddd6f50ecfc9d71d349f50d2fe53b0f99f727b0fbf881fa1
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:04:50.627691+00:00
workflow_run_id: 36116410082
workflow_artifact_id: 10855024295
native_result_ref: qa/jev-entry-batches/34-low-carb-and-modern-foods/raw/ready-to-eat-chicken-breast.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.02 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.98）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.47 | 0.09 | 0.15 | 0.16 | 0.60 | M-0 |
| 肝 | 0.04 | 阳+ | 0.09 | 0.28 | 0.14 | 0.26 | 0.32 | M-0 |
| 脾 | 0.10 | 阳+ | 0.77 | 0.12 | 0.03 | 0.02 | 0.83 | M-0 |
| 肺 | 0.04 | 阳+ | 0.17 | 0.32 | 0.15 | 0.15 | 0.38 | M-0 |
| 肾 | 0.04 | 阳+ | 0.18 | 0.31 | 0.23 | 0.07 | 0.39 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列产品形态、成分、剂量、人群和结局；本条是类别条目，不代表任一品牌的固定配方或已证实功效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 咸 0.15、甘 0.13 | 甘、微咸 |
| 主归经与方向 | 脾 0.10（阳+） | 脾（阳+（高蛋白低脂便捷补益/留意钠）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：即食鸡胸肉为高蛋白低脂便捷肉类，适合增肌减脂期补充蛋白质，选购时需留意腌制钠含量；Jev判脾0.10(阳+)方向合理。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
