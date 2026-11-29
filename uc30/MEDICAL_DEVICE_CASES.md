# 医疗器械测试实例（按器械分类组织，12 例）

> 分类口径：EU MDR 风险等级（I / IIa / IIb / III）＋ IVD ＋ SaMD。美国侧对应 Class I/II/III 与 21 CFR 820 的适用条款。
> 全部合成数据：无真实器械、无客户数据、无人名机构名。合计 **23 例**（11 通用 + 12 器械）。

## Class I —— 低风险

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_class1_dressing` | 非无菌创口敷料，批次放行的三段记录齐全 | **PASS** | 低风险器械也走同一套记录；"三态"不是只会报错 |

## Class IIa —— 中低风险

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_batch_release` | 无菌注射器 L-2026-014 批次放行 | **PASS** | 灭菌/放行链在记录里闭环 |
| `fx_md_sterilization_subcontractor` | 灭菌记录由不在名册的分包方生成 | **NOT EVALUABLE** / `PRODUCER_NOT_ENROLLED` | 主体不在册 ⇒ 不知道，不是不合格 |
| `fx_md_audit_trail_order` | 放行决定晚于批次提交 | **FAIL** / `ORDER` | 时序倒置是硬错，不是"补一句说明" |

## Class IIb —— 中高风险

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_change_impact` | 输液泵 IP-400，软件 v4.2→v4.3 变更影响评估 | **PASS** | 变更影响评估可作为一条受管记录 |
| `fx_md_pms_report` | 输液泵 IP-400，2026-H1 上市后监督（MDR 第 83 条） | **PASS** | PMS 报告同样落在记录上 |
| `fx_md_ifu_revision_scope` | IFU v4.3，核验由超出授权范围的 agent 完成 | **FAIL** / `SCOPE_NOT_COVERING` | 越权是最常见的真实越界形态 |
| `fx_md_expired_grant` | 审计问题在授权到期后才回答 | **NOT EVALUABLE** / `AUTHORITY_NOT_CURRENT` | 记录完整但授权失效 ⇒ 不知道 |
| `fx_md_udi_without_claim` | UDI-DI 条目无书面主张与来源 | **FAIL** / `CLAIM_UNMAPPED` | 有数据无主张，等于没有依据 |

## Class III —— 高风险

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_class3_pacemaker_vigilance` | 植入式起搏器严重事件报告，未写明在行的警戒 SOP 版本 | **FAIL** / `STATE_VERSION_MISSING` | 高风险场景里，"当时的程序版本"是必填 |

## IVD —— 体外诊断

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_ivd_glucose_supplier` | 血糖试纸批次的供应商性能复核由外部实验室（不在册）出具 | **NOT EVALUABLE** / `PRODUCER_NOT_ENROLLED` | 供应商/外部实验室是同一类"主体不在册"问题 |

## SaMD —— 软件作为医疗器械

| 夹具 | 场景 | 判定 | 证明什么 |
|---|---|---|---|
| `fx_md_samd_dcr_duplicate` | 诊断 AI 的设计变更记录，两个修订共用同一个 item id | **FAIL** / `DUPLICATE_ITEM` | 变更是一个**新记录**，不是原地改（820.30(i)） |

## 分类覆盖表

| 分类 | 用例数 | PASS | FAIL | NOT EVALUABLE |
|---|---|---|---|---|
| I | 1 | 1 | 0 | 0 |
| IIa | 3 | 1 | 1 | 1 |
| IIb | 5 | 2 | 2 | 1 |
| III | 1 | 0 | 1 | 0 |
| IVD | 1 | 0 | 0 | 1 |
| SaMD | 1 | 0 | 1 | 0 |
| **合计** | **12** | **4** | **5** | **3** |

## 怎么跑

```bash
python uc30/check_uc30.py --self-test     # 23/23
python uc30/check_uc30.py --fields        # 逐例 × 12 字段矩阵
python uc30/check_uc30.py --metric        # 决定率与理由码直方图
```

## 依据（公开来源，仅作场景参照，不代表监管认定）

- CAPA 根因区分（系统设计 vs 用户培训）：FDA 警告信 Beta Bionics（2026-01-28）——见 `LGD_MAPPING.md` 的引用表
- 再处理/返工未记录：FDA 警告信 Peter Schiff Enterprises（2026-08-26）
- CAPA 根因误判（设计转移）：FDA 警告信 Olympus（2026-10-07）
- 变更控制：21 CFR 820.30(i)；CAPA：820.100；供应商：820.50
- 警戒时限：MDR 第 87 条（2 / 10 / 15 天）

## 边界

- 不校验签名、不连网、不读生产数据。
- 判的是"记录能否支撑依赖"，不是"器械是否安全"。
- 12 例均为合成；**没有独立第三方跑过**（G5 仍为 0）。
