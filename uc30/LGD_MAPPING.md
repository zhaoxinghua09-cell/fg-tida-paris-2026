# LGD 三律 → UC30 记录 schema（设计依据，不外发版本）

> 用途：说明"为什么这 12 个检查是这 12 个"，以及每条检查对应哪条监管条款。
> **ITU 对外件里不出现 "LGD" 品牌词**（见 `ITU_REDLINES.md` 第 7 条）；对外只用中性表述：registration / evidence / gating。

## 一、三律与检查的对应

| LGD 三律 | 含义 | UC30 里的落地 | 检查 |
|---|---|---|---|
| **有籍**（Registered） | 谁在账上：主体、角色、名册根 | `registry.members` + `registry_root`；每个产出者必须在册 | `registry_root`、`grantee_enrolled`、`producer_enrolled` |
| **有证**（Evidenced） | 每件事留下可核记录：主张、来源、版本、时序 | 每条证据有 `claim`+`source`、`state_version`、入批哈希、时序 | `claim`、`state_version`、`inclusion`、`order`、`duplicate_item` |
| **有门禁**（Gated） | 权限边界：范围、时效、授权引用 | `grant.scope`、`grant.expires_at`、`authority_ref` | `scope_present`、`scope_covers_act`、`grant_current`、`authority_ref` |

剩下的两条（`inclusion` 的哈希比对、`authority_ref` 的引用一致性）横跨"有证/有门禁"，单独列出以免归错。

## 二、12 个器械夹具落在哪一律

| 夹具 | 主违反 | 三律 |
|---|---|---|
| `fx_md_class1_dressing` | — | 三律齐（正例） |
| `fx_md_batch_release`、`fx_md_change_impact`、`fx_md_pms_report` | — | 三律齐（正例） |
| `fx_md_sterilization_subcontractor`、`fx_md_ivd_glucose_supplier` | 产出者不在册 | **有籍** |
| `fx_md_udi_without_claim` | 有数据无主张 | **有证** |
| `fx_md_audit_trail_order` | 时序倒置 | **有证** |
| `fx_md_samd_dcr_duplicate` | 同一 item 两个修订 | **有证** |
| `fx_md_class3_pacemaker_vigilance` | 未写在行 SOP 版本 | **有证** |
| `fx_md_ifu_revision_scope` | 核验超出授权范围 | **有门禁** |
| `fx_md_expired_grant` | 授权过期后才回答 | **有门禁** |

## 三、条款对应（公开来源）

| 检查 | 监管锚点 | 来源 |
|---|---|---|
| `scope_covers_act` / `grant_current` | 21 CFR 820.100（CAPA 范围与有效性）；MDR 第 83 条（PMS） | eCFR §820.100；MDR Art.83 |
| `duplicate_item`（变更=新记录） | 21 CFR 820.30(i) 设计变更控制；820.30(j) DHF | FDA PMA Quality System 页 |
| `producer_enrolled` | 21 CFR 820.50 供应商控制 | eCFR §820.50 |
| `state_version` | 21 CFR 820.35 记录控制；MDR 第 87 条警戒（时限与版本） | eCFR；MDR Art.87 |
| `claim` + `source` | 820.100(a)(1)（分析来源）；MDR Annex IX（技术文档可读性） | eCFR；MDR Annex IX |
| CAPA 根因区分（系统设计 vs 培训） | FDA 警告信 Beta Bionics（2026-01-28） | fda.gov 警告信 717927 |
| 返工未记录 | FDA 警告信 Peter Schiff Enterprises（2026-08-26） | fda.gov 警告信 727888 |
| CAPA 根因误判（设计转移） | FDA 警告信 Olympus（2026-10-07） | fda.gov 警告信 729208 |

> 这些只是**场景参照**：用来说明"现场确实会问这类问题"，不构成对任何公司或产品的评价，也不代表监管认定。

## 四、怎么在 ITU 材料里体现理论优势（不触红线）

| 做法 | 可以说 | 不可以说 |
|---|---|---|
| 结构上 | "记录分三层：谁在册、有无证据、门禁是否成立" | "这是 LGD 理论" |
| 证据上 | "每条检查对应一条条款，逐条可核" | "我们的理论已被采纳" |
| 差异上 | "我们补了 per-check 的 not-evaluated" | "别人没有 / 唯一 / 首创" |
| 署名上 | "individual expert, no organisation represented" | "代表某机构/社区" |

## 五、结论

三律不是包装，是**检查清单的来源**：12 个检查不是拍脑袋凑的，是"有籍/有证/有门禁"各长出 3–4 条可机判的检查。对外只讲检查，不讲品牌。
