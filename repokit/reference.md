# RepoKit - 参考手册

## 默认目录结构

```
.
├── AGENTS.md
├── pom.xml                                  # 根聚合入口（Java + Maven 时）
├── mvnw                                     # Maven Wrapper（启用质量门禁时）
├── mvnw.cmd
├── .mvn/wrapper/maven-wrapper.properties
├── docker-compose.yml
├── .gitlab-ci.yml                           # 启用质量门禁且使用 GitLab CI 时
├── docs/
│   ├── backend-standards/
│   │   ├── README.md
│   │   ├── java-development.md
│   │   ├── api-design.md
│   │   ├── database-design.md
│   │   ├── database-scripts.md
│   │   ├── redis-naming.md
│   │   ├── logging.md
│   │   ├── api-change-governance.md
│   │   ├── database-migration-dryrun.md
│   │   └── linter-rules.md                  # 步骤 7 生成
│   ├── frontend-standards/
│   │   ├── README.md
│   │   ├── project-structure.md
│   │   ├── api-conventions.md
│   │   └── ui-guidelines.md
│   ├── linter/                              # 步骤 7 生成，版本化规则资产
│   │   ├── README.md
│   │   ├── checkstyle/
│   │   ├── spotbugs/
│   │   └── quality/rule-catalog.yaml
│   ├── database/
│   │   ├── _index.dbml
│   │   ├── core/
│   │   │   └── core.dbml
│   │   └── biz/
│   │       └── order.dbml
│   ├── openapi/
│   │   ├── _index.yaml
│   │   ├── core/
│   │   │   └── core-api.yaml
│   │   └── biz/
│   │       └── order-api.yaml
│   ├── requirement/
│   │   ├── core/
│   │   └── biz/
│   ├── test-cases/
│   │   ├── README.md
│   │   └── e2e-guidelines.md
│   └── e2e/
│       ├── smoke/
│       └── core/
├── db/                                      # 目录内容由数据库迁移方案决定，详见下文
├── docker/
│   └── mysql/
│       └── init.sql
├── {backend-module}/
│   ├── pom.xml
│   └── src/test/java/{base}/
│       ├── architecture/ArchitectureTest.java
│       └── quality/                         # 诊断适配器与规则目录测试
├── {frontend-root}/
│   └── tests/
│       └── e2e/
└── .agents/
    └── skills/
        ├── api-contract-verify/
        ├── web-smoke-test/
        ├── web-smoke-to-regression/
        └── web-regression/
```

## 初始化项分类

初始化项分为两类：

- **规范类**：先执行，用于统一编码、设计、协作和质量规则。
- **工程类**：在规范确定后执行，用于初始化资产、脚本、环境和协作入口。

默认仅以下两项属于规范类：

- 后端开发规范
- 前端开发规范

其余初始化项均属于工程类。“Linter 与质量门禁”虽产出 `linter-rules.md` 规范文档，但需要依赖构建工程、测试框架和 CI，因此归为工程类，并以规范类的结论作为规则来源。

## 多语言规范文件结构

### 后端规范

默认目录：

```
docs/backend-standards/
├── README.md
├── api-design.md
├── database-design.md
├── database-scripts.md
├── redis-naming.md
├── logging.md
├── api-change-governance.md
└── database-migration-dryrun.md
```

按语言额外生成语言专项规范：

- Java：`java-development.md`
- Python：`python-development.md`
- PHP：`php-development.md`

### 前端规范

默认目录：

```
docs/frontend-standards/
├── README.md
├── project-structure.md
├── api-conventions.md
└── ui-guidelines.md
```

按形态额外生成语言专项规范：

- Web 前端：`web-frontend-development.md`
- App 前端 Android：`android-development.md`
- App 前端 iOS：`ios-development.md`

## 权威规范参考

初始化时应优先参考以下权威规范来源，并在生成的规范文档中记录对应 URL。若后续调用时发现引用 URL 不可用，应提示调用者确认或替换。

### 后端语言

#### Java

- 阿里巴巴 Java 开发手册：https://github.com/alibaba/Alibaba-Java-Coding-Guidelines
- Alibaba P3C 规则与工具：https://github.com/alibaba/p3c
- Google Java Style Guide：https://google.github.io/styleguide/javaguide.html
- Google 开源项目风格指南仓库：https://github.com/google/styleguide

