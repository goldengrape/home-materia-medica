# Mapping｜vending-machine-snacks

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 37-office-and-fitness-scenes
entry_id: vending-machine-snacks
research_ref: references/entries/vending-machine-snacks/research.md
summary_ref: references/entries/vending-machine-snacks/summary.md
summary_sha256: 54f6106446214e329cb1ad9a36f3b8903b7006a44fa15f4f8aa145009bef82f1
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T09:44:06.849531+00:00
workflow_run_id: 36120250267
workflow_artifact_id: 10857540243
native_result_ref: qa/jev-entry-batches/37-office-and-fitness-scenes/raw/vending-machine-snacks.json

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
| 苦 | 0.03 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.25 | 0.30 | 0.05 | 0.44 | 0.21 | M-0 |
| 肝 | 0.03 | 阳- | 0.30 | 0.42 | 0.03 | 0.47 | 0.08 | M-0 |
| 脾 | 0.06 | 阴- | 0.32 | 0.49 | 0.03 | 0.09 | 0.39 | M-0 |
| 肺 | 0.03 | 阴- | 0.23 | 0.42 | 0.10 | 0.38 | 0.10 | M-0 |
| 肾 | 0.04 | 阴- | 0.43 | 0.56 | 0.08 | 0.20 | 0.16 | M-0 |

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
| 五味 | 甘 0.08 | 甘、咸 |
| 主归经与方向 | 脾 0.06（阴-） | 无显著归经（自动售货机超加工零食场景（高糖高钠主导）） |

- 一致性判定：部分修正
- 失真类型：平线塌缩默认归脾
- 复评依据：自动售货机高占比商品为含糖饮料、薯片、饼干与巧克力棒，属典型高糖高钠冲动消费环境；Jev脾0.06(阴-)属平线塌缩，归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
