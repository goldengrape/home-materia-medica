# Mapping｜yogurt-fruit-bowl

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 35-new-foods-and-breakfast
entry_id: yogurt-fruit-bowl
research_ref: references/entries/yogurt-fruit-bowl/research.md
summary_ref: references/entries/yogurt-fruit-bowl/summary.md
summary_sha256: a80299b71d3fd9d9575d1d35cfeabdacc520b6764a29407d2ae727cf0751a3ef
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:25:27.002341+00:00
workflow_run_id: 36118326153
workflow_artifact_id: 10856380611
native_result_ref: qa/jev-entry-batches/35-new-foods-and-breakfast/raw/yogurt-fruit-bowl.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.03 | M-0 |
| 凉 | 0.12 | M-0 |
| 平 | 0.85 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.82）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.16 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.37 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阴+ | 0.15 | 0.23 | 0.36 | 0.26 | 0.15 | M-0 |
| 肝 | 0.05 | 阴- | 0.20 | 0.40 | 0.24 | 0.29 | 0.07 | M-0 |
| 脾 | 0.10 | 阳+ | 0.23 | 0.34 | 0.21 | 0.02 | 0.43 | M-0 |
| 肺 | 0.04 | 阴+ | 0.38 | 0.29 | 0.54 | 0.13 | 0.04 | M-0 |
| 肾 | 0.04 | 阴+ | 0.36 | 0.39 | 0.52 | 0.05 | 0.04 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据限于所列研究对象、食品形态、人群、剂量与结局；本条是类别或场景条目，不代表固定品牌配方或已证实的长期功效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.85） | 平 |
| 五味 | 甘 0.37、酸 0.16 | 甘、酸 |
| 主归经与方向 | 脾 0.10（阳+） | 脾（阳+（均衡轻餐组合/注意无糖基底）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：无糖酸奶配鲜果与少量坚果/燕麦构成较均衡的蛋白+纤维组合，冷食偏凉者宜回温；Jev判脾0.10(阳+)在无糖前提下方向合理。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
