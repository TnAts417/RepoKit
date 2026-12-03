---
name: repokit
description: Initializes a complete project structure optimized for AI-assisted development, including backend/frontend standards, database DBML and migration scripts, OpenAPI specifications, requirements documents, test cases, executable linter and quality gates (Checkstyle/ArchUnit/SpotBugs/JaCoCo with Agent-fixable diagnostics and CI), Docker Compose files, and optional agent skills. Use when starting a new project, bootstrapping AI development conventions, adding lint/quality gates, or restructuring an existing project for AI collaboration.
---

# RepoKit

## 适用场景

- 全新项目启动，需要建立适合 AI 协作的工程结构
- 已有项目需要补齐 AI 开发所需的规范、文档和脚本
- 需要为模块新增数据库、API、需求、测试等配套资产
- 需要把编码规范落地为本地与 CI 一致的 Linter / 质量门禁

## 前置判断：空项目 or 非空项目

开始前，先判断目标工程是否为空：

- **空项目**：目录中基本没有代码、配置文件或业务模块
- **非空项目**：已存在代码、模块、依赖、服务或中间件

针对不同类型，使用不同工作流。

## 空项目工作流

初始化项分为两类：

- **规范类**：先于工程结构执行，用于统一编码与协作标准。
- **工程类**：在规范确定后，按顺序初始化资产、脚本和协作入口。

开始前，先向调用者展示下表，让其选择要执行的初始化项，或快捷确认仅执行规范类初始化项：

> 快捷提问示例：  
> “是否只执行【规范类】初始化项？”

| 序号 | 初始化项 | 类型 | 用途 | 主要生成结果 |
|---|---|---|---|---|
| 1 | 后端开发规范 | 规范类 | 统一后端编码、设计、数据库与日志规则 | `docs/backend-standards/` |
| 2 | 前端开发规范 | 规范类 | 统一前端目录、API、UI 与工程规范 | `docs/frontend-standards/` |
| 3 | 数据库资产 | 工程类 | 初始化 DBML、迁移脚本或 Liquibase | `docs/database/`、`db/` |
| 4 | API 资产 | 工程类 | 初始化 OpenAPI 与契约验证 skill | `docs/openapi/`、`.agents/skills/api-contract-verify/` |
| 5 | 需求文档 | 工程类 | 初始化模块化需求目录 | `docs/requirement/` |
| 6 | 测试资产 | 工程类 | 初始化测试规范、冒烟与回归体系 | `docs/test-cases/`、`docs/e2e/`、`.agents/skills/web-*` |
| 7 | Linter 与质量门禁 | 工程类 | 将可机器判定的规范转为本地与 CI 一致的阻断检查，输出 AI 可直接修复的诊断 | `docs/linter/`、`docs/backend-standards/linter-rules.md`、构建插件配置、架构与诊断测试、CI 配置 |
| 8 | Docker 初始化 | 工程类 | 初始化开发与测试所需基础服务 | `docker-compose.yml`、`docker/` |
| 9 | 可选 skill 安装 | 工程类 | 安装流程辅助与质量保障 skill | `.agents/skills/*` |
| 10 | AI 协作入口配置 | 工程类 | 创建或合并 `AGENTS.md` 与可选 `openspec/config.yaml` | `AGENTS.md`、`openspec/config.yaml` |

确认选择后，按以下顺序逐项向用户简介，并询问是否确认或调整。每步先给出**简短说明**和**默认内容**，再让用户确认。若用户选择跳过，则记录原因。

依赖关系：步骤 7 的规则来源于步骤 1/2 的规范、覆盖率要求来源于步骤 6；若这些步骤被跳过，执行步骤 7 前须先与用户确认规则来源和覆盖率口径。步骤 7 还要求后端/前端已有可执行的构建入口（如 `pom.xml`、`package.json`），空项目若尚未建立构建工程，只生成 `docs/linter/` 规则资产并把插件接入记为待办。

### 步骤 1：后端开发规范

先询问目标后端开发语言：

- `Java`
- `Python`
- `PHP`

