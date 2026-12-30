# 使用 Agent Skills

使用 Qiongli 2 时，先按[安装指南](cli-2x.md#install-and-upgrade-bundled-content)
更新并注册 Plugin，再新开 Host 会话检查实际工具。

## 直接提出研究请求

你可以说“阅读这篇论文，列出主要发现和证据局限”“把这些来源整理成文献综述”，
或“总结已经完成的阶段，保留来源和变化”。窄任务只读取相关指导，不会因为项目存在
就启动全部研究阶段。稿件润色沿用 J2，保留数字、引用、术语和因果限制。

研究设计指导随方法和已批准协议而定，不统一规定文献、竞争解释或稳健性检验的数量。提出请求时，说明需要作出的决定、现有材料，以及
必须保留的要求即可。正式交付仍需相应证据和检查；预注册草稿也不等于已经注册。
仍在使用旧版时，请先更新 CLI，再刷新 Plugin。

## 三个研究入口

Codex 和 DeepSeek Harness（DSH）默认让模型从三个研究入口中选择。你可以直接描述任务，也可以在 Codex 里使用下表中的名称。

| 入口 | 用途 | 示例 |
|---|---|---|
| `$qiongli` | 按学术原则完成具体任务 | “帮我改讨论段，避免夸大因果关系。” |
| `$qiongli-paper` | 明确研究贡献和阶段完成标准 | “六月前要拿到什么证据，才算能回答这个问题？” |
| `$qiongli-paper-read` | 阅读论文，对照原文核验主张 | “表 2 能支持我在摘要里写的效应量吗？” |

其余 18 个快捷入口仍可在菜单中手动调用，例如 `$qiongli-lit-review` 和
`$qiongli-stage-close`。主入口按需调用这些工作流和 [20 个研究场景](/zh/reference/skills)。
每张主卡只在需要时指向具体方法。完整包保留全部 82 个名称。
Claude 继续通过主入口使用同一套说明。`no-qiongli` 单独处理“仅回复”请求。

### 按交付物选工作流

`SKILL.md` 将 20 个工作流按 8 类需求归组。选定一个交付物后，只读相关指南或表单小节。
表内的快捷方式可单独调用，不需要依次执行。

| 当前需要 | 手动快捷方式（省略 `$qiongli-` 前缀） |
|---|---|
| 定目标、建理论、找缺口 | `paper`、`build-framework`、`find-gap` |
| 精读、检索与证据综合 | `paper-read`、`lit-review`、`synthesize` |
| 研究设计与伦理 | `study-design`、`ethics-check` |
| 分析代码与复现 | `code-build` |
| 写作、校订与演示 | `academic-write`、`paper-write`、`proofread`、`academic-present` |
| 报告检查、投稿与返修 | `compliance-check`、`submission-prep`、`rebuttal` |
| 课程作业与学位论文 | `coursework`、`dissertation` |
| 全程规划与阶段收尾 | `paper-lifecycle`、`stage-close` |

例如，已有提取表、只想判断研究能否合并时，直接用 `$qiongli-synthesize`。
手里只有一段摘要、只想核对原文主张时，用 `$qiongli-paper-read`。两者都不必重启系统综述。

### 正式任务按交付物选择

`references/task-routes.md` 把 76 个兼容编号归为 30 项研究任务。说清想得到什么就可以，已有项目仍可沿用原编号。每次只处理选中的交付物，按 `references/workflow-contract.md` 的对应编号核对产物，各自的前置条件和质量检查继续生效。

### 草稿保存哪些文件

直接问答或修改一段文字可以留在对话里。点名要某份文件时只交付该文件和必要的证据。
保存一项研究成果时，先按下表选择。已有独立文件继续原位维护，保留原文、编号和历史。
单独提交、协议、工具或机构有要求时，按要求拆分。正式验收仍检查完整任务及其前置条件。

| 研究场景 | 日常交付 | 另存的条件 |
|---|---|---|
| 精读与文献导出（B2、B5） | 论文笔记或 BibTeX | 有检索尝试或文献库变更就更新相应记录。比较多篇加矩阵，简报加摘要，交换格式按需选 RIS 或 JSON。 |
| 研究设计（C1、C3、C3_5、C4） | 把诊断和威胁矩阵放入研究设计，变量定义放入分析计划 | 稳健性计划沿用威胁编号。选择数据时保留权限边界，涉及治理、伦理或资助要求时另交管理计划。 |
| 证据综合（E5） | 综合报告 | 做定性编码时再生成数据字典和主题编码手册。 |
| 写作与图表（F3、F5） | 正文含讨论、结果和效应解释。图表共用清单。 | 讨论结构单独审阅时再交提纲，实际生成图或表时再建对应目录。 |
| 投稿与审查（H1、H4、H5、J3） | 投稿先列清单。缺陷、局限和对策写在同一份评审中。来源重合与引文风险合并核对。 | 按目标期刊或作者要求准备附件与声明。选刊建议需要机器读取时再导出 JSON。 |
| 数据和代码（I3、I7） | 保留清洗、运行证据和复现说明 | 合并数据时加合并计划。性能分析、容器和独立文档按实际工作生成。 |
| 课程与论文（L2、L4、M4） | 评分表含学习成果，证据计划含引用安排，导师反馈按意见编号记录修改计划 | 按课程、导师或学校的独立交付要求拆分。 |

全部 118 个路径按多个任务共用时的优先级统计，81 个保留独立路径，12 个可并入正文或表格，25 个按条件生成。
单个任务的结果取决于选中的任务和材料。例如 B2 只读一篇现成论文时可以只保存笔记，B1 系统综述仍保留完整审计记录。
详见 `references/academic-output-rubric.md` 的 **Choose saved outputs**。可用[仓库脚本预览](../reference/cli.md#draft-output-plan)。

### 哪些产物可以共用

136 条产物要求对应 118 个项目路径，其中 13 个由多个任务共用。下面列出所有共享路径，均相对于 `RESEARCH/[topic]/`。只更新本次选中的内容，保留已有版本、编号和作者原文。

| 任务编号 | 共享路径 | 如何复用 |
|---|---|---|
| B1、B3 | `search_results.csv`、`dedup_log.csv`、`snowball_log.md` | 追溯引文时把新发现和去重依据追加到原记录。 |
| B1、B2 | `notes/`、`retrieval_manifest.csv` | 用记录编号关联笔记和全文。每次新的获取尝试都要留痕，包括失败。 |
| B1、B2、B5 | `bibliography.bib` | 核对文献身份，沿用同一引用键。 |
| B1、E5 | `synthesis.md` | 用已提取的证据更新综合结论，标明适用范围。 |
| C1、C3_5 | `design/method-diagnostic-report.md`、`design/validity-threat-matrix.md` | 沿用威胁编号，按 C3 的分析方案更新受影响的行。稳健性计划单独保存，结果另行核实。 |
| B4、D2、F2、F3 | `manuscript/manuscript.md` | 相关研究、伦理声明和其他章节写入同版稿件，F3 整合全文。 |
| F4、G3 | `manuscript/claims_evidence_map.md` | F4 建立映射和台账，G3 按主张编号核对全文。缺映射时保留待核状态。 |
| I1、I2、I3、I7 | `analysis/` | 共用目录，各自核对脚本、运行记录和结果。目录存在不能证明执行成功。 |
| K3、K4 | `presentation/slides.bib` | 共用 K2 逐页设计和文献库，分别核验 Slidev 与 Beamer。 |

### 按需读取学科检查与表单

7 个学科精简包均可独立使用。先选一张共用主卡，再按需查阅包内 `SKILL.md` 列出的学科配置和审查卡。
旧名称只保留带有本学科检查的部分。例如，经会联合审查要核对因果识别和会计测量能否支持同一样本、同一报告期的同一主张。
借用其他学科的方法时，若包内没有相应配置，应说明这一限制，按需读取 `references/discipline-guidance.md` 的对应小节，保留项目原有学科。

例如，已有量表、只想确定变量如何编码时，读 `references/methods/variables.md`
的 C3 小节即可。需要做预注册时，直接读研究设计阶段指南的 C5 小节。

需要表单时，只读与交付物对应的小节。例如，提取效应量用 `templates/synthesis.md`
的 E2，写给审稿人的回复用 `templates/revision.md` 的 Letter。共用表单的交付物仍分开保存，
例如 `revision/response_matrix.md` 和 `revision/response_letter.md`。

| 需要的材料 | 在 `templates/` 下查找 |
|---|---|
| 作业要求、评分标准、提纲或修改计划 | `coursework.md` 中的 L 任务 |
| 论文章节、导师反馈、里程碑或答辩 | `dissertation.md` 中的 M 任务 |
| 访谈、问卷或伦理声明 | `instruments.md` 或 `ethics-irb-pack.md` |
| 研究质量、偏倚风险或 GRADE | `appraisal.md` 的 Study、Result 或 Certainty |
| 综合计划、效应量、分析结果或主题矩阵 | `synthesis.md` 中的 E1、E2、E3 或 E5 |
| 报告清单或 PRISMA 流程图 | `reporting-checklist.md` 的 G1 或 G2 |
| 方法诊断、威胁矩阵或稳健性计划 | `method-diagnostic-report.md` 中的对应小节 |
| 数据选择或管理 | `data-management-plan.md` 的 Selection 或 Management |
| 投稿文件、作者贡献与披露、返修信 | `submission-checklist.md` 的对应小节或 `revision.md` |

Desktop 核心包和学科精简包将部分模板合订在 `templates/sets/` 下。按 `skills-core.md`
的 Template index 找到模板标题和结束标记，再取需要的小节。

核对一句话是否得到原文支持时，只需读 `references/evidence-ledger-contract.md`
的 **Verify a claim**。记录证据和检查引文风险分别看 **Record support** 和
**Citation risk**。学科问题按需读 `references/discipline-guidance.md` 的对应小节。
单纯润色一段文字可以直接用 J2，不用先做整篇审查或创建项目文件。

## 工具与保存

| 使用方式 | 边界 |
|---|---|
| 独立 Skills | 使用 Host 现有工具和授权材料；不假定已经连接 MCP |
| 原生 Marketplace Plugin | 启动随包 Lite MCP，提供 15 个工具 |
| CLI 导出的本地 Plugin | 启动随包 Full MCP，提供 33 个工具；Host 和模型由用户选择 |
| CLI | `qiongli doctor`、`qiongli project` 和 `qiongli help`；不需要 Python 运行时 |

注册和缓存校验通过不等于会话工具已加载。需要的 MCP 工具缺失时，先检查连接；
可继续独立完成有材料支持的工作，但不能伪造工具调用或直接修改已登记项目来绕过审批。
项目写入沿用预览、明确授权和当前修订号校验。阶段总结保留原文件，清理由用户亲自操作。

[Graph 与研究连续性](cli-2x.md#research-graph) · [任务场景](task-recipes.md)

## 选刊、按期刊调整稿件与投稿前审稿 {#journal-fit-and-pre-submission-review}

直接说清你现在要做的判断即可：

- “我已经选定这本期刊。请核查研究论文初投稿的要求，并对这份稿件提出修改建议。”
  A5 会把适用要求与稿件位置对应起来，说明需要改什么、依据是什么。
- “请阅读这份稿件，推荐合适的期刊。”H5 先看论文的贡献、方法和证据，再比较
  接收范围、读者、费用，以及你关心的其他限制。
- “请审查这篇论文的方法和结论。”H3 提供审稿意见，H4 着重检查有依据的投稿障碍；
  两者都不会自动转入修稿或投稿。

影响判断的期刊规定会附上来源、核查日期和适用的文章类型、投稿阶段。本地期刊档案
用于寻找线索，不能替代现行规定。只有摘要或无法核查来源时，会给出暂定建议并说明
缺少什么，不会凑够固定数量、承诺录用，也不会把期刊不匹配直接说成研究有问题。

修改建议会区分表达与报告补充，以及需要重新分析、补充数据或由作者确认的事项。
简单咨询可以只在聊天里回答；正式任务继续沿用现有文档和写入确认。同一模型的多个
审稿视角仍然属于自审，不能算独立复核。处理期刊委托的保密审稿，还要遵守该刊对
AI 使用和保密的规定。
