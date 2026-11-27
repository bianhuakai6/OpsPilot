# OpsPilot 新设备接手入口

本文件用于在另一台电脑上快速、可复核地接手 OpsPilot。目标不是立刻修改代码，而是先得到一个与远程 `main` 一致、可运行、可验证的本地基线，再继续 M5。

## 先确认项目是什么

OpsPilot 是面向 SRE / 平台运维学习与演示的本地优先项目。在线资源预约服务只是可被观测和压测的业务负载；项目重点是发布、巡检、SLO、故障演练、Runbook 和受限 Agent 分析。

当前处于 **M5：Agent 辅助运维**：

- 已完成：巡检告警、Redis/MySQL Runbook、受限只读工具、Responses 模型分析、主页 Agent 状态与分析入口。
- 真实边界：Agent 只读上下文并生成结构化建议，不执行命令、不自动修复；告警与审计仍是进程内存数据。
- 下一步：分析质量评估、人工审批记录、审计持久化、恢复后验证，以及第二类故障的完整演练。

完整范围见根目录 `DEVELOPMENT_PLAN.md`，不要把 M6 Kubernetes 或云环境的计划写成当前已完成能力。

## 新电脑启动清单

前置条件：Windows、Git、Docker Desktop。Docker Engine 必须已启动；本机 Python 不是容器化启动的前置条件。

```powershell
git clone https://github.com/bianhuakai6/OpsPilot.git
cd OpsPilot
Copy-Item .env.example .env
```

然后用编辑器打开 `.env`，填入**新创建的** `OPSPILOT_MODEL_API_KEY`。不要把密钥写入代码、提交、聊天记录或截图；旧电脑弃用时应先在模型服务后台轮换旧密钥。

双击仓库根目录 `start-container.bat`。它会依次完成：容器内测试、构建带 Git SHA 的 API 镜像、启动 MySQL/Redis/API、验证 `/readyz`。首次运行需要拉取基础镜像，耗时更长属于正常现象。

启动成功后浏览器检查：

- `http://127.0.0.1:8000/dashboard`：MySQL、Redis 为正常；主页出现“Agent 辅助运维”。
- `http://127.0.0.1:8000/load-test`：可启动受限的本地只读压测。
- `http://127.0.0.1:8000/docs`：FastAPI 接口调试页，不是最终运维控制台。
- `http://127.0.0.1:8000/readyz`：返回 `ready` 且 MySQL/Redis 为 `connected`。

若模型密钥未配置，主页必须显示“等待配置 API Key”，而不是假装 AI 分析可用；巡检、Runbook 和其它服务仍可使用。

## 新设备不会继承的内容

Git 只同步代码与受版本管理的文档。以下内容不会从旧电脑自动迁移：

- `.env` 中的模型密钥和本机配置；
- MySQL / Redis Docker 数据卷；
- `data/release-history.jsonl` 本机发布记录；
- 已构建的 Docker 镜像；
- 进程内告警、Agent 审计和当前 SLO 累计值。

这些均是当前本地演示环境的运行数据。若要保留某一份业务数据或发布记录，先单独导出；否则新电脑重新建立干净基线是预期行为。

## 接手时的固定阅读顺序

1. 本文：先启动并验收环境。
2. `README.md`：项目入口和当前阶段摘要。
3. `DEVELOPMENT_PLAN.md`：确认里程碑、已完成范围和下一阶段。
4. `docs/AGENT_HANDOFF.md`：运行边界、镜像与协作约束。
5. `docs/learning/m5-readonly-runbooks.md`：理解当前 Agent 输入、输出和安全边界。
6. 只在要修改某个模块时，再阅读该模块对应测试和学习文档。

不要只根据网页或简历描述假设能力存在；以代码、测试、运行结果和文档中的边界为准。

## M5 推荐推进顺序

一次只选择一项，不并行堆叠多个未验收功能。

1. **分析质量评估**：为 Redis 和 MySQL 故障准备固定输入与预期边界，记录模型建议是否有证据、是否保留人工审批、是否误报越权动作。
2. **审批与审计持久化**：先设计审批状态和审计数据模型，再实现人工确认结果、操作者和时间的持久化；不引入自动修复。
3. **恢复后验证**：把恢复后的巡检、`/readyz`、SLO 快照与告警 resolved 状态关联到同一事件。
4. **第二类真实演练**：至少完成 MySQL 故障或等价的第二类故障闭环，并补充复盘记录。

完成以上内容前，M5 仍是“进行中”；不要提前宣称自治运维、生产级 RBAC、Kubernetes 或云上发布已经实现。

## 每次与 Agent 协作的最小闭环

每次开始前先执行：

```powershell
git status -sb
git log --oneline -5
```

然后让 Agent 按以下顺序工作：读取相关文件和测试 -> 说明影响范围与验证方式 -> 小范围实现 -> 运行测试/容器验收 -> 更新学习或计划记录 -> 检查 Git 差异 -> 中文提交。

提交前至少确认：

- 没有把 `.env`、密钥、本机数据或机器路径加入 Git；
- 功能有对应测试或可重复实验；
- 页面展示不夸大实际能力；
- 文档说明了已完成内容与未完成边界；
- 正式镜像 `opspilot:<版本>-<Git短SHA>` 不被当作临时镜像删除。

每完成一个可独立验收的小块再推送 `main`，这样两台电脑始终可以从远程仓库恢复到同一代码状态。

## 常用维护命令

```powershell
# 查看容器发布状态
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\release-local.ps1 -Action status

# 停止 API，保留 MySQL、Redis 和数据卷
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\release-local.ps1 -Action stop

# 停止整套容器但保留数据卷；不要加 -v
docker compose -f docker-compose.yml -f docker-compose.release.yml down
```

需要深入了解启动、发布、回滚和数据卷边界时，阅读 `docs/learning/local-startup.md` 与 `docs/learning/m3-local-container-release.md`。
