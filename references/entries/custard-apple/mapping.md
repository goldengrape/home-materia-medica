# Mapping｜custard-apple

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 16-berries-and-tropical-fruits
entry_id: custard-apple
research_ref: references/entries/custard-apple/research.md
summary_ref: references/entries/custard-apple/summary.md
summary_sha256: c3971ffa89533d095f774149204016f1a8941eed4788d44ba2499010904b0bf2
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T05:31:46.584001+00:00
workflow_run_id: 36098927772
workflow_artifact_id: 10848946258
native_result_ref: qa/jev-entry-batches/16-berries-and-tropical-fruits/raw/custard-apple.json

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
| 酸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.38 | M-IV | 成熟释迦果肉有明显甜味，成熟度和品种会影响甜度；只作感官描述。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阴+ | 0.48 | 0.14 | 0.60 | 0.13 | 0.13 | M-0 |
| 肝 | 0.06 | 阴+ | 0.22 | 0.29 | 0.42 | 0.22 | 0.07 | M-0 |
| 脾 | 0.10 | 阴+ | 0.38 | 0.13 | 0.52 | 0.01 | 0.34 | M-0 |
| 肺 | 0.06 | 阴+ | 0.64 | 0.17 | 0.72 | 0.07 | 0.04 | M-0 |
| 肾 | 0.06 | 阴+ | 0.54 | 0.26 | 0.65 | 0.03 | 0.06 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：释迦整果果肉的直接人体结局证据不足（E-0）。现有成分或体外研究不能替代人体证据，也不支持具体临床功效。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（1.00） | 平 |
| 五味 | 甘 0.38 | 甘 |
| 主归经与方向 | 脾 0.10（阴+） | 无显著归经（高糖热带水果） |

- 一致性判定：部分修正
- 失真类型：弱信号强行归脾
- 复评依据：含糖量较高的热带鲜果，无特定人体临床靶向证据；Jev脾0.10(阴+)属背景弱信号，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