#### Python

- PEP 8：https://peps.python.org/pep-0008/
- Google Python Style Guide：https://google.github.io/styleguide/pyguide.html

#### PHP

- PHP-FIG PSR 标准：https://www.php-fig.org/psr/
- PSR-12 扩展编码风格：https://www.php-fig.org/psr/psr-12/
- PHP-FIG 标准仓库：https://github.com/php-fig/fig-standards

### 前端语言与平台

#### Web 前端

- Google HTML/CSS Style Guide：https://google.github.io/styleguide/htmlcssguide.html
- Google JavaScript Style Guide：https://google.github.io/styleguide/jsguide.html
- Google 开源项目风格指南仓库：https://github.com/google/styleguide

#### Android

- Kotlin 编码约定：https://kotlinlang.org/docs/coding-conventions.html
- Kotlin Android 风格指南：https://developer.android.com/kotlin/style-guide

#### iOS

- Swift API Design Guidelines：https://swift.org/documentation/api-design-guidelines/
- Google Swift Style Guide：https://google.github.io/swift/

### Linter 与质量工具

- Checkstyle：https://checkstyle.org/
- SpotBugs：https://spotbugs.github.io/
- ArchUnit：https://www.archunit.org/
- JaCoCo：https://www.jacoco.org/jacoco/
- ESLint：https://eslint.org/
- Stylelint：https://stylelint.io/
- Ruff：https://docs.astral.sh/ruff/
- PHPStan：https://phpstan.org/

## 后端规范内容要点

每份规范应包含：

1. **目的与适用范围**
2. **参考依据**（如阿里巴巴 Java 开发手册、Google Style、团队历史约定、当前项目实践）
3. **具体规则**
4. **示例与反例**
5. **检查工具/方法**（已落地为门禁的规则，指向 `linter-rules.md` 中的规则 ID，而不是重复描述）

## 数据库迁移目录与命名

初始化时必须在以下两种方案中二选一，不得同时维护两套迁移事实来源。

### Liquibase

```text
db/changelog/
├── master.xml
└── changes/
    └── .gitkeep
```

`master.xml` 仅提供合法的空 `databaseChangeLog` 根节点；后续按模块新增 changelog，并由主文件按发布顺序引用。

### 手工 SQL 与发布清单

```text
db/
├── release-yyyyMMdd.json
├── ddl/
│   └── .gitkeep
└── dml/
    └── .gitkeep
```

手工脚本按以下模板命名：

```text
db/{ddl|dml}/yyyyMM/yyyyMMdd-{catalog}-{author}-NNN.sql
```

- `yyyyMM`：脚本所属月份目录。
- `yyyyMMdd`：提交日期。
- `{catalog}`：业务或变更类别标识。
- `{author}`：提交人名称（拼音或英文名，需询问用户）。
- `NNN`：三位序号。
- `release-yyyyMMdd.json`：对应发布日的空清单示例，实际迭代中登记本次 DDL、DML 的执行顺序。

## 模块划分建议

按业务域划分，常见模块：

- `core`：用户、权限、字典、配置等基础能力
- `biz`：具体业务模块，如 `order`、`product`、`customer`
- `infra`：日志、监控、消息、文件存储等基础设施

## DBML 多文件引用

### 聚合入口模式

大型项目推荐一个聚合入口 + 多模块子文件：

```dbml
Project orders {
  database_type: 'MySQL'
  Note: '聚合入口文件，子文件按业务模块拆分'
}

use * from './common/partials.dbml'
use * from './foundation/common.dbml'
use * from './domains/application.dbml'
use * from './domains/demand.dbml'
```

### 判断逻辑

分析时若发现入口文件只含 `Project {}` 和 `use ... from`，而实际表定义在子文件中，则视为**已按模块管理**，不要误判为单文件未拆分。

## OpenAPI 分模块

每个模块一个 OpenAPI 文件，公共组件提取到 `docs/openapi/common.yaml`。

## Linter 与质量门禁

### 设计原则

