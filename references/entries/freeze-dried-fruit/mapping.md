# Mapping｜freeze-dried-fruit

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 23-snacks-dried-meat
entry_id: freeze-dried-fruit
research_ref: references/entries/freeze-dried-fruit/research.md
summary_ref: references/entries/freeze-dried-fruit/summary.md
summary_sha256: a2eae047f3c320ed586ba143258df5896b1d677d5db182f3c8bdb1860e63939b
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:26:43.909752+00:00
workflow_run_id: 36107650022
workflow_artifact_id: 10851348589
native_result_ref: qa/jev-entry-batches/23-snacks-dried-meat/raw/freeze-dried-fruit.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.99 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.99）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.14 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.40 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.06 | 阴+ | 0.23 | 0.26 | 0.43 | 0.22 | 0.09 | M-0 |
| 肝 | 0.07 | 阴- | 0.37 | 0.53 | 0.17 | 0.26 | 0.04 | M-0 |
| 脾 | 0.10 | 阴- | 0.35 | 0.52 | 0.26 | 0.02 | 0.20 | M-0 |
| 肺 | 0.05 | 阴+ | 0.44 | 0.28 | 0.58 | 0.11 | 0.03 | M-0 |
| 肾 | 0.05 | 阴- | 0.34 | 0.50 | 0.38 | 0.07 | 0.05 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：现有证据限于所述样品、配方或人群；不能将近似商品资料视为整个目录品类的临床结论。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.99） | 平 |
| 五味 | 甘 0.40、酸 0.14 | 甘、酸 |
| 主归经与方向 | 脾 0.10（阴-） | 无显著归经（浓缩果干零食（糖分密度高）） |

- 一致性判定：部分修正
- 失真类型：弱信号误判脾阴-
- 复评依据：真空冷冻干燥保留果肉风味与部分营养，但脱水后游离/天然糖密度大幅提高；Jev脾0.10(阴-)方向不当，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
