# 医疗器械工程落地包（12 例，按分类）

> 这一册是"给人看怎么落地"的说明；可跑的件在 `fixtures/`、`check_uc30.py`、`schema/`。
> 全部合成数据：无真实器械、无客户数据、无人名机构名。

## 一、这套东西由四层组成

| 层 | 文件 | 作用 |
|---|---|---|
| 结构 | `schema/evidence_record.schema.json`（12 字段） | 一条记录该长什么样 |
| 校验 | `schema/validate_record.py` | 字段级校验；20 例通过、3 例按设计拒收 |
| 判别 | `check_uc30.py`（12 检查） | 逐字段判定，再汇总 PASS / FAIL / NOT EVALUABLE |
| 实例 | `fixtures/fx_md_*.json`（12 例，6 个分类） | 每个分类一个到五个真实形态的合成记录 |

## 二、12 例与分类的对应（工程视角）

| 分类 | 文件 | 构造上的看点 |
|---|---|---|
| I | `fx_md_class1_dressing` | 最小记录：三件证据、12 字段全成立 |
| IIa | `fx_md_batch_release` | 放行链：批次提交 → 放行决定 |
| IIa | `fx_md_sterilization_subcontractor` | **产出者不在名册** → 不可评估（不是失败） |
| IIa | `fx_md_audit_trail_order` | **时序倒置**：决定晚于提交 |
| IIb | `fx_md_change_impact` | 变更影响评估作为受管记录 |
| IIb | `fx_md_pms_report` | 上市后监督报告（MDR 83） |
| IIb | `fx_md_ifu_revision_scope` | **越权**：授权范围缺一项 |
| IIb | `fx_md_expired_grant` | **授权过期**：记录完整但不可依赖 |
| IIb | `fx_md_udi_without_claim` | **无主张**：有数据无来源 |
| III | `fx_md_class3_pacemaker_vigilance` | **缺程序版本**：警戒报告未写在行 SOP |
| IVD | `fx_md_ivd_glucose_supplier` | 外部实验室不在名册 |
| SaMD | `fx_md_samd_dcr_duplicate` | **变更=新记录**：两个修订共用 item id |

## 三、怎么跑（三条，任选）

```bash
python uc30/check_uc30.py --self-test          # 23/23
python uc30/check_uc30.py --fields             # 逐例 × 12 字段矩阵
python uc30/check_uc30.py --metric             # 决定率 23/23 + 11 个理由码
```

单例：

```bash
python uc30/check_uc30.py uc30/fixtures/fx_md_sterilization_subcontractor.json
```

## 四、怎么加自己的用例（工程流程）

1. 复制任一 `fx_md_*.json`，改 `case`、`device_class`、`device_context`、`items`；
2. 证据的 `artifact_sha256` 与 `batch.leaves` 必须一致（脚本会比对）；
3. 成员名册改动后必须重算 `registry_root`（`build_fixtures.py` 里有算法）；
4. 在 `fixtures/EXPECTED.json` 加一行预期（verdict + reason）；
5. 跑 `--self-test`；预期不符时，先怀疑预期，再怀疑判别器。

## 五、这套实例证明了什么、没证明什么

**证明**：同一个判别器，对 12 种器械分类、4 种典型失效形态（越权 / 不在册 / 过期 / 时序）给出可复算的三种结果，且"不知道"不被四舍五入成通过。
**没证明**：器械安全；法规合规；真实厂商流程。所有记录是合成的，没有第三方复跑。

## 六、与 ITU 提交件的关系

`UC30` 记录 schema（FG-TIDA-WG0-056）是这 12 例的**规则来源**；12 例是它的**落地演示**。提交件里不写器械实例，避免把"演示"读成"已部署"；实例放在公开仓，供任何人复跑与质疑。