1. **可执行规范**：规则文件放在版本化目录 `docs/linter/`，构建插件直接引用，文档与配置不分叉。
2. **工具职责不重叠**：同一问题只由一个工具阻断，避免重复报错和互相矛盾的修复建议。
3. **Agent 可修复**：失败输出即修复指令，AI 无需猜测规则含义。
4. **失败安全**：报告缺失、测试被跳过、规则未映射都视为失败，而不是“没有问题”。

### 规则 ID 与诊断格式

规则 ID：`{PREFIX}-{TOOL}-{NNN}`，`TOOL` 取值 `CS`（Checkstyle）、`ARCH`（ArchUnit）、`SB`（SpotBugs）、`JC`（JaCoCo）；`000` 保留给工具/配置级诊断（如报告缺失、诊断契约自检）。

每条诊断四段式输出：

```text
[DEMO-CS-004]
❌ 使用了通配符导入。
✅ FIX: 删除通配符并显式导入实际使用的类型，例如：import java.util.List;
📖 See: docs/backend-standards/linter-rules.md#demo-cs-004
```

文档锚点即 `linter-rules.md` 中 `### {ID}` 标题的小写形式；诊断契约本身使用 `### AGENT-DIAGNOSTIC-CONTRACT` 锚点。

### 规则目录 `rule-catalog.yaml`

每条规则一行（便于测试逐行校验），字段固定：

```yaml
version: 1
rules:
  - { id: DEMO-CS-004, tool: checkstyle, nativeRule: AvoidStarImport, severity: error, summary: "通配符导入", fix: "显式导入实际类型", example: "import java.util.List;", docAnchor: demo-cs-004 }
```

`RuleCatalogTest` 校验：ID 唯一；`summary` / `severity` / `fix` / `example` / `docAnchor` 齐全；锚点在 `linter-rules.md` 中存在；`include-filter.xml` 中启用的每个 SpotBugs pattern 都有目录条目。测试通过 surefire 注入的系统属性（如 `-D{project}.root=${maven.multiModuleProjectDirectory}`）定位仓库根目录。

### Java 默认阻断集

| 工具 | 规则 | 说明 |
|---|---|---|
| Checkstyle | `CS-001`~`CS-010` | Tab、行宽 120、文件末尾换行、通配导入、冗余导入、未使用导入、空语句、修饰符顺序、`System.out/err`、`printStackTrace()` |
| ArchUnit | `ARCH-000` | 诊断契约自检：构造必然失败的规则，断言异常消息含四段式 |
| ArchUnit | `ARCH-001` | 必须实际导入根包下的生产类，防止包名配置错误导致空跑 |
| ArchUnit | `ARCH-002`~`ARCH-005` | Controller 不依赖 Mapper/Repository 实现；应用服务不直连 Mapper；Domain 不依赖 API/Infra；`app.service.impl` 使用 `ServiceImpl` 后缀 |
| SpotBugs | `SB-000`~`SB-003` | 报告缺失或 pattern 未映射；`NP_NULL_ON_SOME_PATH`、`RV_RETURN_VALUE_IGNORED`、`OBL_UNSATISFIED_OBLIGATION` |
| JaCoCo | `JC-000`、`JC-001` | 测试被跳过或报告缺失；核心服务包行覆盖率低于阈值 |

Checkstyle 内置检查通过 `<message key="..." value="..."/>` 覆盖消息；`RegexpSinglelineJava` 通过 `message` 属性设置。对层级可能尚未建立的 ArchUnit 规则使用 `allowEmptyShould(true)`。

### Java 8 已验证版本组合

| 组件 | 版本 | 说明 |
|---|---|---|
| Maven（经 Wrapper 固定） | 3.9.9 | 不依赖机器预装 Maven |
| Maven Wrapper | 3.3.4 | `distributionType=only-script` |
| Checkstyle | 9.3 | 10.x 需要 Java 11 |
| maven-checkstyle-plugin | 3.6.0 | 通过插件依赖覆盖 Checkstyle 版本 |
| spotbugs-maven-plugin | 4.7.3.6 | |
| jacoco-maven-plugin | 0.8.15 | |
| maven-surefire-plugin | 3.5.4 | 配置 `useModulePath=false` |
| exec-maven-plugin | 3.5.0 | 运行诊断适配器 |
| ArchUnit（archunit-junit5） | 1.4.1 | |
| JUnit Jupiter | 5.10.5 | |
| Mockito（mockito-junit-jupiter） | 4.11.0 | 5.x 需要 Java 11 |
| AssertJ | 3.24.2 | |

