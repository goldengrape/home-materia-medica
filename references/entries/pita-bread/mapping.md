# Mapping｜pita-bread

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 19-breads-and-breakfast-grains
entry_id: pita-bread
research_ref: references/entries/pita-bread/research.md
summary_ref: references/entries/pita-bread/summary.md
summary_sha256: 8428e879c351c2f7c5117f1e1ef2f76313ef0742714b05fcfdb39b889c50a89d
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:23:33.094570+00:00
workflow_run_id: 36102634097
workflow_artifact_id: 10849314949
native_result_ref: qa/jev-entry-batches/19-breads-and-breakfast-grains/raw/pita-bread.json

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
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.25 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.40 | 0.22 | 0.05 | 0.18 | 0.55 | M-0 |
| 肝 | 0.04 | 阴- | 0.17 | 0.37 | 0.03 | 0.28 | 0.32 | M-0 |
| 脾 | 0.16 | 阳+ | 0.68 | 0.20 | 0.02 | 0.02 | 0.76 | M-0 |
| 肺 | 0.06 | 阴- | 0.19 | 0.39 | 0.15 | 0.10 | 0.36 | M-0 |
| 肾 | 0.04 | 阴- | 0.30 | 0.48 | 0.08 | 0.10 | 0.34 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：披塔饼的直接健康结局证据不足（E-0）；已完成的GI研究登记没有公开结果。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 平 |
| 五味 | 甘 0.25、咸 0.08 | 甘、微咸 |
| 主归经与方向 | 脾 0.16（阳+） | 脾（阳+（基础小麦主食）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：中东发酵扁面包，低油基础碳水主食；Jev判平、甘、脾0.16(阳+)符合谷物主食定位。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
