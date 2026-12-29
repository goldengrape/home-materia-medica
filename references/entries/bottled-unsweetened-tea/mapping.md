# Mapping｜bottled-unsweetened-tea

> Jev v0.4 是模型分类倾向；M 是随后根据 Research Dossier 所做的独立证据评注。分数不是校准概率，M 也不修正分数。

## Run metadata

```yaml
entry_id: bottled-unsweetened-tea
research_ref: references/entries/bottled-unsweetened-tea/research.md
summary_ref: references/entries/bottled-unsweetened-tea/summary.md
summary_sha256: fbcafb68fd65cfbf7f7f2a5f080bc0dad7064feda829ea4d5933f86107a0fa9a
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-24T08:13:01.048258+00:00
workflow_run_id: 35973926000
workflow_artifact_id: 10797147988
native_result_ref: qa/jev-tea-batch/raw/bottled-unsweetened-tea.json
```

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.59 | M-IV |
| 凉 | 0.14 | M-0 |
| 平 | 0.27 | M-0 |
| 温 | 0.00 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**寒**（Choice confidence 0.49）。《本草纲目》茶条“茶苦而寒”仅作茶母本类推；现代瓶装茶的茶种、提取和产品配方有差异。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.06 | M-0 | 没有足够可追溯的本草映射依据。 |
| 苦 | 0.65 | M-IV | 无糖茶可呈苦涩，受茶种与浓度影响；不等于全类固定体验。 |
| 甘 | 0.07 | M-0 | 没有足够可追溯的本草映射依据。 |
| 辛 | 0.08 | M-0 | 没有足够可追溯的本草映射依据。 |
| 咸 | 0.04 | M-0 | 没有足够可追溯的本草映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.07 | 阳- | 0.90 | 0.06 | 0.01 | 0.92 | 0.01 | M-0 |
| 肝 | 0.10 | 阳- | 0.81 | 0.13 | 0.01 | 0.86 | 0.00 | M-0 |
| 脾 | 0.08 | 阴- | 0.44 | 0.59 | 0.01 | 0.35 | 0.05 | M-0 |
| 肺 | 0.14 | 阳- | 0.82 | 0.10 | 0.02 | 0.87 | 0.01 | M-0 |
| 肾 | 0.07 | 阳- | 0.43 | 0.38 | 0.04 | 0.57 | 0.01 | M-0 |

最高归经 Noul 为 0.14；所有原生归经和方向结果均保留。五脏方向 Choice 是 Jev 对各经的原生回答，不代表已确认归经；本条无直接证候或传统归经桥梁，因此 M-0。项目的 0.5 只作为读者层展示线，不作为隐藏 Jev 原始输出或提升 M 的门槛。

## M 注释与写作交接

- 四气：《本草纲目》茶条“茶苦而寒”仅作茶母本类推；现代瓶装茶的茶种、提取和产品配方有差异。
- 五味：M-IV 仅在有明确配方/感官描述时表示感官类推，不表示传统功效；其他味 M-0。
- 归经与方向：全部 M-0；模型倾向分数和方向分布保留，但不把低分强制 Choice 转成正文归经。
- 反证与替代解释：配方、加工、糖/乳/植物饮、茶种、粉量、人群与研究终点差异见 research.md、summary.md。
- 正文最大表述强度：只谈具体标签、实际配方与直接对瓶饮用后的实验室筛查；不把无糖等同于无咖啡因。
- 原生 JSON 未添加 M、未改写分数；全部 API 原始字段与 usage 见 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 寒（0.59） | 平(偏凉) |
| 五味 | 苦 0.65、辛 0.08 | 苦 |
| 主归经与方向 | 肺 0.14（阳-） | 心（阳-(轻度)） |

- 一致性判定：重大纠偏
- 失真类型：四气/关键词异常
- 复评依据：预包装无糖茶涵盖绿/红/乌龙多种茶类；Jev将其单独判为全库唯一“寒(0.59)”且归肺0.14(阳-)，与同类冷泡茶(平)严重自相矛盾。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
