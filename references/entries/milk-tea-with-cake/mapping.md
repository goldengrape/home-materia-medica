# Mapping｜milk-tea-with-cake

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 36-afternoon-and-night-scenes
entry_id: milk-tea-with-cake
research_ref: references/entries/milk-tea-with-cake/research.md
summary_ref: references/entries/milk-tea-with-cake/summary.md
summary_sha256: 13dd8ba12ed50456e27e97cac06e526bb4d474f93e53f4cc981b424f0483ada5
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:32:59.783241+00:00
workflow_run_id: 36119043810
workflow_artifact_id: 10856616929
native_result_ref: qa/jev-entry-batches/36-afternoon-and-night-scenes/raw/milk-tea-with-cake.json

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
| 苦 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.29 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.06 | 阳- | 0.22 | 0.20 | 0.06 | 0.41 | 0.33 | M-0 |
| 肝 | 0.04 | 阳- | 0.36 | 0.35 | 0.03 | 0.52 | 0.10 | M-0 |
| 脾 | 0.08 | 阴- | 0.26 | 0.44 | 0.10 | 0.05 | 0.41 | M-0 |
| 肺 | 0.05 | 阳- | 0.24 | 0.35 | 0.12 | 0.43 | 0.10 | M-0 |
| 肾 | 0.04 | 阴- | 0.39 | 0.55 | 0.14 | 0.14 | 0.17 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列配方、食品组合、人群、进食时间和结局；本条是生活场景条目，不代表固定份量或长期健康效果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.29、苦 0.08 | 甘 |
| 主归经与方向 | 脾 0.08（阴-） | 无显著归经（双高糖高脂下午茶负荷（血糖与热量叠加）） |

- 一致性判定：重大纠偏
- 失真类型：高糖组合误判脾阴-
- 复评依据：含糖奶茶叠加奶油蛋糕构成典型双高游离糖与饱和脂肪负荷；Jev判脾0.08(阴-，化湿消积)完全反向，应纠偏为无显著归经（中焦甜腻负荷）。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
