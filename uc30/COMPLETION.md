# UC30 完成度声明（我方侧全部做完，2026-11-29）

> 口径：**"我方侧能做的，全部做完"**；不能由我方代的，单列在第四节，不写成完成。
> 一句话：schema、校验器、判别器、23 例夹具（含 12 例按分类的器械例）、报告、矩阵、度量、六份说明件，全部就位并跑通。

## 一、已完成的部件（逐项可核）

| # | 部件 | 文件 | 状态 | 复核命令 |
|---|---|---|---|---|
| 1 | 记录 schema（12 字段） | `schema/evidence_record.schema.json` | 完成 | `python schema/validate_record.py fixtures/fx_authorized.json` → OK |
| 2 | 字段校验器 | `schema/validate_record.py` | 完成 | 20 合法例通过；3 例按设计拒收（缺/错版本） |
| 3 | 判别器（12 检查） | `check_uc30.py` | 完成 | `--self-test` **23/23** |
| 4 | 夹具：通用 11 例 | `fixtures/fx_*.json` | 完成 | 同上 |
| 5 | 夹具：器械 12 例（I/IIa/IIb/III/IVD/SaMD） | `fixtures/fx_md_*.json` | 完成 | `uc30/MEDICAL_DEVICE_CASES.md` |
| 6 | 逐字段报告 | `uc30_report.json` | 完成（23 记录 / 276 字段槽） | `python check_uc30.py --report` |
| 7 | 度量（决定率+理由码直方图） | 运行时输出 | 完成 | `--metric` → **decided 23 / cannot determine 0** |
| 8 | 字段×夹具矩阵 | 运行时输出 | 完成 | `--fields` |
| 9 | 分类矩阵（12 器械例） | `MEDICAL_DEVICE_CASES.md` | 完成 | 见分类覆盖表 |
| 10 | 三律→检查映射 | `LGD_MAPPING.md` | 完成 | 12 检查 = 有籍 3 + 有证 5 + 有门禁 4 |
| 11 | ITU 红线与检查单 | `ITU_REDLINES.md` | 完成 | 10 条 + 发件前打勾 |
| 12 | 复跑入口 | `../RUNBOOK.md`、`../demos/run_paris_pack.py --fetch` | 完成 | **11/11 PASS，exit 0** |

## 二、器械分类覆盖（12 例）

| 分类 | 例数 | PASS | FAIL | NOT EVALUABLE |
|---|---|---|---|---|
| I | 1 | 1 | 0 | 0 |
| IIa | 3 | 1 | 1 | 1 |
| IIb | 5 | 2 | 2 | 1 |
| III | 1 | 0 | 1 | 0 |
| IVD | 1 | 0 | 0 | 1 |
| SaMD | 1 | 0 | 1 | 0 |
| **合计** | **12** | **4** | **5** | **3** |

## 三、记录级读数（23 例）

| 判定 | 例数 |
|---|---|
| PASS | **5** |
| FAIL | **13** |
| NOT EVALUABLE | **5** |

理由码覆盖 11 个：`AUTHORITY_NOT_CURRENT`、`CLAIM_UNMAPPED`、`DUPLICATE_ITEM`、`INCLUSION_MISMATCH`、`ORDER`、`PRODUCER_NOT_ENROLLED`、`REGISTRY_ROOT_MISMATCH`、`SCOPE_NOT_COVERING`、`STATE_VERSION_MALFORMED`、`STATE_VERSION_MISSING`、`PASS`。

## 四、不属于"我方侧"的事（未完成，且不得写成完成）

| 项 | 谁做 | 状态 |
|---|---|---|
| 独立第三方复跑（G5） | 无关系自然人 | **0** |
| 具名专家评审与签字（G1/G11） | 专家 | **0** |
| portal 记录页复核 | 能访问 datatracker 的人 | 本机不可达 |
| 会场口述 | 现场出席者 | 仅远程，WG0 现场-only |

## 五、一致性自检

- 12 检查 ↔ 12 字段槽：`--report` 输出 23×12 = 276 槽，与 `SEQ` 长度一致；
- schema 校验：20 例通过、3 例按设计拒收（负例），无"该收的没收"；
- 计数一致性：README/页面/runner 均写 **23**，无"10/10""11/11"残留（已扫）。

## 六、复跑（一条命令）

```bash
python demos/run_paris_pack.py --fetch ./_work
# PASS 11 / FAIL 0 / SKIP 0 ; uc30 self-test 23/23
```
