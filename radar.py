"""AI 前沿雷达 · v0.1（第 1 周骨架）

任务：调用 GitHub Search API，找出最近 7 天里涨星最快的 AI / Agent 项目，
打印出 Top 10。

用法：
    python radar.py
"""

from __future__ import annotations

import os
import sys
from datetime import date, timedelta

import requests

GITHUB_SEARCH_API = "https://api.github.com/search/repositories"

# 想关注的方向：查询里会把这些关键词用 OR 连起来
KEYWORDS = ("ai", "agent", "llm", "mcp", "skill")

# 只看最近 7 天新建、且星数超过这个门槛的仓库（可按需调整）
MIN_STARS = 500
DAYS = 7
TOP_N = 10


def build_query(today: date | None = None) -> str:
    """拼出 GitHub Search API 的 q 查询串。

    目标格式：created:>YYYY-MM-DD stars:>N 关键词1 OR 关键词2 OR ...
    例：created:>2026-12-20 stars:>500 ai OR agent OR llm OR mcp OR skill

    提示：
    - 用 today - timedelta(days=DAYS) 得到起始日期，再 .isoformat() 转成 YYYY-MM-DD
    - " OR ".join(KEYWORDS) 可以把关键词连起来
    """
    # TODO(第 1 周): 返回拼好的查询串
    raise NotImplementedError("请完成 build_query()")


def fetch_repos(query: str, limit: int = TOP_N, token: str | None = None) -> list[dict]:
    """调用 Search API，返回按星数降序的前 limit 个仓库（精简后的 dict 列表）。

    每个仓库只保留这些字段：
        full_name / stars / language / url / description / created_at

    提示：
    - GET GITHUB_SEARCH_API，params={"q": query, "sort": "stars", "order": "desc", "per_page": limit}
    - 有 token 就带请求头 Authorization: Bearer <token>（没有也能跑，只是限额低）
    - 先检查 resp.status_code；出错时打印状态码和返回内容前几百字，别直接崩
    - 返回的 JSON 里，仓库列表在 data["items"]
    """
    # TODO(第 1 周): 实现这个函数
    raise NotImplementedError("请完成 fetch_repos()")


def print_table(repos: list[dict]) -> None:
    """把结果打印成一张对齐的文本表格。

    建议列：排名 | 仓库 | 星数 | 语言 | 描述（描述截断到 60 字以内）
    提示：f-string 支持对齐，如 f"{name:<38}" 左对齐、f"{stars:>7,}" 右对齐并加千分位。
    """
    # TODO(第 1 周): 实现这个函数
    raise NotImplementedError("请完成 print_table()")


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN")  # 没有也没关系
    query = build_query()
    print(f"查询：{query}\n")
    repos = fetch_repos(query, token=token)
    print_table(repos)


if __name__ == "__main__":
    try:
        main()
    except NotImplementedError as e:
        print(f"还没有实现：{e}", file=sys.stderr)
        sys.exit(1)
