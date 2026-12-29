# Mapping｜romaine-lettuce

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 18-vegetables-and-salads
entry_id: romaine-lettuce
research_ref: references/entries/romaine-lettuce/research.md
summary_ref: references/entries/romaine-lettuce/summary.md
summary_sha256: fd36b8c92a5c8a2f85f60f9a0056b0230f031edbf1f3958d48ea4a669c508984
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:14:06.607726+00:00
workflow_run_id: 36101936949
workflow_artifact_id: 10848839478
native_result_ref: qa/jev-entry-batches/18-vegetables-and-salads/raw/romaine-lettuce.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.01 | M-0 |
| 凉 | 0.14 | M-0 |
| 平 | 0.85 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.81）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.10 | M-IV | 叶片与品种可能带轻微苦味；仅作感官描述。 |
| 甘 | 0.19 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳- | 0.20 | 0.27 | 0.28 | 0.40 | 0.05 | M-0 |
| 肝 | 0.07 | 阴- | 0.21 | 0.41 | 0.17 | 0.39 | 0.03 | M-0 |
| 脾 | 0.13 | 阴- | 0.36 | 0.52 | 0.20 | 0.04 | 0.24 | M-0 |
| 肺 | 0.07 | 阴+ | 0.43 | 0.28 | 0.56 | 0.14 | 0.02 | M-0 |
| 肾 | 0.05 | 阴- | 0.40 | 0.55 | 0.32 | 0.10 | 0.02 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：直接人体资料来自一项小样本急性整餐试验（E-C）；研究观察餐后替代指标，没有评估长期疾病结局。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.85） | 凉 |
| 五味 | 甘 0.19、苦 0.10 | 甘、微苦 |
| 主归经与方向 | 脾 0.13（阴-） | 无显著归经（生食叶菜） |

- 一致性判定：部分修正
- 失真类型：四气偏平/弱信号归脾
- 复评依据：生食为主的清爽叶菜，偏凉；Jev脾0.13(阴-)属弱信号误归，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
