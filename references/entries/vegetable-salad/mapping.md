# Mapping｜vegetable-salad

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 18-vegetables-and-salads
entry_id: vegetable-salad
research_ref: references/entries/vegetable-salad/research.md
summary_ref: references/entries/vegetable-salad/summary.md
summary_sha256: f37ba64d12b501276e8909dc8f8f65641b2a05ac0d4646ed19c84ecc636267b5
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:14:07.615258+00:00
workflow_run_id: 36101936949
workflow_artifact_id: 10848839478
native_result_ref: qa/jev-entry-batches/18-vegetables-and-salads/raw/vegetable-salad.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.03 | M-0 |
| 凉 | 0.21 | M-0 |
| 平 | 0.76 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.70）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.11 | 0.24 | 0.27 | 0.33 | 0.16 | M-0 |
| 肝 | 0.06 | 阴- | 0.24 | 0.42 | 0.15 | 0.39 | 0.04 | M-0 |
| 脾 | 0.07 | 阴- | 0.46 | 0.59 | 0.18 | 0.03 | 0.20 | M-0 |
| 肺 | 0.06 | 阴+ | 0.34 | 0.31 | 0.51 | 0.16 | 0.02 | M-0 |
| 肾 | 0.04 | 阴- | 0.50 | 0.62 | 0.26 | 0.07 | 0.05 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：人体资料限于固定配方的急性吸收试验（E-C）；没有足以支持所有蔬菜沙拉具有统一长期健康效果的直接证据。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.76） | 凉 |
| 五味 | 甘 0.13 | 淡、微甘 |
| 主归经与方向 | 脾 0.07（阴-） | 无显著归经（冷食配餐（依酱料而变）） |

- 一致性判定：部分修正
- 失真类型：弱信号强行归脾
- 复评依据：生冷蔬菜组合，四气偏凉，营养结构高度取决于搭配酱料；Jev脾0.07(阴-)属平线塌缩，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
