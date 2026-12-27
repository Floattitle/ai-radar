# ai-radar 学习路线与每周任务卡

> 节奏：每周 4–7 小时，共 4 周。
> 每周流程：读任务卡 → 学当周知识点（约 1/5 时间）→ 写代码（约 4/5 时间）→ 自测验收 → 提交 → 把代码贴给 AI 助手 review。

## 总览

| 周次 | 日期 | 主题 | 关键知识点 | 产出 |
|---|---|---|---|---|
| 第 0 步 | 01-18 前 | 环境准备 | 终端、Python 安装、venv、pip、git 基础 | 能跑起 `radar.py` 并完成一次提交 |
| 第 1 周 | 01-18 | 抓数据 | Python 最小子集、HTTP/JSON、GitHub Search API | `python radar.py` 打印 Top 10 表格 |
| 第 2 周 | 01-25 | 写日报 | f-string 模板、文件读写、异常处理、datetime | `digest/YYYY-MM-DD.md` 自动生成 |
| 第 3 周 | 02-01 | 接大模型 | OpenAI 兼容接口、messages 角色、prompt、降级 | 日报带中文点评 |
| 第 4 周 | 02-08 | 自动化 | GitHub Actions、Secrets、Agent Skill | 每天自动更新 + 可被 Agent 调用 |

## 第 0 步：开工前准备（1.5–2 小时）

见 [SETUP.md](SETUP.md)。完成后你应该能：

- [ ] `python --version` 显示 3.11+
- [ ] `git --version` 正常，且已配置 `user.name` / `user.email`
- [ ] `git clone` 本仓库后能运行 `python radar.py`（看到「还没有实现」提示即环境通过）

## 第 1 周：抓数据（01-18）

**目标**：完成 `radar.py` 里的三个函数，运行后打印出最近 7 天涨星最快的 10 个 AI/Agent 仓库。

**要学的**

1. Python 最小子集：变量、`list` / `dict`、`for` / `if`、函数、`f-string`
   （和 C/Java 最大不同：用缩进分块，不写大括号和分号）
2. HTTP 基础：GET 请求、URL query 参数、状态码（200 成功 / 403 限额 / 422 参数错）、请求头
3. JSON：`resp.json()` 得到 dict，`data["items"]` 是列表，每项是一个仓库 dict

**任务**

- [ ] `build_query()`：拼出 `created:>YYYY-MM-DD stars:>500 ai OR agent OR llm OR mcp OR skill` 这样的查询串
- [ ] `fetch_repos()`：`requests.get(...)`，解析 `items`，每个仓库只保留 6 个字段
- [ ] `print_table()`：用 f-string 对齐打印 `排名 | 仓库 | 星数 | 语言 | 描述`

**验收标准**

- [ ] `python radar.py` 不报错，输出 10 行，按星数从高到低
- [ ] token 填错或网络失败时，打印清楚的错误信息，而不是一堆 traceback
- [ ] 至少 2 次有意义的 commit（例如 `feat: 完成 build_query`、`feat: 完成抓取与打印`）

**提示**

- 不带 token 也能调 GitHub API，但搜索限额只有 10 次/小时；带 token 是 30 次/分钟
- 调试时先把 `print(resp.status_code)` 和 `print(resp.text[:300])` 打出来，看清 API 到底返回了什么
- 空格和冒号交给 `params` 去编码，不要自己拼 URL

**参考资料**

- GitHub REST API：Search repositories — docs.github.com/rest/search/search#search-repositories
- requests 快速上手 — requests.readthedocs.io

## 第 2 周：写日报（01-25）

**目标**：把抓到的数据渲染成 Markdown 日报，写入 `digest/YYYY-MM-DD.md`，并同步更新 README 的「今日 Top 10」表格。

**要学的**

- `pathlib.Path` 创建目录与写文件（记得 `encoding="utf-8"`）
- f-string 多行模板 / `str.join`
- `datetime.date.today().isoformat()`
- `try/except`：网络失败、字段缺失时不让程序崩

**任务**

- [ ] `render_markdown(repos, today)`：生成一张 Markdown 表格 + 每个项目的详情条目
- [ ] `write_digest(content, today)`：写到 `digest/YYYY-MM-DD.md`，目录不存在就创建
- [ ] 处理空描述（`description` 可能是 `None`）和超长描述（截断到 100 字内）
- [ ] 更新 README：在 `<!-- DIGEST:START -->` 与 `<!-- DIGEST:END -->` 之间替换为最新一期

**验收标准**

- [ ] 本地打开生成的 md 文件排版正常
- [ ] 连续跑两次不会产生重复或损坏内容
- [ ] `git log` 能看到本周提交

## 第 3 周：接大模型（02-01）

**目标**：调用任意 OpenAI 兼容接口（推荐 DeepSeek），为每个项目生成一句中文点评和一句「为什么值得看」。

**要学的**

- `POST` 请求 + JSON body；`messages` 里 `system` 和 `user` 的角色分工
- `temperature`（写点评用 0.3–0.7）、`max_tokens`、返回结构 `choices[0].message.content`
- API Key 放环境变量或 `.env`（**绝不进 git**，`.gitignore` 已忽略 `.env`）
- 降级策略：LLM 调用失败就回退到原始 description，日报照常生成

**任务**

- [ ] `summarize(repo)`：构造 prompt，调用接口，返回两句中文
- [ ] 把 `prompts/summarize.md` 写成可复用的提示词模板
- [ ] 失败重试 1 次；仍失败则使用原始描述
- [ ] 加 `--no-llm` 参数可跳过模型调用

**验收标准**

- [ ] 日报里每个项目都有通顺的中文点评，不编造仓库里没有的信息
- [ ] 故意填错 key 时程序不崩，降级输出
- [ ] 仓库里搜不到任何 key（`git grep sk-` 为空）

## 第 4 周：自动化 + 包装（02-08）

**目标**：GitHub Actions 每天北京时间 08:00 自动跑一次并提交结果；补一个 `SKILL.md` 让 coding agent 能调用这个能力；完善 README。

**要学的**

- GitHub Actions：`.github/workflows/daily.yml` 的 `on` / `jobs` / `steps` / `uses` / `run`
- `cron: "0 0 * * *"`（UTC 0 点 = 北京时间 8 点）
- 仓库 Secrets：Settings → Secrets and variables → Actions，新增 `LLM_API_KEY`
- 自动提交：`permissions: contents: write`，用 `git config` + `git commit` + `git push` 或官方 action
- Agent Skill：`SKILL.md` 的 frontmatter（`name`、`description`）与使用说明

**任务**

- [ ] 新增 `.github/workflows/daily.yml` 并手动触发一次（`workflow_dispatch`）跑通
- [ ] 把 `LLM_API_KEY` 配进 Secrets，确认日志里不泄露
- [ ] 写 `SKILL.md`：说明什么时候该用它、怎么运行、输出在哪
- [ ] 重写 README：徽章、样例日报、快速开始、目录结构

**验收标准**

- [ ] 连续 2 天早上仓库里有新的 `digest/` 提交
- [ ] 新克隆仓库后按 README 三步能跑起来
- [ ] 在任意 coding agent 里说「用 ai-radar 给我今天的日报」能触发

## 不需要学的东西（先划掉）

类 / 继承 / 装饰器 / 异步、数据库、前端框架、Docker、爬虫框架、算法题、机器学习原理。

## 卡住时怎么问

把三样东西贴给助手：**报错全文**、**相关代码**、**你已经试过什么**。这样通常一次就能定位。
