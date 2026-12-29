# Mapping｜fish-tofu

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 25-fish-tofu-meals
entry_id: fish-tofu
research_ref: references/entries/fish-tofu/research.md
summary_ref: references/entries/fish-tofu/summary.md
summary_sha256: 07336e4bd3625815aad8c2d8af07e59bd2d3b1bd2e09c74cb66b6ed68eb54ae0
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:43:01.025541+00:00
workflow_run_id: 36109049026
workflow_artifact_id: 10852585965
native_result_ref: qa/jev-entry-batches/25-fish-tofu-meals/raw/fish-tofu.json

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
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.28 | 0.20 | 0.19 | 0.15 | 0.46 | M-0 |
| 肝 | 0.04 | 阴- | 0.22 | 0.42 | 0.12 | 0.22 | 0.24 | M-0 |
| 脾 | 0.07 | 阳+ | 0.55 | 0.27 | 0.05 | 0.02 | 0.66 | M-0 |
| 肺 | 0.04 | 阴- | 0.25 | 0.44 | 0.18 | 0.12 | 0.26 | M-0 |
| 肾 | 0.05 | 阴- | 0.25 | 0.44 | 0.30 | 0.05 | 0.21 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据来自商品成分分析、短期随机试验、连锁菜单调查或全国饮食调查；研究设计、样本和食品类别限制按原研究保留。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.13、咸 0.13 | 咸、甘 |
| 主归经与方向 | 脾 0.07（阳+） | 无显著归经（高钠鱼糜淀粉加工品） |

- 一致性判定：部分修正
- 失真类型：平线塌缩默认归脾
- 复评依据：鱼豆腐为鱼糜、淀粉、植物油与调味料复配的火锅/零食加工品，钠含量高；Jev脾0.07(阳+)属平线塌缩，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
