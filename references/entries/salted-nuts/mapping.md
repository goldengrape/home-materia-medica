# Mapping｜salted-nuts

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 11-tree-nut-snacks
entry_id: salted-nuts
research_ref: references/entries/salted-nuts/research.md
summary_ref: references/entries/salted-nuts/summary.md
summary_sha256: 3ce7cc71149e7efb79d99b5829d373889b53b697ed245c59b0560f928c289da0
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T12:58:20.219475+00:00
workflow_run_id: 36003283893
workflow_artifact_id: 10809600316
native_result_ref: qa/jev-entry-batches/11-tree-nut-snacks/raw/salted-nuts.json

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
| 苦 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.12 | M-IV | 坚果本身可有轻甜和油脂香；盐焗产品的主要感官差异来自盐与烘烤，不能据此判定传统药味。 |
| 辛 | 0.08 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.34 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阳+ | 0.16 | 0.26 | 0.05 | 0.32 | 0.37 | M-0 |
| 肝 | 0.06 | 阴- | 0.12 | 0.33 | 0.16 | 0.33 | 0.18 | M-0 |
| 脾 | 0.08 | 阴- | 0.28 | 0.46 | 0.05 | 0.04 | 0.45 | M-0 |
| 肺 | 0.04 | 阴- | 0.32 | 0.50 | 0.15 | 0.19 | 0.16 | M-0 |
| 肾 | 0.06 | 阴- | 0.52 | 0.64 | 0.10 | 0.10 | 0.16 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：本条成品类别的临床结局证据未建立（E-0）；Tey 等研究是 D1（单一榛子品种的烘烤+轻盐组合），无法隔离钠效应。食品组成数据库仅提供具体产品记录（D0），不等同疗效证据。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 咸 0.34、甘 0.12 | 咸、甘 |
| 主归经与方向 | 脾 0.08（阴-） | 无显著归经（无） |

- 一致性判定：部分修正
- 失真类型：默认归脾
- 复评依据：盐焗调味坚果，高钠暴露为主，无成品RCT；不应判脾0.08(阴-)。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
