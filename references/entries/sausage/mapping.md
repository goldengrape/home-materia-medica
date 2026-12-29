# Mapping｜sausage

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 23-snacks-dried-meat
entry_id: sausage
research_ref: references/entries/sausage/research.md
summary_ref: references/entries/sausage/summary.md
summary_sha256: 93b40ed4b6bdcd1a69aa284bf8b2450b7b8cd486940124f4ead52bd6ff400aca
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T07:26:44.886025+00:00
workflow_run_id: 36107650022
workflow_artifact_id: 10851348589
native_result_ref: qa/jev-entry-batches/23-snacks-dried-meat/raw/sausage.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.02 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.97）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.11 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.23 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.35 | 0.18 | 0.05 | 0.26 | 0.51 | M-0 |
| 肝 | 0.04 | 阴- | 0.18 | 0.39 | 0.03 | 0.31 | 0.27 | M-0 |
| 脾 | 0.06 | 阳+ | 0.40 | 0.38 | 0.03 | 0.04 | 0.55 | M-0 |
| 肺 | 0.04 | 阴- | 0.28 | 0.46 | 0.05 | 0.25 | 0.24 | M-0 |
| 肾 | 0.04 | 阳+ | 0.25 | 0.41 | 0.06 | 0.09 | 0.44 | M-0 |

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
| 四气 | 平（0.98） | 平 |
| 五味 | 咸 0.23、甘 0.11 | 咸 |
| 主归经与方向 | 脾 0.06（阳+） | 无显著归经（加工肉制品（高钠/饱和脂肪/IARC 1类）） |

- 一致性判定：重大纠偏
- 失真类型：加工肉误判健脾
- 复评依据：香肠属明确加工肉制品，高钠高脂，长期过量摄入与慢病风险相关；Jev判脾0.06(阳+)属平线默认归脾，应纠偏为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
