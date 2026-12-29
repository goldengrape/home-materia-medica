# Mapping｜plant-based-burger

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 25-fish-tofu-meals
entry_id: plant-based-burger
research_ref: references/entries/plant-based-burger/research.md
summary_ref: references/entries/plant-based-burger/summary.md
summary_sha256: d60c0d75e176bc137c37c1384d24e226415bd00af771af0094757b0dcfd0d0e4
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:43:02.448802+00:00
workflow_run_id: 36109049026
workflow_artifact_id: 10852585965
native_result_ref: qa/jev-entry-batches/25-fish-tofu-meals/raw/plant-based-burger.json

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
| 甘 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.13 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.07 | 阳- | 0.44 | 0.22 | 0.04 | 0.58 | 0.16 | M-0 |
| 肝 | 0.06 | 阳- | 0.41 | 0.37 | 0.02 | 0.56 | 0.05 | M-0 |
| 脾 | 0.07 | 阳+ | 0.38 | 0.39 | 0.03 | 0.05 | 0.53 | M-0 |
| 肺 | 0.04 | 阳- | 0.25 | 0.37 | 0.08 | 0.43 | 0.12 | M-0 |
| 肾 | 0.04 | 阴- | 0.46 | 0.60 | 0.07 | 0.20 | 0.13 | M-0 |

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
| 五味 | 咸 0.13、甘 0.08 | 咸、甘 |
| 主归经与方向 | 心 0.07（阳-） | 无显著归经（植物肉替代汉堡（高钠/SWAP-MEAT提示较红肉轻度降LDL）） |

- 一致性判定：部分修正
- 失真类型：弱信号归心/高钠提醒
- 复评依据：SWAP-MEAT交叉试验提示以植物肉替代红肉可轻度降低LDL-C，但作为汉堡成品仍属高钠超加工快餐；Jev心0.07(阳-)极弱，归为无显著归经并注明替代红肉背景。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
