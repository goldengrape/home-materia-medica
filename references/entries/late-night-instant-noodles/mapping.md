# Mapping｜late-night-instant-noodles

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 36-afternoon-and-night-scenes
entry_id: late-night-instant-noodles
research_ref: references/entries/late-night-instant-noodles/research.md
summary_ref: references/entries/late-night-instant-noodles/summary.md
summary_sha256: 2d6b8d9a17b9be4926ede51cbe9ea988d07014da9338e7956905bae52c9dc0e8
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:33:01.608343+00:00
workflow_run_id: 36119043810
workflow_artifact_id: 10856616929
native_result_ref: qa/jev-entry-batches/36-afternoon-and-night-scenes/raw/late-night-instant-noodles.json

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
| 甘 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳- | 0.23 | 0.22 | 0.02 | 0.42 | 0.34 | M-0 |
| 肝 | 0.04 | 阳- | 0.27 | 0.40 | 0.02 | 0.45 | 0.13 | M-0 |
| 脾 | 0.07 | 阴- | 0.29 | 0.47 | 0.02 | 0.06 | 0.45 | M-0 |
| 肺 | 0.04 | 阴- | 0.33 | 0.50 | 0.04 | 0.29 | 0.17 | M-0 |
| 肾 | 0.04 | 阴- | 0.41 | 0.55 | 0.04 | 0.22 | 0.19 | M-0 |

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
| 五味 | 咸 0.15 | 咸 |
| 主归经与方向 | 脾 0.07（阴-） | 无显著归经（夜间高钠精制碳水夜宵负荷（扰眠/水肿/代谢压力）） |

- 一致性判定：重大纠偏
- 失真类型：夜宵场景误判脾阴-
- 复评依据：深夜进食高钠油炸方便面既加重夜间血糖与血压/水肿负荷，又影响昼夜节律与睡眠；Jev判脾0.07(阴-，化湿消积)完全背离场景逻辑，应纠偏为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
