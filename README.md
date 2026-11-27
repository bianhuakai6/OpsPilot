# OpsPilot

本地容器化一键启动：安装并启动 Docker Desktop 后，双击 `start-container.bat`。它会在容器内运行测试、构建镜像并启动 API、MySQL、Redis；不要求本机安装 Python。启动后访问 `http://127.0.0.1:8000/dashboard`。原生开发模式仍可双击 `start-project.bat`，但需要本机 Python 环境。详细说明见 [本地启动说明](docs/learning/local-startup.md)。
运维控制台：访问 `http://127.0.0.1:8000/dashboard`，页面会读取健康检查、依赖状态、活动容量、自动巡检结果，并展示 Agent 配置状态和告警分析入口。

在另一台电脑或交给新的 Agent 接手时，先阅读 [新设备接手入口](docs/START_HERE.md)。它说明启动顺序、密钥边界、验收标准和当前 M5 推荐推进顺序。

MySQL 基础设施：Docker Engine 可用后运行 `powershell -File .\scripts\mysql.ps1 -Action up`，查看状态运行 `-Action status`。

数据库模式和启动方式见 [MySQL 本地基础设施](docs/learning/mysql-local-infrastructure.md)；默认启动脚本使用 MySQL + Redis 完整模式，自动化测试仍可在隔离环境使用内存模式。

面向在线服务的云原生应用交付与智能运维平台。

## 项目目标

以“在线资源预约服务”为示例负载，验证以下完整链路：

```text
开发 -> 构建 -> 发布 -> 观测 -> 告警 -> 故障分析 -> 受控恢复 -> 复盘
```

业务服务只是被运维对象，项目主体是发布、可观测性、可靠性和 Agent 辅助运维能力。

## 当前阶段

**M5：Agent 辅助运维（进行中）**

M1-M4 已完成本地阶段验收。M5 已完成只读 Runbook、受限工具目录、Responses 模型分析接口和主页 Agent 入口；模型只生成结构化根因候选与核查建议，不执行命令，告警和审计仍保存在 API 进程内存。

## 文档入口

- [项目章程](PROJECT_CHARTER.md)：目标、边界和验收原则
- [开发计划](DEVELOPMENT_PLAN.md)：里程碑、产出和验收标准
- [Agent 协作规范](AGENT_WORKFLOW.md)：任务拆解、实现、验证和学习记录
- [Agent 使用手册](AGENT_PLAYBOOK.md)：从提需求升级为调查、编排、验证和复盘
- [版本控制规范](VERSION_CONTROL.md)：Git、GitHub、分支、提交和变更审查
- [业务场景](docs/01-business-scenario.md)：在线资源预约作为示例负载
- [接口与数据模型](docs/02-api-and-data-model.md)：请求契约、错误分类和数据库约束草案
- [M1 学习记录](docs/learning/m1-in-memory-service.md)：内存实现、幂等和并发边界
- [M2 压测基线](docs/learning/m2-load-test.md)：本地只读 HTTP 压测及结果解读
- [M2 验收记录](docs/learning/m2-acceptance.md)：当前本地依赖和可观测性闭环证据
- [M2 可视化压力测试](docs/learning/m2-visual-load-testing.md)：任务 API、参数上限和页面交互
- [M3 镜像构建](docs/learning/m3-image-build.md)：镜像、标签、构建提交与当前边界
- [M3 本地容器化发布](docs/learning/m3-local-container-release.md)：Compose 合并、容器网络、就绪检查与停止边界
- [M5 只读 Runbook 推荐](docs/learning/m5-readonly-runbooks.md)：告警关联、精确匹配、人工确认和能力边界
- [HTTP 接口与请求链路](docs/learning/http-api-and-request-flow.md)：理解 `/docs`、请求组成和服务调用路径
- [岗位技术分析](三类技术岗位共通技术点分析.md)：目标岗位和能力背景

## 开发原则

1. 先完成本地闭环，再迁移 Kubernetes 和云环境。
2. 每个功能必须有实现、验证、知识说明和结果记录。
3. 所有性能和可靠性指标必须通过实验获得。
4. Agent 提高效率，但设计、验证和最终决策由人负责。
5. 新需求必须说明收益、复杂度和对当前计划的影响。

## 下一步

下一步继续 M5：完善分析质量评估、人工审批记录、审计持久化和恢复后验证，并保留人工确认与审计边界。环境基线见 [learning-baseline.md](learning-baseline.md)。
