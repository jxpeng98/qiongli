# Skills 指南

> 本页由 `python3 scripts/generate_skill_docs.py` 根据 `content/skills/registry.yaml` 生成。
> 需要修改时，请更新注册信息或生成器，再重新生成本页。

在 Host 中描述研究任务，或选择列表中可见的 Qiongli Skill 即可开始。
Codex 可以使用 `$qiongli` 或 `$qiongli-paper-read` 等快捷入口。
共享指导帮助模型选择相关工作，不要求执行每个阶段。
任务 ID 用来标识研究活动，不是原生 CLI 命令。

先选最接近交付物的研究场景。比如，选量表和定义变量都用“研究设计与预注册”。
按需打开 `references/methods/variables.md` 中的一个小节。选量表读 C1，定义字段读 C3，整理数据字典读 Codebook。
正式任务保留各自的交付要求，局部问题可以直接回答。

## 20 个研究场景

| 主卡 | 研究场景 | 适用需求 |
|---|---|---|
| `question-refiner` | 选题与理论框架 | 厘清选题、研究问题、理论、假设与贡献，界定证据边界。 |
| `academic-searcher` | 文献检索与筛选 | 设计检索式、追溯引文、筛选文献或核对检索覆盖。 |
| `paper-extractor` | 论文精读与比较 | 读一篇原文、提取证据，或比较多篇论文。 |
| `citation-formatter` | 引文与文献库管理 | 核实文献身份、整理引用，或与文献管理器交换记录。 |
| `study-designer` | 研究设计与预注册 | 选择研究设计和测量、定义变量、规划分析与数据管理或起草预注册。 |
| `ethics-irb-helper` | 伦理、隐私与数据使用 | 准备伦理材料、评估数据共享风险或起草有依据的声明。 |
| `evidence-synthesizer` | 证据综合与荟萃分析 | 评估偏倚，综合定性证据，或计算和合并效应量。 |
| `manuscript-architect` | 开题与论文写作 | 准备开题报告、写章节、解释结果、设计图表或整理摘要。 |
| `reporting-checker` | 报告规范与一致性检查 | 按研究类型核对报告要求、流程计数和全文一致性。 |
| `submission-packager` | 选刊与投稿准备 | 比较期刊、适配目标刊物、准备投稿材料或核实作者贡献。 |
| `peer-review-simulation` | 同行评议与返修 | 模拟审稿、定位关键问题、回复真实意见或核查返修信。 |
| `code-builder` | 数据处理与统计分析 | 准备数据、编写或执行分析代码并检查统计假设。 |
| `reproducibility-auditor` | 代码审查与复现交付 | 审核代码、核对复现结果或准备可共享的材料。 |
| `presentation-planner` | 学术报告与答辩演示 | 规划报告、设计幻灯片，或按需生成 Slidev 或 Beamer 演示。 |
| `final-proofreader` | 学术润色与引文核对 | 诊断表达、润色段落、比对引文或校对终稿。 |
| `coursework-architect` | 课程作业与评分要求 | 解读作业要求、对照评分标准规划或修改作业。 |
| `dissertation-planner` | 学位论文与导师反馈 | 规划学位论文、处理导师反馈、检查章节或准备答辩。 |
| `academic-context-maintainer` | 研究进度与交接 | 恢复研究进度、记录决策、交接或总结阶段成果。 |
| `model-collaborator` | 独立复核与协作 | 研究任务需要独立复核、委派或跨平台协作时使用。 |
| `self-critique` | 证据核查与自审 | 核查论断、复查具体修改或完成必要的自审。 |

::: details 兼容旧名称 (62)

