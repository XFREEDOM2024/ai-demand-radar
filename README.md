# AI 细分需求雷达（AI Demand Radar · v2.1）

一个跨行业、持续迭代的 **真实可定制 AI 需求雷达**，聚焦「**场景化 Skill 敲门 + 发散定制交付**」，覆盖三大活跃赛道：

当前共收录 **54 条**精选需求（国内 **46 条** / 海外 **8 条**，已清除不主推的单点轻工具）：
- **传统实业无纸化**：25 条（如屠宰场、养殖场、布草洗涤、搅拌站、定制家具、电镀污水）
- **白领 B 端深工作流**：21 条（如货代单票利润、工程签证证据链、劳务派遣算薪、央厨损耗、产业园公摊催缴、代账协同）
- **个体户实体店铺**：8 条（如干洗店、五金夫妻店、眼镜店、卤味熟食、烟酒茶、电动车维修、鲜花店、婚纱摄影）

> 所有条目均完成**供给反查**、**客户拓展路径（渠道 → 钩子 → 转化）**、**敲门砖 Skill（70% 可复用内核）**与**发散定制范围（30% 专属交付）**拆分。
> 私有行业 Skill **仅在本地开发保存，已通过 `.gitignore` 隔离，不同步至公开仓库**。

## 在线浏览 / 本地使用

- **单文件零依赖网页**：直接打开仓库根目录的 [index.html](index.html)（或 [web/index.html](web/index.html)），支持按三赛道、定制价值分、缺口类型、难度实时筛选，卡片/表格双视图切换、详情抽屉、本地收藏与 CSV/JSON 导出。
- **完整可读文档**：[docs/demands.md](docs/demands.md)

## 目录结构

```text
ai-demand-radar/
├── index.html                # 根目录单文件网页（便于 GitHub Pages 直接托管）
├── data/
│   └── demands.json          # 单一数据源（54 条，含赛道/定制分/客单价/Skill/定制范围/获客路径）
├── docs/
│   ├── demands.md            # 自动生成的完整 Markdown 需求文档
│   └── top3-deep-dive.md     # 早期国内需求深度拆解留档
├── scripts/
│   ├── build.py              # 一键从 JSON 同步生成 Markdown 与网页
│   └── template.html         # 交互式雷达网页模板（零外部依赖，沙盒兼容）
└── web/
    └── index.html            # 自动构建的网页副本
```

## 日常扩容用法

1. 按「**工作流够深 + 定制壁垒高 + 真实供给反查**」标准挖掘新场景，拒绝单点小工具，追加到 [data/demands.json](data/demands.json)。
2. 运行同步构建命令：
   ```bash
   python3 scripts/build.py
   cp web/index.html index.html
   ```
3. 提交并推送（注意 `.gitignore` 已拦截 `.agents/skills/`、`skills/` 等本地私有目录）。
