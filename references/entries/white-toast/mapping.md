# Mapping｜white-toast

> Jev v0.4 是模型分类倾向；M 是依据 Research Dossier 作出的独立证据评注。分数不是校准概率，M 不修正分数。

## Run metadata

batch_id: 19-breads-and-breakfast-grains
entry_id: white-toast
research_ref: references/entries/white-toast/research.md
summary_ref: references/entries/white-toast/summary.md
summary_sha256: 6bfcd00a956619e6496efb17954b6652f9fc91dd74c88673d6a87e034c1ec4f3
reasoning_version: jev-tcm-reasoning-v0.4
five_shot_version: jev-tcm-pilot-fixtures-v0.4
requested_model: jev-latest
actual_model: jev-1.13.0
repeat_count: 1
run_timestamp_utc: 2026-09-25T06:23:31.354021+00:00
workflow_run_id: 36102634097
workflow_artifact_id: 10849314949
native_result_ref: qa/jev-entry-batches/19-breads-and-breakfast-grains/raw/white-toast.json

## 四气

| 候选 | 原生 probability | M |
|---|---:|---|
| 寒 | 0.00 | M-0 |
| 凉 | 0.00 | M-0 |
| 平 | 0.97 | M-0 |
| 温 | 0.03 | M-0 |
| 热 | 0.00 | M-0 |

Jev Choice：**平**（Choice confidence 0.96）。模型分类倾向不替代本条传统直接证据。

## 五味

| 候选 | 原生 Noul | M | 注释 |
|---|---:|---|---|
| 酸 | 0.05 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 苦 | 0.04 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 甘 | 0.37 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 辛 | 0.06 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |
| 咸 | 0.07 | M-0 | 本轮未建立稳定、可追溯的感官映射依据。 |

## 五脏归经与各经主方向

| 经 | Noul | 主方向 Choice | Choice confidence | 阴- | 阴+ | 阳- | 阳+ | M |
|---|---:|---|---:|---:|---:|---:|---:|---|
| 心 | 0.04 | 阳+ | 0.41 | 0.22 | 0.03 | 0.19 | 0.56 | M-0 |
| 肝 | 0.04 | 阴- | 0.23 | 0.43 | 0.02 | 0.26 | 0.29 | M-0 |
| 脾 | 0.20 | 阳+ | 0.72 | 0.18 | 0.02 | 0.01 | 0.79 | M-0 |
| 肺 | 0.06 | 阳+ | 0.21 | 0.40 | 0.12 | 0.07 | 0.41 | M-0 |
| 肾 | 0.04 | 阴- | 0.29 | 0.47 | 0.06 | 0.10 | 0.37 | M-0 |

所有方向概率与 Choice 均保留；展示线不隐藏原始结果或提高 M。方向 Choice 不表示已确证归经。

## M 注释与写作交接

- 四气：M-0；模型 Choice 不是已确证传统属性。
- 五味：只将 dossier 中有感官描述支持的条目标为 M-IV，不写成功效。
- 五脏归经及方向：M-0；未建立可核验的直接桥梁。
- 证据距离：白面包烘烤与短时血糖反应的证据来自一项小样本试验（E-C）；研究没有评估长期疾病结局。
- 原生 JSON 未添加 M、未改写分数；完整 answers 与 usage 保留在 native_result_ref。

## 人工复评与纠偏（v1）

| 维度 | Jev v0.4 原生 | 人工复评（v1） |
| --- | --- | --- |
| 四气 | 平（0.97） | 平 |
| 五味 | 甘 0.37 | 甘 |
| 主归经与方向 | 脾 0.20（阳+） | 脾（阳+（基础供能主食/精制升糖）） |

- 一致性判定：一致
- 失真类型：无
- 复评依据：精制小麦主食，核心作用为快速碳水供能、易消化，但膳食纤维低、升糖较快；Jev判平、甘、脾0.20(阳+)符合主食养胃供能定位，需注明精制主食边界。
- 说明：本节为基于冻结 `summary.md` 与项目药性推理规则的人工复评记录；上方 Jev v0.4 原生分数、raw JSON 与 M 等级均保持原样未改动。