再按所选语言生成对应规范文档到 `docs/backend-standards/`。默认以 Java 为例：

| 文件 | 依据 |
|---|---|
| `README.md` | 后端规范总索引 |
| `java-development.md` | Java 代码、领域模型、服务实现、异常日志、测试和安全规则 |
| `api-design.md` | REST/微服务/管理端/App/开放接口设计 |
| `database-design.md` | 建表、改表、字段、索引、约束、审计字段 |
| `database-scripts.md` | DDL/DML、数据修复、初始化数据、回滚脚本 |
| `redis-naming.md` | Redis Key、缓存、分布式锁、限流、计数器、临时令牌 |
| `logging.md` | 日志格式、级别、TraceId、logback 配置 |
| `api-change-governance.md` | API 变更管理、OpenAPI 设计态维护、契约验收 |
| `database-migration-dryrun.md` | DDL/DML 脚本提交前 Docker 预演验证 |

若选择 Python 或 PHP，则将语言专项规范替换为：

- Python：`python-development.md`
- PHP：`php-development.md`

其余数据库、API、Redis、日志、迁移预演、变更治理规范保持不变。

`linter-rules.md` 不在本步生成，由步骤 7 生成；若执行步骤 7，需在 `README.md` 索引和语言专项规范（代码风格、测试章节）中追加对它的引用，并写明统一的门禁命令（Wrapper 形式）、“不得依赖机器预装构建工具”及“禁止跳过测试”的要求。

每份规范需写明**参考依据**（如当前项目实践、行业通用规范、团队约定），并支持用户调整。初始化完成后，应能向调用者列出所采用语言对应的权威规范来源；若后续发现引用 URL 不可用，应提示调用者确认或替换。

### 步骤 2：前端开发规范

先询问目标前端形态与语言：

- Web 前端：`TypeScript/JavaScript`、`HTML/CSS`
- App 前端 Android：`Kotlin`
- App 前端 iOS：`Swift`

再按所选形态生成规范文档到 `docs/frontend-standards/`。默认公共文件：

| 文件 | 依据 |
|---|---|
| `README.md` | 前端规范总索引 |
| `project-structure.md` | 目录规划、API/Views/Store 组织、业务域划分 |
| `api-conventions.md` | API 层封装、类型定义、响应处理 |
| `ui-guidelines.md` | 主题定制、间距体系、页面布局、组件使用 |

若选择 Web 前端，额外生成：

| 文件 | 依据 |
|---|---|
| `web-frontend-development.md` | Web 前端代码风格、HTML/CSS/JavaScript 或 TypeScript 规范 |

若选择 Android，额外生成：

| 文件 | 依据 |
|---|---|
| `android-development.md` | Android 工程结构、Kotlin 编码规范、UI 与性能规范 |

若选择 iOS，额外生成：

| 文件 | 依据 |
|---|---|
| `ios-development.md` | iOS 工程结构、Swift API 设计、UI 与性能规范 |

每份规范需写明**参考依据**（如 Google Style Guide、Apple Swift Guidelines、Kotlin Coding Conventions、团队约定），并支持用户调整。初始化完成后，应能向调用者列出所采用语言对应的权威规范来源；若后续发现引用 URL 不可用，应提示调用者确认或替换。

### 步骤 3：数据库资产

创建 `docs/database/`，用于存放按模块拆分的 DBML 文件；随后询问调用者是否采用 Liquibase 管理数据库变更，并仅按其选择初始化一种脚本管理结构。

DBML 目录示例：

```
docs/database/
  ├── _index.dbml
  ├── core/
  │   └── core.dbml
  └── biz/
      └── order.dbml
```

