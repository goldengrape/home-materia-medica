# Mapping｜corn-syrup

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 30-seasonings-sweeteners
entry_id: corn-syrup
research_ref: references/entries/corn-syrup/research.md
summary_ref: references/entries/corn-syrup/summary.md
summary_sha256: e3343d11454e260f14c5bf61c418c9ed99e04b7c473a71165943ea530987a586
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:14:28.509230+00:00
workflow_run_id: 36111832219
workflow_artifact_id: 10852887506
native_result_ref: qa/jev-entry-batches/30-seasonings-sweeteners/raw/corn-syrup.json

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
| 甘 | 0.48 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.16 | 0.22 | 0.25 | 0.16 | 0.37 | M-0 |
| 肝 | 0.04 | 阴- | 0.18 | 0.39 | 0.15 | 0.23 | 0.23 | M-0 |
| 脾 | 0.08 | 阳+ | 0.22 | 0.26 | 0.30 | 0.03 | 0.41 | M-0 |
| 肺 | 0.04 | 阴- | 0.21 | 0.41 | 0.34 | 0.11 | 0.14 | M-0 |
| 肾 | 0.04 | 阴- | 0.25 | 0.44 | 0.25 | 0.07 | 0.24 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据主要来自商品标签、食品标准或监管评估，不能据此断言该单品具有临床疗效；人群摄入结果与单品成分分析分别解读。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.48 | 甘 |
| 主归经与方向 | 脾 0.08（阳+） | 无显著归经（精制游离糖浆（高升糖负荷）） |

- 一致性判定：部分修正
- 失真类型：糖浆默认归脾
- 复评依据：玉米淀粉水解制成的葡萄糖浆，纯游离糖来源；Jev脾0.08(阳+)属平线默认归脾，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