| 旧名称 | 当前主卡 | 对应内容 |
|---|---|---|
| `contribution-crafter` | `question-refiner` | 贡献提炼 |
| `hypothesis-generator` | `question-refiner` | 假设生成 |
| `theory-mapper` | `question-refiner` | 理论映射 |
| `gap-analyzer` | `question-refiner` | 研究空白分析 |
| `venue-analyzer` | `submission-packager` | 期刊匹配分析 |
| `paper-screener` | `academic-searcher` | 文献筛选 |
| `citation-snowballer` | `academic-searcher` | 引文滚雪球 |
| `fulltext-fetcher` | `paper-extractor` | 全文获取 |
| `concept-extractor` | `academic-searcher` | 检索概念提取 |
| `literature-mapper` | `paper-extractor` | 文献地图 |
| `reference-manager-bridge` | `citation-formatter` | 文献管理器桥接 |
| `rival-hypothesis-designer` | `study-designer` | 竞争解释设计 |
| `robustness-planner` | `study-designer` | 稳健性规划 |
| `dataset-finder` | `study-designer` | 数据集搜寻 |
| `variable-constructor` | `study-designer` | 变量构造 |
| `data-dictionary-builder` | `study-designer` | 数据字典构建 |
| `data-management-plan` | `study-designer` | 数据管理计划 |
| `prereg-writer` | `study-designer` | 预注册撰写 |
| `variable-operationalizer` | `study-designer` | 变量操作化 |
| `statement-generator` | `ethics-irb-helper` | 声明生成 |
| `deidentification-planner` | `ethics-irb-helper` | 去标识化规划 |
| `effect-size-calculator` | `evidence-synthesizer` | 效应量计算 |
| `quality-assessor` | `evidence-synthesizer` | 质量评估 |
| `publication-bias-checker` | `evidence-synthesizer` | 发表偏倚检查 |
| `qualitative-coding` | `evidence-synthesizer` | 定性数据编码 |
| `proposal-writer` | `manuscript-architect` | 开题报告撰写 |
| `analysis-interpreter` | `manuscript-architect` | 结果分析解释 |
| `effect-size-interpreter` | `manuscript-architect` | 效应量解释 |
| `table-generator` | `manuscript-architect` | 论文表格生成 |
| `figure-specifier` | `manuscript-architect` | 图形规范定义 |
| `meta-optimizer` | `manuscript-architect` | 题摘关键词优化 |
| `discussion-writer` | `manuscript-architect` | 讨论部分起草 |
| `prisma-checker` | `reporting-checker` | PRISMA检查 |
| `tone-normalizer` | `final-proofreader` | 学术语气归一 |
| `rebuttal-assistant` | `peer-review-simulation` | 审稿回复助手 |
| `fatal-flaw-detector` | `peer-review-simulation` | 致命缺陷检测 |
| `journal-fit-recommender` | `submission-packager` | 期刊匹配推荐 |
| `reviewer-empathy-checker` | `peer-review-simulation` | 审稿沟通校准 |
| `credit-taxonomy-helper` | `submission-packager` | CRediT贡献声明 |
| `limitation-auditor` | `peer-review-simulation` | 研究局限审计 |
| `data-cleaning-planner` | `code-builder` | 数据清洗规划 |
| `data-merge-planner` | `code-builder` | 数据合并规划 |
| `code-specification` | `code-builder` | 代码规范定义 |
| `code-planning` | `code-builder` | 代码执行规划 |
| `code-execution` | `code-builder` | 代码执行 |
| `code-review` | `reproducibility-auditor` | 学术代码审查 |
| `release-packager` | `reproducibility-auditor` | 发布打包 |
| `stats-engine` | `code-builder` | 统计引擎 |
| `slide-architect` | `presentation-planner` | 幻灯片架构 |
| `slidev-scholarly-builder` | `presentation-planner` | Slidev 学术构建 |
| `beamer-builder` | `presentation-planner` | Beamer 构建 |
| `ai-fingerprint-scanner` | `final-proofreader` | AI指纹扫描 |
| `human-voice-rewriter` | `final-proofreader` | 学术表达润色 |
| `similarity-checker` | `final-proofreader` | 相似度检查 |
| `assignment-brief-analyzer` | `coursework-architect` | 作业说明解析 |
| `rubric-mapper` | `coursework-architect` | 评分标准映射 |
| `coursework-reviser` | `coursework-architect` | 课程作业修改 |
| `chapter-architect` | `dissertation-planner` | 论文章节架构 |
| `supervisor-feedback-integrator` | `dissertation-planner` | 导师反馈整合 |
| `dissertation-readiness-checker` | `dissertation-planner` | 毕业论文准备度检查 |
| `metadata-enricher` | `citation-formatter` | 元数据补全 |
| `boundary-interviewer` | `question-refiner` | 学术边界追问器 |

:::

## 学科指导

在请求中说明学科、方法和协议，Host 可以读取相关的随包档案。
1.x 的 `--domain` 开关不是原生 2.x CLI 选项。
档案提供研究指导，不能代替证据或现行期刊政策。

随包的 `references/discipline-guidance.md` 按需选择七组指南：经金会、管理与社会政策、
教育心理、医药健康、计算机工程、环境地理、人文语言法学。各组整理常见研究问题、
方法、证据和交付检查，并与 A–M 阶段衔接；只有相关内容会被加载。
这些指南扩充参考内容，不增加运行时学科 ID 或 Host 技能入口。

当前包含的档案：

- `accounting`
- `biomedical`
- `business-management`
- `cs-ai`
- `ecology-environmental`
- `economics`
- `education`
- `epidemiology`
- `finance`
- `geoeconomics`
- `political-economy`
- `political-science`
- `psychology`

## 继续阅读

查看[任务示例](/zh/guide/task-recipes)、[CLI 指南](/zh/guide/cli-2x)，
或[协作指南](/zh/advanced/agent-skill-collaboration)。
修改框架时，请先读[扩展 Qiongli](/zh/advanced/extend-qiongli)。
