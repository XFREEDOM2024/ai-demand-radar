#!/usr/bin/env python3
"""从 data/demands.json 一键生成 docs/demands.md 与 web/index.html（以及可选同步 Artifact）"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(ROOT, "data", "demands.json")
MD_PATH = os.path.join(ROOT, "docs", "demands.md")
HTML_TEMPLATE_PATH = os.path.join(ROOT, "scripts", "template.html")
HTML_OUT_PATH = os.path.join(ROOT, "web", "index.html")


def build_markdown(items):
    total = len(items)
    cn_count = sum(1 for x in items if x["market"] == "国内")
    ov_count = sum(1 for x in items if x["market"] == "海外")
    blank_count = sum(1 for x in items if x["supplyGapType"] == "几乎空白")

    lines = [
        "# AI 细分需求雷达库",
        "",
        f"> 当前共收录 **{total}** 条经过供给反查的真实细分需求：国内 **{cn_count}** 条（主攻）、海外 **{ov_count}** 条（可本地化参考）；其中「几乎空白」**{blank_count}** 条。",
        "> 统一数据源：[demands.json](../data/demands.json)（新增条目后运行 `python3 scripts/build.py` 即可同步更新文档与网页）",
        "",
        "## 一、 跨行业三大黄金缝隙规律",
        "",
        "1. **输入端脏**：手写拍照单、方言语音、满手油污不便打字、五花八门的微信聊天记录/PDF/扫描件。",
        "2. **输出端翻译**：把专业行话/晦涩报价单/复杂账目，翻译成给外行（业主、车主、宠主、家长、客户）看得懂、信得过的透明卡片。",
        "3. **合规留痕端**：飞检台账、反向开票五流、业委会法定双渠道公示、标书国标有效性——**怕罚钱、怕废标、怕被告**的需求付费意愿最硬。",
        "",
    ]

    batches = [
        ("国内每日增量", "## 二、 国内每日增量（持续挖掘）"),
        ("国内高频办公/B端", "## 三、 国内高频办公 / B 端需求"),
        ("国内冷门线下/B端", "## 四、 国内冷门线下 / 传统 B 端需求"),
        ("国内超细分领域", "## 五、 国内超细分领域需求"),
        ("海外跨行业", "## 六、 海外跨行业需求（可本地化参考）"),
    ]

    for batch_name, heading in batches:
        subset = [x for x in items if x["batch"] == batch_name]
        if not subset:
            continue
        lines.append(f"{heading}（{len(subset)} 条）")
        lines.append("")
        lines.append("| ID | 需求名称 | 行业 / 角色 | 缺口类型 | 缝隙规律 | 变现 | 难度 | 推荐形态 | 来源 |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |")
        for x in subset:
            src = " · ".join(f"[{s['label']}]({s['url']})" for s in x["sources"])
            lines.append(
                f"| `{x['id']}` | **{x['title']}** | {x['industry']} / {x['role']} | {x['supplyGapType']} | {x['gapPattern']} | {x['monetizationScore']}/5 | {x['difficulty']} | {x['mvpForm']} | {src} |"
            )
        lines.append("")
        for x in subset:
            src = " · ".join(f"[{s['label']}]({s['url']})" for s in x["sources"])
            lines.append(f"### `{x['id']}` {x['title']}")
            lines.append(f"- **行业与角色**：{x['industry']} · {x['role']}")
            lines.append(f"- **痛点现状**：{x['painPoint']}")
            lines.append(f"- **供给反查**：`{x['supplyGapType']}` — {x['supplyStatus']}")
            lines.append(f"- **AI 切入方式**：{x['aiSolution']}")
            if x.get("acquisition"):
                lines.append(f"- **如何拓展客户**：{x['acquisition']}")
            lines.append(
                f"- **评估**：变现潜力 **{x['monetizationScore']}/5** · 实现难度 **{x['difficulty']}** · 推荐形态 `{x['mvpForm']}` · 来源：{src}"
            )
            lines.append("")

    os.makedirs(os.path.dirname(MD_PATH), exist_ok=True)
    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Generated {MD_PATH} ({total} items)")


def build_html(items, extra_out=None):
    if not os.path.exists(HTML_TEMPLATE_PATH):
        print("Template not found, skipping HTML build.")
        return
    with open(HTML_TEMPLATE_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()
    data_json = json.dumps(items, ensure_ascii=False, indent=2)
    html = tpl.replace("__DEMANDS_DATA_JSON__", data_json)
    os.makedirs(os.path.dirname(HTML_OUT_PATH), exist_ok=True)
    with open(HTML_OUT_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated {HTML_OUT_PATH}")
    if extra_out:
        os.makedirs(os.path.dirname(extra_out), exist_ok=True)
        with open(extra_out, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Synced artifact {extra_out}")


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        items = json.load(f)
    build_markdown(items)
    extra = sys.argv[1] if len(sys.argv) > 1 else None
    build_html(items, extra)


if __name__ == "__main__":
    main()
