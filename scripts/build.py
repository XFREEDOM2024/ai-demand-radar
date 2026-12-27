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
    trad_count = sum(1 for x in items if x.get("track") == "传统实业无纸化")
    office_count = sum(1 for x in items if x.get("track") == "白领B端深工作流")
    shop_count = sum(1 for x in items if x.get("track") == "个体户实体店铺")
    custom5_count = sum(1 for x in items if x.get("customScore", 0) >= 5)

    lines = [
        "# AI 细分需求雷达库（v2.1 · 三线定制导向）",
        "",
        f"> 当前共收录 **{total}** 条精选可定制需求：国内 **{cn_count}** 条（主攻）、海外 **{ov_count}** 条（参考）。",
        f"> 三线分布：**传统实业无纸化 {trad_count} 条** · **白领 B 端深工作流 {office_count} 条** · **个体户实体店铺 {shop_count} 条**；其中「**定制分 5 / 高客单**」**{custom5_count}** 条（已清除不主推的单点轻工具）。",
        "> 统一数据源：[demands.json](../data/demands.json)（更新后运行 `python3 scripts/build.py && cp web/index.html index.html` 同步文档与网页）",
        "",
        "## 一、 筛单标准：拒绝单点小工具，聚焦「小切口 Skill + 发散定制」",
        "",
        "1. **工作流够深 / 可发散**：大场景覆盖多角色闭环；个体户小店允许从极小痛点切入，发散定制出防扯皮、挂账、复购、毛利损耗一体化方案。",
        "2. **定制壁垒高**：各家客户的表格、单价/返费/折旧公式、合规批复、微信与门店习惯各异，通用 SaaS 难贴合。",
        "3. **三线并进**：**传统实业无纸化**（屠宰场、养殖场、布草洗涤、搅拌站等）+ **白领 B 端深工作流**（货代单票利润、工程签证、劳务派遣、央厨、产业园、代账等）+ **个体户实体店铺**（干洗、五金、眼镜、卤味熟食、烟酒茶、电动车维修、花店、婚纱摄影等）。",
        "4. **隐私约定**：后续开发的行业 Skill **仅本地/私有保存，不同步至公开 GitHub 仓库**。",
        "",
    ]

    batches = [
        ("深度定制场景", "## 二、 深度定制场景（传统实业 + 白领 B 端）"),
        ("个体户实体店铺", "## 三、 个体户实体店铺（小切口发散定制）"),
        ("国内每日增量", "## 四、 国内每日增量（持续挖掘）"),
        ("国内冷门线下/B端", "## 五、 国内冷门线下 / 传统 B 端需求"),
        ("国内高频办公/B端", "## 六、 国内高频办公 / B 端需求"),
        ("国内超细分领域", "## 七、 国内超细分领域需求"),
        ("海外跨行业", "## 八、 海外跨行业需求（可本地化参考）"),
    ]

    for batch_name, heading in batches:
        subset = [x for x in items if x["batch"] == batch_name]
        if not subset:
            continue
        subset.sort(key=lambda z: (-z.get("customScore", 0), -z.get("monetizationScore", 0), z["id"]))
        lines.append(f"{heading}（{len(subset)} 条）")
        lines.append("")
        lines.append("| ID | 需求名称 | 赛道 | 行业 | 定制分 | 参考客单 | 难度 | 缺口 | 来源 |")
        lines.append("| :--- | :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |")
        for x in subset:
            src = " · ".join(f"[{s['label']}]({s['url']})" for s in x["sources"])
            lines.append(
                f"| `{x['id']}` | **{x['title']}** | {x.get('track','-')} | {x['industry']} | {x.get('customScore','-')}/5 | {x.get('ticketRange','-')} | {x['difficulty']} | {x['supplyGapType']} | {src} |"
            )
        lines.append("")
        for x in subset:
            src = " · ".join(f"[{s['label']}]({s['url']})" for s in x["sources"])
            lines.append(f"### `{x['id']}` {x['title']}")
            lines.append(f"- **赛道与角色**：`{x.get('track','-')}` · {x['industry']} · {x['role']}")
            lines.append(f"- **痛点现状**：{x['painPoint']}")
            lines.append(f"- **供给反查**：`{x['supplyGapType']}` — {x['supplyStatus']}")
            lines.append(f"- **整体方案**：{x['aiSolution']}")
            if x.get("entrySkill"):
                lines.append(f"- **敲门砖 Skill（70% 可复用内核）**：{x['entrySkill']}")
            if x.get("customScope"):
                lines.append(f"- **接单后深化定制（30% 高客单交付）**：{x['customScope']}")
            if x.get("acquisition"):
                lines.append(f"- **如何拓展客户**：{x['acquisition']}")
            lines.append(
                f"- **评估**：定制价值 **{x.get('customScore','-')}/5** · 参考客单 `{x.get('ticketRange','-')}` · 变现 **{x['monetizationScore']}/5** · 难度 **{x['difficulty']}** · 形态 `{x['mvpForm']}` · 来源：{src}"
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
