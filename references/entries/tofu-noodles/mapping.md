# Mapping｜tofu-noodles

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 34-low-carb-and-modern-foods
entry_id: tofu-noodles
research_ref: references/entries/tofu-noodles/research.md
summary_ref: references/entries/tofu-noodles/summary.md
summary_sha256: 15678a4f446dd21038aeba05d684f12cb60086d201cdf45328235c63f29d7d73
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:04:49.776604+00:00
workflow_run_id: 36116410082
workflow_artifact_id: 10855024295
native_result_ref: qa/jev-entry-batches/34-low-carb-and-modern-foods/raw/tofu-noodles.json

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
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.16 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.07 | 0.25 | 0.28 | 0.30 | 0.17 | M-0 |
| 肝 | 0.05 | 阴- | 0.16 | 0.37 | 0.21 | 0.34 | 0.08 | M-0 |
| 脾 | 0.09 | 阳+ | 0.43 | 0.28 | 0.12 | 0.03 | 0.57 | M-0 |
| 肺 | 0.04 | 阴- | 0.25 | 0.44 | 0.30 | 0.15 | 0.11 | M-0 |
| 肾 | 0.05 | 阴+ | 0.45 | 0.32 | 0.58 | 0.05 | 0.05 | M-0 |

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
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.16 | 甘、淡 |
| 主归经与方向 | 脾 0.09（阳+） | 脾（阳+（高蛋白低碳豆制替代主食）） |

- 一致性判定：部分修正
- 失真类型：弱信号确认豆制品蛋白定位
- 复评依据：豆腐面/千张丝以大豆蛋白为主，低升糖、高植物蛋白，可作温和补益替代主食；Jev脾0.09(阳+)方向合理但分数偏低。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
