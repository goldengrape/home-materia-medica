# Mapping｜black-pepper-sauce

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 29-seasonings
entry_id: black-pepper-sauce
research_ref: references/entries/black-pepper-sauce/research.md
summary_ref: references/entries/black-pepper-sauce/summary.md
summary_sha256: 4a138b4ccc0c29cb58cedf43e202e44727a658882a867300bb10185cc1d926cc
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T08:05:19.196698+00:00
workflow_run_id: 36111002019
workflow_artifact_id: 10852594602
native_result_ref: qa/jev-entry-batches/29-seasonings/raw/black-pepper-sauce.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.93 | M-0 |
| 温 | 0.07 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.91）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.17 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.33 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.54 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.42 | 0.18 | 0.02 | 0.24 | 0.56 | M-0 |
| 肝 | 0.05 | 阳+ | 0.26 | 0.26 | 0.01 | 0.29 | 0.44 | M-0 |
| 脾 | 0.08 | 阳+ | 0.37 | 0.40 | 0.02 | 0.05 | 0.53 | M-0 |
| 肺 | 0.05 | 阳+ | 0.15 | 0.36 | 0.02 | 0.26 | 0.36 | M-0 |
| 肾 | 0.05 | 阳+ | 0.28 | 0.40 | 0.02 | 0.12 | 0.46 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：证据来自中国商品营养标签数据库及英中酱料标签横断面调查；数据按原分类报告，不能代替实验室检测、单品数据或实际食用剂量。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.93） | 微温 |
| 五味 | 咸 0.54、辛 0.33 | 咸、辛 |
| 主归经与方向 | 脾 0.08（阳+） | 无显著归经（辛香高钠黑椒调味酱） |

- 一致性判定：部分修正
- 失真类型：四气偏平/平线归脾
- 复评依据：黑胡椒配酱油、淀粉与糖盐熬制，微温辛咸且钠含量高；Jev判平、脾0.08(阳+)属平线噪声，归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
