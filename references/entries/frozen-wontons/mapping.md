# Mapping｜frozen-wontons

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 22-prepared-foods-crisps
entry_id: frozen-wontons
research_ref: references/entries/frozen-wontons/research.md
summary_ref: references/entries/frozen-wontons/summary.md
summary_sha256: f183a32a12acec8acf50313538259250e06edf2cfa79743849ded895f3bf486a
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:07:03.562762+00:00
workflow_run_id: 36106030119
workflow_artifact_id: 10850124615
native_result_ref: qa/jev-entry-batches/22-prepared-foods-crisps/raw/frozen-wontons.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.01 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.99）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.12 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.14 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.33 | 0.22 | 0.05 | 0.23 | 0.50 | M-0 |
| 肝 | 0.03 | 阳- | 0.20 | 0.39 | 0.02 | 0.40 | 0.19 | M-0 |
| 脾 | 0.09 | 阳+ | 0.54 | 0.30 | 0.02 | 0.02 | 0.66 | M-0 |
| 肺 | 0.04 | 阴- | 0.22 | 0.42 | 0.09 | 0.14 | 0.35 | M-0 |
| 肾 | 0.04 | 阴- | 0.37 | 0.53 | 0.07 | 0.08 | 0.32 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：目前只有合并类别的官方标签抽检可供参考，没有馄饨专属健康结局证据。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 平 |
| 五味 | 咸 0.14、甘 0.12 | 咸、甘 |
| 主归经与方向 | 脾 0.09（阳+） | 脾（阳+（轻主食/留意汤包钠）） |

- 一致性判定：部分修正
- 失真类型：弱信号与钠负荷提示
- 复评依据：薄皮肉馅速冻面食，本身属温和主食，但附带调味汤包往往高钠；Jev脾0.09(阳+)需限定为日常主食供能。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
