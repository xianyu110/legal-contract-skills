#!/usr/bin/env python3
"""合同两版本地逐条差异比对；可选调用 TryAllAPI 做语义级复核。

用法：
    python scripts/contract_diff.py old.txt new.txt
    export TRYALLAPI_KEY="你的密钥"
    python scripts/contract_diff.py old.txt new.txt --review --model claude-opus-5-6

不传 --review 时不发起任何网络请求。输出不构成法律意见，须由执业律师复核。
"""
import argparse
import difflib
import os
import re

CLAUSE = re.compile(r"(?:^|\n)\s*(第[一二三四五六七八九十百\d]+条|\d+(?:\.\d+)*\s*[、.．]|\([一二三四五六七八九十\d]+\))")


def split_clauses(text):
    parts = CLAUSE.split(text)
    out = []
    for i in range(1, len(parts) - 1, 2):
        out.append((parts[i].strip(), parts[i + 1].strip()))
    if not out and text.strip():
        out.append(("全文", text.strip()))
    return out


def local_diff(old_text, new_text):
    old = dict(split_clauses(old_text))
    new = dict(split_clauses(new_text))
    keys = list(dict.fromkeys(list(old) + list(new)))
    changed = []
    for k in keys:
        a, b = old.get(k, ""), new.get(k, "")
        if a != b:
            changed.append((k, a, b))
    return old, new, changed


def review(changed, model):
    from openai import OpenAI
    key = os.environ.get("TRYALLAPI_KEY")
    if not key:
        raise SystemExit("--review 需要设置 TRYALLAPI_KEY")
    client = OpenAI(api_key=key, base_url=os.environ.get("TRYALLAPI_BASE_URL", "https://tryallapi.com/v1"))
    body = "\n\n".join(
        f"[{k}]\n旧：{a or '（无）'}\n新：{b or '（无）'}" for k, a, b in changed
    )[:40000]
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "你是合同审阅助手。仅依据给出的差异输出表格：[条款号|差异类型|影响|风险等级|需人工确认点]，只引用原文，不臆测，不给出法律结论。"},
            {"role": "user", "content": body},
        ],
    )
    return resp.choices[0].message.content


def main():
    p = argparse.ArgumentParser()
    p.add_argument("old")
    p.add_argument("new")
    p.add_argument("--review", action="store_true")
    p.add_argument("--model", default="claude-opus-5-6")
    a = p.parse_args()
    old_text = open(a.old, encoding="utf-8").read()
    new_text = open(a.new, encoding="utf-8").read()
    _, _, changed = local_diff(old_text, new_text)
    print(f"条款数（旧/新）：{len(split_clauses(old_text))} / {len(split_clauses(new_text))}，实质差异：{len(changed)} 条")
    for k, before, after in changed:
        print(f"\n=== {k} ===")
        for line in difflib.unified_diff(before.splitlines(), after.splitlines(), fromfile="old", tofile="new", lineterm=""):
            print(line)
    if a.review:
        if not changed:
            print("无差异，跳过模型复核。")
            return
        print("\n=== 模型语义复核 ===")
        print(review(changed, a.model))
        print("\n参考：https://xianyu110.github.io/tryallapi-hub/models/" + a.model + ".html")


if __name__ == "__main__":
    main()
