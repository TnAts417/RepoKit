# RepoKit - 示例

## 示例 1：空项目（Java + Vue）

用户：帮我初始化一个 Java Spring Boot + Vue3 项目。

Agent：

1. 检测到目标目录为空
2. 先展示初始化项汇总表，区分规范类与工程类
3. 用户确认执行规范类与工程类初始化
4. 后端选择 Java，前端选择 Web 前端
5. 参考 Alibaba Java Coding Guidelines、Google Java Style Guide、Google HTML/CSS Style Guide、Google JavaScript Style Guide
6. 数据库变更选择 Liquibase
7. 生成后端规范、前端规范、数据库资产、API 资产、需求、测试、Docker（MySQL + Redis）
8. Linter：尚未建立 Maven 工程，仅生成 `docs/linter/` 规则资产与 `linter-rules.md`，插件接入与 CI 记为待办
9. 跳过 skill 安装

结果：

```
AGENTS.md
docker-compose.yml
docker/mysql/init.sql
docs/backend-standards/README.md
docs/backend-standards/java-development.md
docs/backend-standards/api-design.md
docs/backend-standards/database-design.md
docs/backend-standards/database-scripts.md
docs/backend-standards/redis-naming.md
docs/backend-standards/logging.md
docs/backend-standards/api-change-governance.md
docs/backend-standards/database-migration-dryrun.md
docs/backend-standards/linter-rules.md
docs/frontend-standards/README.md
docs/frontend-standards/project-structure.md
docs/frontend-standards/api-conventions.md
docs/frontend-standards/ui-guidelines.md
docs/frontend-standards/web-frontend-development.md
docs/linter/README.md
docs/linter/checkstyle/checkstyle.xml
docs/linter/checkstyle/suppressions.xml
docs/linter/spotbugs/include-filter.xml
docs/linter/spotbugs/exclude-filter.xml
docs/linter/quality/rule-catalog.yaml
docs/database/_index.dbml
docs/database/core/core.dbml
docs/openapi/core/core-api.yaml
docs/requirement/core/
docs/test-cases/README.md
docs/e2e/smoke/login-smoke.md
db/changelog/master.xml
db/changelog/changes/.gitkeep
```

## 示例 2：非空项目（已有代码）

用户：项目已有后端代码，帮我补齐 AI 开发规范。

Agent：

1. 分析发现：
   - 后端：Spring Boot，模块 `system`、`business`
   - 前端：Vue3，已有 `src/views/`
   - 数据库：MySQL + Redis，无 DBML
   - API：有 Controller，无 OpenAPI
   - 测试：有 JUnit，无 e2e
   - 质量工具：无 Checkstyle / SpotBugs / JaCoCo，CI 仅执行打包
   - Docker：已有 `docker-compose.yml`
2. 输出建议书：
   - 规范类：后端规范与前端规范需补齐，按 Java 与 Web 前端生成语言专项规范
   - 工程类：待初始化 DBML、OpenAPI、需求文档、e2e 测试、Linter 与质量门禁、api-contract-verify skill
   - 已存在：Docker 配置，跳过
   - 确认范围：是否仅执行规范类，或同时执行工程类
3. 用户确认后执行

## 示例 3：非空项目补齐 Java Linter 与质量门禁

用户：后端是 JDK 8 + Maven 的订单服务工程，帮我加上 lint 门禁，要能让 AI 自己修。

Agent：

1. 分析发现：
   - 运行时 JDK 8；根 `pom.xml` 不是聚合 pom，后端模块在 `order-service/`
   - 根包 `com.example.orders`，分层 `api` / `app` / `domain` / `infra`
   - 无任何 Linter；试跑 Checkstyle 发现存量通配导入和超长行若干
   - CI 平台为 GitLab，Runner 为 Shell 执行器（宿主机仅预装 JDK 8，无 Maven）
   - 仓库无 `mvnw`，开发者本机 Maven 版本不一致
2. 与用户确认：
   - 工具：Checkstyle + ArchUnit + SpotBugs + JaCoCo，按 Java 8 已验证版本组合
   - 构建工具：Maven Wrapper 3.3.4（only-script）固定 Maven 3.9.9，发行包从内部 Nexus 下载
   - 规则 ID 前缀 `DEMO`；覆盖率口径为非 demo 包 `domain.service`、`app.service.impl` 行覆盖率 ≥ 80%
   - 存量违规在本次变更中一并修复
3. 执行：
   - 在仓库根目录生成 `mvnw`（权限 100755）、`mvnw.cmd`、`.mvn/wrapper/maven-wrapper.properties`
   - 根 `pom.xml` 改为 `packaging=pom` 并聚合 `order-service`
   - 生成 `docs/linter/` 规则资产与 `docs/backend-standards/linter-rules.md`
   - 在模块 `pom.xml` 中声明版本属性、测试依赖和插件绑定
   - 新增 `ArchitectureTest`、`QualityDiagnostics`、`QualityDiagnosticsTest`、`RuleCatalogTest`
   - 修复存量违规（显式导入、长行换行）
   - 新增 `.gitlab-ci.yml`（Shell 执行器、无 `image`，`MAVEN_USER_HOME` 指向 `$CI_PROJECT_DIR/.m2`），对 MR、默认分支和 Tag 执行 `./mvnw --batch-mode --no-transfer-progress clean verify`
   - 更新 `java-development.md`、后端规范 `README.md` 和 `AGENTS.md` 的质量门禁章节与团队约定，命令统一为 `./mvnw`
4. 验证：
   - `./mvnw --version` 显示 Maven 3.9.9 与 Java 8
   - 根目录 `./mvnw clean verify` 通过
   - 临时加入 `import java.util.*;` 后输出 `[DEMO-CS-004]` 四段式诊断，随后还原
   - `./mvnw clean verify -DskipTests` 以 `[DEMO-JC-000]` 失败
   - `git ls-files -s mvnw` 显示 `100755`
