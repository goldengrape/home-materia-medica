# Mapping｜brussels-sprouts

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 17-modern-fruits-and-vegetables
entry_id: brussels-sprouts
research_ref: references/entries/brussels-sprouts/research.md
summary_ref: references/entries/brussels-sprouts/summary.md
summary_sha256: 2ddb998d4f01a0985e099030a01420c3affe395f9350587d863c8ba8b59bde49
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T05:57:24.955441+00:00
workflow_run_id: 36100718549
workflow_artifact_id: 10849536041
native_result_ref: qa/jev-entry-batches/17-modern-fruits-and-vegetables/raw/brussels-sprouts.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.01 | M-0 |
| 凉 | 0.01 | M-0 |
| 平 | 0.98 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.97）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.14 | M-IV | 抱子甘蓝的苦味会受品种、成熟度和烹调影响；仅记录感官，不转为功效。 |
| 甘 | 0.14 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.09 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳- | 0.32 | 0.26 | 0.13 | 0.49 | 0.12 | M-0 |
| 肝 | 0.11 | 阴- | 0.29 | 0.48 | 0.05 | 0.43 | 0.04 | M-0 |
| 脾 | 0.08 | 阴- | 0.45 | 0.58 | 0.15 | 0.06 | 0.21 | M-0 |
| 肺 | 0.07 | 阴- | 0.22 | 0.41 | 0.22 | 0.32 | 0.05 | M-0 |
| 肾 | 0.05 | 阴- | 0.46 | 0.58 | 0.16 | 0.20 | 0.06 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：抱子甘蓝仅有一项样本极小、持续1周的生物标志物试验，临床结局证据不足（E-D至E-0）。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.98） | 平 |
| 五味 | 苦 0.14、甘 0.14 | 甘、微苦 |
| 主归经与方向 | 肝 0.11（阴-） | 无显著归经（日常十字花科蔬菜） |

- 一致性判定：部分修正
- 失真类型：弱信号强行归肝
- 复评依据：富含纤维与硫苷的常规蔬菜；Jev肝0.11(阴-)仅由代谢酶背景触发，缺乏人体靶向证据，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
