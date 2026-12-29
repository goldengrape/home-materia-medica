# Mapping｜frozen-berries

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 17-modern-fruits-and-vegetables
entry_id: frozen-berries
research_ref: references/entries/frozen-berries/research.md
summary_ref: references/entries/frozen-berries/summary.md
summary_sha256: bc1282c55278a2a3d29c228a841382eb418f58c533a939171f8602f83b2e8e0e
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T05:57:24.244118+00:00
workflow_run_id: 36100718549
workflow_artifact_id: 10849536041
native_result_ref: qa/jev-entry-batches/17-modern-fruits-and-vegetables/raw/frozen-berries.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.03 | M-0 |
| 凉 | 0.03 | M-0 |
| 平 | 0.94 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.92）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.17 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.17 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.05 | 阴+ | 0.36 | 0.20 | 0.51 | 0.24 | 0.05 | M-0 |
| 肝 | 0.05 | 阴+ | 0.14 | 0.32 | 0.35 | 0.31 | 0.02 | M-0 |
| 脾 | 0.06 | 阴+ | 0.24 | 0.36 | 0.43 | 0.04 | 0.17 | M-0 |
| 肺 | 0.05 | 阴+ | 0.36 | 0.25 | 0.53 | 0.20 | 0.02 | M-0 |
| 肾 | 0.05 | 阴+ | 0.34 | 0.41 | 0.50 | 0.07 | 0.02 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：不加糖冷冻混合莓果的直接人体健康结局证据不足（E-0）。食品安全方面存在官方记录的病毒污染暴发与监测资料，不能据此推定每件商品受污染。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.94） | 凉 |
| 五味 | 酸 0.17、甘 0.17 | 甘、酸 |
| 主归经与方向 | 脾 0.06（阴+） | 无显著归经（冷冻果品（保留多酚/寒凉慎中）） |

- 一致性判定：部分修正
- 失真类型：四气偏平/弱信号归脾
- 复评依据：冷冻工艺保留浆果基本营养，但低温直接食用偏凉；Jev判平、脾0.06(阴+)属平线噪声，应归为无显著归经。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