JDK 11/17 项目可升级到对应主版本，但须在初始化时实测 `./mvnw clean verify` 通过后再写入文档。版本统一在模块 `pom.xml` 的 `<properties>` 中声明。

### Maven Wrapper

门禁命令统一为 `./mvnw clean verify`（Windows 为 `mvnw.cmd clean verify`），本地、CI 和文档都不得依赖机器预装的 Maven。

生成方式：在仓库根目录执行 `mvn wrapper:wrapper -Dtype=only-script -Dmaven=3.9.9`（需一次性可用的 Maven），或从已验证项目复制 `mvnw`、`mvnw.cmd`、`.mvn/wrapper/maven-wrapper.properties`。

```properties
wrapperVersion=3.3.4
distributionType=only-script
distributionUrl=https://{nexus-host}/repository/maven-public/org/apache/maven/apache-maven/3.9.9/apache-maven-3.9.9-bin.zip
```

- `only-script`：脚本直接下载 Maven 发行包，不需要提交 `maven-wrapper.jar`。
- `distributionUrl`：内网或受限环境指向内部制品库镜像（如 Nexus 的 `maven-public`）；URL 须以 `-bin.zip` 结尾。可选 `distributionSha256Sum` 校验发行包。
- 下载需要认证时使用 `MVNW_USERNAME` / `MVNW_PASSWORD` 环境变量，凭据不得写入 `maven-wrapper.properties`。
- Maven 发行包缓存在 `${MAVEN_USER_HOME:-~/.m2}/wrapper/dists/`。
- `mvnw` 必须以可执行权限提交（`git update-index --chmod=+x mvnw`，`git ls-files -s mvnw` 显示 `100755`）。
- 同步替换文档、`rule-catalog.yaml` 的 `example`、诊断适配器 `✅ FIX:` 中出现的 `mvn` 命令，`AGENTS.md` 写明“不得依赖机器预装 Maven”。

### Maven 生命周期绑定

| 插件 | goal / 阶段 | 关键配置 |
|---|---|---|
| maven-checkstyle-plugin | `check` @ `validate` | `configLocation` / `suppressionsLocation` 指向 `${maven.multiModuleProjectDirectory}/docs/linter/checkstyle/`；`failOnViolation=true`；`includeTestSourceDirectory=true`；`consoleOutput=true`；XML 结果输出到 `target/checkstyle-result.xml` |
| maven-surefire-plugin | 默认 `test` | `useModulePath=false`；`systemPropertyVariables` 注入仓库根目录 |
| jacoco-maven-plugin | `prepare-agent`；`report` @ `verify` | 生成 `target/site/jacoco/jacoco.xml` |
| spotbugs-maven-plugin | `spotbugs` @ `verify` | 使用 `spotbugs` 而非 `check`，由诊断适配器统一判定失败；`effort=Max`、`threshold=Medium`、include/exclude filter、`xmlOutput=true` |
| exec-maven-plugin | `java` @ `verify` | `classpathScope=test`；`mainClass` 为诊断适配器；参数依次为 `${project.build.directory}`、`${skipTests}`、`${maven.test.skip}` |

同一阶段内插件按 POM 声明顺序执行，因此 JaCoCo `report` 与 SpotBugs 必须声明在 exec-maven-plugin 之前。根 `pom.xml` 必须为 `packaging=pom` 并在 `<modules>` 中聚合后端模块，保证在仓库根目录执行时 `${maven.multiModuleProjectDirectory}` 指向仓库根。

### 诊断适配器 `QualityDiagnostics`

放在 `src/test/java`，不进入生产包。职责：

1. 若 `skipTests` 或 `maven.test.skip` 为 `true`，输出 `JC-000`。
2. 解析 `target/spotbugsXml.xml`：报告缺失或 pattern 无映射输出 `SB-000`；已映射 pattern 输出带 `sourcepath:start` 位置的四段式诊断。
3. 解析 `target/site/jacoco/jacoco.xml`：对核心服务包（排除示例包）按 `LINE` 计数器计算覆盖率，低于阈值输出 `JC-001`（含实际百分比）；报告缺失输出 `JC-000`。
4. 汇总后写入 `System.err` 并抛出异常使构建失败。
5. XML 解析必须禁用外部实体与外部 DTD 加载（防 XXE）。

