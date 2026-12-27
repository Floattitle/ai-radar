<div align="center">

# 📡 AI 前沿雷达 · ai-radar

**每天自动发现 GitHub 上正在变热的 AI / Agent 项目，用中文告诉你今天值得看什么。**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-building-orange.svg)](docs/ROADMAP.md)

</div>

## ✨ 这是什么

`ai-radar` 是一个用 Python 写的小 Agent：

1. 调用 GitHub Search API，找出最近 7 天里涨星最快的 AI / Agent 相关仓库
2. 交给大模型，用一两句中文说清「它是什么、为什么值得看」
3. 生成当天的 Markdown 日报，自动提交回本仓库

> 目标不是做一个「大而全」的产品，而是用一个小而完整的项目，把
> **Python → HTTP API → LLM 调用 → GitHub Actions 自动化** 这条链路走通一遍。

## 🗺️ 路线图

| 周次 | 日期 | 目标 | 状态 |
|---|---|---|---|
| 第 1 周 | 2027-01-18 | 抓数据：调 GitHub Search API，打印 Top 10 | ⏳ 待开始 |
| 第 2 周 | 2027-01-25 | 写日报：渲染 Markdown 并写入 `digest/` | ⏳ 待开始 |
| 第 3 周 | 2027-02-01 | 接大模型：生成中文点评 | ⏳ 待开始 |
| 第 4 周 | 2027-02-08 | 自动化：GitHub Actions 定时运行 + Agent Skill | ⏳ 待开始 |

每周任务卡、知识点与验收标准见 [docs/ROADMAP.md](docs/ROADMAP.md)，
开工前环境准备见 [docs/SETUP.md](docs/SETUP.md)。

## 🚀 快速开始

```bash
git clone https://github.com/Floattitle/ai-radar.git
cd ai-radar
python -m venv .venv
.venv\Scripts\activate        # Windows；macOS/Linux 用 source .venv/bin/activate
pip install -r requirements.txt
python radar.py
```

> 第 1 周代码尚未实现，运行会提示「还没有实现」，属正常现象。

## 📁 目录结构

```text
ai-radar/
├── radar.py            # 主程序（第 1 周在这里写代码）
├── requirements.txt    # 依赖：requests
├── prompts/            # 第 3 周：大模型提示词模板
├── digest/             # 第 2 周起：每天自动生成的日报
└── docs/
    ├── ROADMAP.md      # 4 周路线与每周任务卡
    └── SETUP.md        # 开工前环境准备清单
```

## 📄 License

[MIT](LICENSE)