`_index.dbml` 为聚合入口，仅包含 `Project {}` 和 `use ... from` 引用，详见 [reference.md](reference.md#dbml-多文件引用)。

#### 采用 Liquibase

初始化 `db/changelog/`，并创建可运行的最小空示例文件：

```
db/changelog/
├── master.xml
└── changes/
    └── .gitkeep
```

`master.xml` 仅包含 Liquibase 根节点和空的 `databaseChangeLog`，后续按模块新增 changelog 并由主文件按顺序引用。不得同时创建 `db/ddl/`、`db/dml/` 或 release 清单，以免产生两套迁移事实来源。

#### 不采用或未选择 Liquibase

初始化手工脚本与发布清单结构：

```
db/
├── release-yyyyMMdd.json
├── ddl/
│   └── .gitkeep
└── dml/
    └── .gitkeep
```

`release-yyyyMMdd.json` 为符合项目数据库发布规范的空清单示例；`ddl/` 和 `dml/` 只创建空占位文件，实际脚本须在具体迭代中按模块、日期、作者和序号命名。命名及发布规则参考 `docs/backend-standards/database-scripts.md`。

### 步骤 4：API 资产

创建：

- `docs/openapi/`：按模块存放 OpenAPI YAML/JSON
- `.agents/skills/api-contract-verify/`：API 契约一致性验证 skill

模块示例：

```
docs/openapi/
  ├── _index.yaml
  ├── core/
  │   └── core-api.yaml
  └── biz/
      └── order-api.yaml
```

### 步骤 5：需求文档

创建 `docs/requirement/`，按模块分子目录：

```
docs/requirement/
  ├── core/
  └── biz/
```

有具体的状态变更需求时，写验收用例前先查当前模块的需求、API 契约和已有测试。约定清楚且一致的，沿用并在需求文档中注明出处。如果资料缺失或相互冲突，且不同解释会改变验收断言，向需求方说明具体场景、可选结果及其差异。等待确认期间可继续处理已明确的场景。

以“只有待支付订单才能取消”为例。对于已取消的订单，再次请求取消时，最终状态相同，调用方却可能收到成功或拒绝。若已有契约明确重试语义，直接按契约写用例；若仍无法确定，就问：“订单已取消，再次请求取消应返回成功，还是提示当前状态不可取消？”假设需求方确认重试返回成功，将决定和确认来源写入订单需求文档，整理为步骤 6 的验收依据：

| 操作前状态 | 操作 | 操作后状态 | 调用方可见结果 |
|---|---|---|---|
| 待支付 | 首次取消 | 已取消 | 成功 |
| 已支付 | 请求取消 | 已支付 | 拒绝 |
| 已取消 | 再次取消 | 已取消 | 成功（本例已确认的重试约定） |

### 步骤 6：测试资产

创建：

- `docs/test-cases/`：测试规范文档（含后端分层策略与覆盖率要求，供步骤 7 的 JaCoCo 门禁引用）
- `docs/e2e/`：冒烟测试用例
- `{frontend-root}/tests/e2e/`：回归测试用例
- `.agents/skills/web-smoke-test/`
- `.agents/skills/web-smoke-to-regression/`
- `.agents/skills/web-regression/`

将步骤 5 中每个已明确的场景落实为验收用例，关联对应的需求段落。有可执行工程时，使用项目现有测试框架，按表中初始状态准备数据、执行操作，并分别断言调用结果和最终状态。订单取消示例中，重试用例先成功取消一笔待支付订单，再对同一订单调用取消，断言第二次仍返回成功且状态保持已取消。

对于新增或修复的行为，先运行对应测试，确认失败原因与需求偏差一致（例如已支付订单被错误地取消）；实现后用同一入口复跑并记录结果。仅初始化目录、尚无可运行工程时，在用例中标明待接入的测试位置和待验证场景。

### 步骤 7：Linter 与质量门禁

目标：把步骤 1/2/6 中**可机器判定**的规则转成本地与 CI 执行同一命令的阻断门禁，且每条失败都能被 AI 直接定位和修复。规则文件、版本矩阵、插件绑定和 CI 模板详见 [reference.md](reference.md#linter-与质量门禁)。

先询问并确认：

1. **覆盖范围**：后端 / 前端 / 两者。
2. **构建工具与运行时版本**：如 Maven / Gradle、JDK 8 / 11 / 17、Node 版本。工具版本必须与运行时兼容，不得默认取最新版（例如 JDK 8 不能使用 Checkstyle 10.x、Mockito 5.x）。构建工具本身也须由项目固定版本：Maven 用 Maven Wrapper（`./mvnw`），Gradle 用 Gradle Wrapper（`./gradlew`），并确认发行包下载地址（公网或内部制品库镜像，如 Nexus）。
3. **根包名与分层包约定**：用于架构规则，如 `org.xxx.{project}` + `api` / `app` / `domain` / `infra`。
4. **覆盖率阈值与范围**：默认非示例包下 `domain.service`、`app.service.impl` 行覆盖率 ≥ 80%，与 `docs/test-cases/` 保持一致。
5. **规则 ID 前缀**：默认 `{PROJECT}-{TOOL}-{NNN}`，如 `DEMO-CS-001`；`NNN = 000` 保留给工具/配置级诊断。
6. **CI 平台与执行器**：GitLab CI / GitHub Actions / 暂不接入；GitLab 需确认 Runner 类型（Shell 执行器 / Docker 执行器）。Shell 执行器上不能假设有 `image`，Runner 主机只需提供匹配版本的 JDK，Maven 由 Wrapper 下载。

Java 默认方案（工具职责互不重叠）：

| 工具 | 负责 | Maven 阶段 |
|---|---|---|
| Checkstyle | 源码格式、导入、确定性禁用写法 | `validate` |
| ArchUnit | 分层依赖、包边界、架构命名（以 JUnit 5 测试运行） | `test` |
| SpotBugs | 字节码级空指针、返回值、资源缺陷 | `verify` |
| JaCoCo | 测试实际执行覆盖率 | `test`（agent）/ `verify`（报告） |

Java + Maven 主要生成结果：

```
docs/linter/
├── README.md
├── checkstyle/
│   ├── checkstyle.xml
│   └── suppressions.xml
├── spotbugs/
│   ├── include-filter.xml
│   └── exclude-filter.xml
└── quality/
    └── rule-catalog.yaml
docs/backend-standards/linter-rules.md
pom.xml                                    # 根聚合 pom（packaging=pom + modules）
mvnw                                       # Maven Wrapper 脚本，须提交可执行权限（100755）
mvnw.cmd
.mvn/wrapper/maven-wrapper.properties      # 固定 Maven 版本与下载地址
{backend-module}/pom.xml                   # 插件、版本属性与测试依赖
{backend-module}/src/test/java/{base}/architecture/ArchitectureTest.java
{backend-module}/src/test/java/{base}/quality/QualityDiagnostics.java
{backend-module}/src/test/java/{base}/quality/QualityDiagnosticsTest.java
{backend-module}/src/test/java/{base}/quality/RuleCatalogTest.java
.gitlab-ci.yml                             # 或 .github/workflows/quality.yml
```

强制约束：

- **Agent 诊断契约**：每条阻断规则必须输出稳定规则 ID `[ID]`、`❌` 精确错误（含文件位置或实际值）、`✅ FIX:` 最小修复代码、`📖 See:` 文档锚点。缺少任一部分的规则不得进入阻断集；ArchUnit 用 `because(...)`、Checkstyle 用 `<message>` 覆盖、SpotBugs/JaCoCo 由诊断适配器 `QualityDiagnostics` 输出。
- **规则单一事实来源**：所有规则登记在 `rule-catalog.yaml`，`linter-rules.md` 为每条规则提供 `### {ID}` 标题作为锚点；`RuleCatalogTest` 校验 ID 唯一、字段完整、锚点存在，且已启用的 SpotBugs pattern 均有目录条目。
- **最小阻断集起步**：只启用确定性、可自动修复的规则；SpotBugs 用 include-filter 白名单，新增规则须同时更新目录、诊断适配器和文档。
- **禁止绕过**：检测到 `-DskipTests` 或 `-Dmaven.test.skip=true` 时以 `{PREFIX}-JC-000` 失败；报告缺失视为失败而非通过。
- **本地与 CI 同一命令**：在仓库根目录执行 `./mvnw clean verify`，不得依赖机器预装的 Maven；生成的文档、`rule-catalog.yaml` 示例和诊断适配器 `✅ FIX:` 文案中的命令必须统一为 Wrapper 形式。规则文件通过 `${maven.multiModuleProjectDirectory}` 引用，因此根 pom 必须为聚合 pom，Wrapper 也放在仓库根目录。
- **豁免**：精确到规则与类/方法，在 PR 中说明原因并关联清理 Issue；禁止整包、通配规则或永久基线抑制。
- **存量代码**：非空项目首次启用时，在同一变更中修复存量违规（如通配导入、超长行）；违规量过大时缩小首批阻断集分批启用，不得用基线抑制掩盖。
- **与 SonarQube 的关系**：Linter 门禁是本地第一道检查；代码修改后先通过门禁命令，再执行 `sonarqube-scan-fix`。

Python、PHP、Web 前端按 [reference.md](reference.md#其他语言与前端工具映射) 替换工具，但必须遵守同一诊断契约、规则目录、禁止绕过和豁免要求。

完成后验证：

1. 执行 `./mvnw --version`，确认 Wrapper 能下载并使用固定的 Maven 版本，且使用的 JDK 与项目运行时一致。
2. 在仓库根目录执行标准门禁命令，确认通过且生成各工具报告。
3. 人为制造一条违规（如添加通配导入），确认输出四段式诊断后还原。
4. 携带 `-DskipTests` 执行一次，确认门禁以 `{PREFIX}-JC-000` 失败。
5. `git ls-files -s mvnw` 显示 `100755`，否则 Shell 执行器上会因无执行权限失败。

### 步骤 8：Docker 初始化

询问用户需要哪些 Docker 组件：

- MySQL / PostgreSQL
- Redis
- RabbitMQ / Kafka / RocketMQ
- Elasticsearch
- MinIO / OSS
- Nacos / Consul
- 其他自定义服务

根据选择在工程根目录生成 `docker-compose.yml`，并在 `docker/{service}/` 下存放各组件配置与初始化脚本。

### 步骤 9：可选 skill 安装

列出以下 skill，供用户选择安装：

| skill | 用途 |
|---|---|
| `openspec` | 规范化需求、设计、任务、规格说明书的创建与应用流程 |
| `refine-functional-requirements` | 当模块有原型、OpenSpec 产物、现有实现或干系人笔记但缺少可测试、可追踪的功能需求基线时使用 |
| `sonarqube-scan-fix` | 代码变更后执行 SonarQube 增量扫描，解析问题并自动修复，用于 AI coding 流程中的自动验证环节或合并前的质量门禁（在步骤 7 的 Linter 门禁通过后执行） |

### 步骤 10：AI 协作入口配置

所有前述维度完成后，基于**最终确认并实际落地**的目录、模块、技术栈、规范和已安装 skill，创建或合并更新工程根目录 `AGENTS.md`。它是 AI coding 的统一导航入口，应简洁地列出：

- 项目模块与前后端/基础设施入口，含运行时版本（如 `Java 8`）和构建聚合入口（如根 `pom.xml`）；
- 后端、前端、数据库、API、需求、测试和 Docker 的规范索引及适用场景；
- DBML 聚合入口、数据库基线和迭代脚本位置及命名约定；
- OpenAPI、需求文档、冒烟用例和回归测试的模块化位置；
- 若执行了步骤 7：质量门禁章节，包含可执行规范入口 `docs/linter/README.md`、规则资产目录、工具职责、标准门禁命令（Wrapper 形式，如 `./mvnw clean verify`，并注明“不得依赖机器预装 Maven”）、禁止绕过的参数、Agent 诊断契约和 CI 触发范围；
- 已安装且与工程协作直接相关的项目级 skill；
- 已确认的团队约定，例如文档语言、脚本作者标识和需要优先遵守的质量规则（如“先通过门禁命令，再执行 `sonarqube-scan-fix`”）。

若 `AGENTS.md` 已存在，先阅读并按章节合并：保留用户或团队已有规则，不得覆盖未知内容；仅在已核实的路径、模块或规范变化时更新对应条目。若不存在，则根据最终工程结构创建。不要将所有规范正文复制进该文件，而应以明确的路径和触发场景引导 AI 按需查阅。

仅当用户选择安装 `openspec`，且项目的 `openspec/` 目录已完成初始化时，创建或合并更新 `openspec/config.yaml`：

1. 保留现有 `schema` 和已确认的 artifact 配置；不存在时按 OpenSpec 的默认 `spec-driven` 结构创建。
2. 在 `context` 中记录当前技术栈、模块边界、文档语言约定，以及需要先查阅的后端/前端/数据库/API/测试/Linter 规范路径。
3. 对数据库、API 或前端等专项变更，写明其必须同步维护的 DBML、脚本、OpenAPI、需求或测试资产，并引用对应规范；若启用了质量门禁，写明任务完成前须通过的门禁命令。避免复制规范全文。
4. 保持 YAML 合法、缩进一致、路径真实存在，并避免把临时环境信息、凭据或过期实现细节写入配置。

若用户未安装 `openspec` 或未初始化 `openspec/`，不创建 `openspec/config.yaml`，但 `AGENTS.md` 仍应说明当前工程可用的文档与规范入口。

## 非空项目工作流

### 第一步：分析当前项目

收集以下信息：

1. 技术栈（Java/Node/Python、Vue/React、Spring Boot 等）及运行时版本（JDK、Node）
2. 现有模块划分（目录、包名、服务名）及构建入口（根目录是否为 Maven 聚合 pom / Gradle 多项目 / workspace，是否已有 `mvnw` / `gradlew` Wrapper 及其固定的版本和下载地址）
3. 已存在的数据库、中间件、依赖
4. 已有的 docs/ 目录内容
5. 已有的测试框架和用例
6. 已有的 Docker/CI/CD 配置，以及 CI Runner 类型（Shell / Docker 执行器）和 Runner 上可用的 JDK
7. 代码中的模块边界（如 `com.xxx.module.*`、前端 `src/modules/*`）
8. DBML 结构：读取 `docs/database/` 下的入口文件（如 `*.dbml`），检查是否通过 `use ... from './domains/xxx.dbml'` 聚合多个子文件；若入口文件已聚合且子文件按模块划分，则视为“已按模块管理”
9. 已有质量工具：Checkstyle / PMD / SpotBugs / ArchUnit / JaCoCo / ESLint / Stylelint / Ruff / PHPStan 等的配置位置、版本、是否在 CI 中阻断，以及以当前规则试跑的存量违规规模

### 第二步：综合现状与目标

将分析结果与空项目工作流中的初始化项对比，输出一份**初始化建议书**：

- 已存在的内容：标注为“已存在，可跳过或补充”
- 缺失的内容：标注为“待初始化”
- 冲突的内容：标注为“需调整”
- 规范类与工程类范围：确认是否仅补齐规范类，还是同时补齐工程类
- Linter：已有工具是否满足 Agent 诊断契约、工具版本是否与运行时兼容、存量违规是一次修复还是分批启用
- AI 协作入口：确认根目录 `AGENTS.md` 是否反映当前工程结构和规范；若用户选择 OpenSpec，确认 `openspec/` 和 `openspec/config.yaml` 是否已初始化且上下文未过期

让用户逐项确认。

### 第三步：按确认结果初始化

与空项目工作流相同，按用户确认后的清单执行。

## 质量检查

初始化完成后：

1. 检查目录结构是否符合预期
2. 检查文档内部引用是否一致
3. 检查根目录 `AGENTS.md` 的路径、模块和规范索引与实际工程一致，且未丢失既有团队规则
4. 若用户已安装 OpenSpec 且 `openspec/` 已初始化，检查 `openspec/config.yaml` 的 YAML 语法、引用路径和上下文与 `AGENTS.md` 一致
5. 若执行了步骤 7，在仓库根目录执行标准门禁命令并通过，且 `rule-catalog.yaml`、`linter-rules.md` 锚点、工具配置中的规则三者一致
6. 若项目已启用 SonarQube，调用 `sonarqube-scan-fix` 扫描变更
7. 向用户汇报初始化结果和待办事项
