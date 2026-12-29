# Mapping｜cashew-butter

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 12-seeds-and-butters
entry_id: cashew-butter
research_ref: references/entries/cashew-butter/research.md
summary_ref: references/entries/cashew-butter/summary.md
summary_sha256: d39c1a094d75ca4bcf3e46e72eed42a1e52c1f001b276b237583ad37e1c571d8
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T13:36:16.382323+00:00
workflow_run_id: 36006762786
workflow_artifact_id: 10810717078
native_result_ref: qa/jev-entry-batches/12-seeds-and-butters/raw/cashew-butter.json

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
| 甘 | 0.20 | M-IV | 腰果酱口感细腻、坚果甜香明显；配方添加物会改变咸甜和能量。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.10 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阴+ | 0.15 | 0.20 | 0.36 | 0.17 | 0.27 | M-0 |
| 肝 | 0.06 | 阴+ | 0.26 | 0.27 | 0.45 | 0.12 | 0.16 | M-0 |
| 脾 | 0.09 | 阳+ | 0.22 | 0.18 | 0.39 | 0.02 | 0.41 | M-0 |
| 肺 | 0.05 | 阴+ | 0.27 | 0.31 | 0.45 | 0.10 | 0.14 | M-0 |
| 肾 | 0.06 | 阴+ | 0.54 | 0.22 | 0.65 | 0.04 | 0.09 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：腰果酱成品未检得 D0 人体研究（E-0）。整粒腰果 RCT 为 D2（共享原料但食品基质不同），包括约 51 名轻度高胆固醇成人的随机交叉受控喂养试验；不得改写为腰果酱证据。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.20、咸 0.10 | 甘 |
| 主归经与方向 | 脾 0.09（阳+） | 无显著归经（平补） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：无成品临床试验，高脂厚腻抹酱，Jev判脾0.09(阳+)不贴切。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
