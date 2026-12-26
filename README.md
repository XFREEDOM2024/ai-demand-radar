# AI 细分需求雷达（AI Demand Radar）

一个跨行业、持续迭代的 **真实细分 AI 需求库**，专注挖掘「几乎空白 / 太贵太重 / 缝隙搬砖」且适合 AI 降维解决的长尾痛点。当前共收录 **50 条**（国内 **38 条** / 海外 **12 条**），每条均已完成**供给反查**并附带可直接执行的**客户拓展路径（渠道 → 钩子 → 转化）**。

## 在线浏览 / 本地使用

- **单文件零依赖网页**：直接下载或打开仓库根目录的 [index.html](index.html)（或 [web/index.html](web/index.html)），支持实时搜索、多维标签筛选、卡片/表格双视图切换、详情抽屉、本地收藏与 CSV/JSON 导出。
- **完整可读文档**：[docs/demands.md](docs/demands.md)
- **国内 Top 3 深度 MVP 与变现拆解**：[docs/top3-deep-dive.md](docs/top3-deep-dive.md)

## 目录结构

```text
ai-demand-radar/
├── index.html                # 根目录单文件网页（便于 GitHub Pages 直接托管）
├── data/
│   └── demands.json          # 单一数据源（50 条：国内 38 + 海外 12，含获客拓展字段）
├── docs/
│   ├── demands.md            # 自动生成的完整 Markdown 需求文档
│   └── top3-deep-dive.md     # 国内 Top 3 需求的深度 MVP 与变现拆解
├── scripts/
│   ├── build.py              # 一键从 JSON 同步生成 Markdown 与网页
│   └── template.html         # 交互式雷达网页模板（零外部依赖）
└── web/
    └── index.html            # 自动构建的网页副本
```

## 日常扩容用法

1. 按「痛点句式 → 提取四元组 → 供给反查 → 获客拓展（渠道/钩子/转化）」的方法挖到新需求后，追加到 [data/demands.json](data/demands.json)。
2. 运行同步构建命令：
   ```bash
   python3 scripts/build.py
   cp web/index.html index.html
   ```
3. 提交并推送，文档与网页同步更新。

## 核心发现：三大黄金缝隙

- **输入端脏**：手写拍照单、方言语音、满手油污不便打字、散装 PDF/微信聊天记录。
- **输出端翻译**：把专业行话/晦涩报价单/复杂账目，翻译成外行看得懂、信得过的透明卡片。
- **合规留痕端**：飞检台账、反向开票五流、标书国标有效性、专利交底书验货、跨境合规标签——付费意愿最硬。