配套 `QualityDiagnosticsTest` 用临时目录构造违规报告，断言输出包含规则 ID、`❌`、`✅ FIX:`、`📖 See:` 及位置或数值。

### CI 模板（GitLab CI，Shell 执行器）

```yaml
stages:
  - quality

variables:
  MAVEN_USER_HOME: "$CI_PROJECT_DIR/.m2"
  MAVEN_OPTS: "-Dmaven.repo.local=.m2/repository -Dfile.encoding=UTF-8"

cache:
  key: "maven-${CI_PROJECT_ID}"
  paths:
    - .m2/repository/

backend-quality:
  stage: quality
  before_script:
    - java -version
    - javac -version
    - ./mvnw --version
  script:
    - ./mvnw --batch-mode --no-transfer-progress clean verify
  artifacts:
    when: always
    expire_in: 14 days
    reports:
      junit:
        - {backend-module}/target/surefire-reports/TEST-*.xml
      coverage_report:
        coverage_format: jacoco
        path: {backend-module}/target/site/jacoco/jacoco.xml
    paths:
      - {backend-module}/target/checkstyle-result.xml
      - {backend-module}/target/spotbugsXml.xml
      - {backend-module}/target/site/jacoco/
      - {backend-module}/target/surefire-reports/
  rules:
    - if: '$CI_PIPELINE_SOURCE == "merge_request_event"'
    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'
    - if: '$CI_COMMIT_TAG'
```

- Shell 执行器不支持 `image`，Runner 主机须预装与项目一致的 JDK（`before_script` 输出 `java`/`javac` 版本便于排查）；Maven 由 Wrapper 按 `maven-wrapper.properties` 下载，不依赖 Runner 预装。
- `MAVEN_USER_HOME` 指向项目目录，使 Wrapper 下载的 Maven 与本地仓库都落在可缓存路径内；如需避免每次重新下载 Maven，可把 `.m2/wrapper/` 也加入 `cache.paths`。
- Docker 执行器同样调用 `./mvnw`，选用只含 JDK 的镜像（如 `eclipse-temurin:8-jdk`），不要用自带 Maven 的镜像绕过 Wrapper。
- 镜像或 Runner 的 JDK 版本须与项目运行时一致；`artifacts.when: always` 保证失败时也能下载报告。若后端依赖私有仓库，需在 CI 中提供 `settings.xml` 或对应变量，凭据不得写入仓库。
- GitHub Actions 等效做法：`actions/setup-java` 指定相同 JDK，执行同一 `./mvnw` 命令，并以 `actions/upload-artifact` 上传上述报告。

### 其他语言与前端工具映射

| 职责 | Java | Python | PHP | Web 前端 |
|---|---|---|---|---|
| 源码规范 | Checkstyle | Ruff | PHP_CodeSniffer（PSR-12） | ESLint + Stylelint + Prettier |
| 架构边界 | ArchUnit | import-linter | Deptrac | eslint-plugin-boundaries / dependency-cruiser |
| 缺陷与类型 | SpotBugs | mypy、Bandit | PHPStan | `tsc --noEmit` |
| 覆盖率 | JaCoCo | pytest-cov | PHPUnit + PCOV/Xdebug | Jest / Vitest coverage |
| 标准命令 | `./mvnw clean verify` | 统一入口脚本（如 `make verify`） | `composer verify` | `npm run lint && npm test` |

非 Java 栈同样需要：版本化规则目录（`docs/linter/{tool}/`）、规则 ID 与 `rule-catalog.yaml`、四段式诊断（可通过自定义 formatter 或包装脚本实现）、禁止跳过参数、精确豁免。前端规则文件以前端根目录配置为准，`docs/linter/` 只保留说明与目录索引时，须在 `docs/linter/README.md` 中写明实际配置路径。

### 豁免规则

- 精确到规则 ID 与类/方法（Checkstyle 写入 `suppressions.xml`，SpotBugs 写入 `exclude-filter.xml`）。
- PR 中说明原因并关联清理 Issue。
- 禁止整包、通配规则或永久基线抑制。
