# Mapping｜hot-sour-vermicelli

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 21-noodles-instant-meals
entry_id: hot-sour-vermicelli
research_ref: references/entries/hot-sour-vermicelli/research.md
summary_ref: references/entries/hot-sour-vermicelli/summary.md
summary_sha256: 1af294f0bac1cd4a093127077c2b18e325ac1a8fa70d72fc9366ea7a2ae43ce2
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:52:13.322376+00:00
workflow_run_id: 36104825568
workflow_artifact_id: 10850886738
native_result_ref: qa/jev-entry-batches/21-noodles-instant-meals/raw/hot-sour-vermicelli.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.91 | M-0 |
| 温 | 0.06 | M-0 |
| 热 | 0.03 | M-0 |

Jev Choice：**平**（Choice confidence 0.89）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.36 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.40 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.15 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.25 | 0.27 | 0.03 | 0.27 | 0.43 | M-0 |
| 肝 | 0.07 | 阳- | 0.26 | 0.38 | 0.02 | 0.45 | 0.15 | M-0 |
| 脾 | 0.11 | 阴- | 0.30 | 0.47 | 0.03 | 0.03 | 0.47 | M-0 |
| 肺 | 0.05 | 阴- | 0.34 | 0.50 | 0.09 | 0.23 | 0.18 | M-0 |
| 肾 | 0.05 | 阴- | 0.44 | 0.59 | 0.04 | 0.09 | 0.28 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：酸辣粉缺少直接人体研究；相近汤面调查与具体酸辣粉配方有距离，商品标签更适合界定实际组成。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.91） | 微温 |
| 五味 | 辛 0.40、酸 0.36 | 辛、酸、咸 |
| 主归经与方向 | 脾 0.11（阴-） | 无显著归经（高钠辛辣酸粉负荷） |

- 一致性判定：重大纠偏
- 失真类型：四气偏平/方向错乱
- 复评依据：红薯粉配辣椒红油、醋与高钠调味粉包，偏温辛酸刺激胃肠；Jev判平、脾0.11(阴-，化湿消积)失真，应纠偏为微温辛酸、无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
