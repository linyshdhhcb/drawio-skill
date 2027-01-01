# Draw.io Skill

用自然语言创建、修改和检查 draw.io 技术插图。图库收录 **78 套示例**，每套都配有 **PNG 预览**和**可编辑的 .drawio 源文件**，可单独下载，也可让支持 Skill 的助手参考构图。

[安装](#安装) · [快速开始](#快速开始) · [5 张 synchronized 流程图](#synchronized-锁升级机制) · [YouTube 架构示例](#youtube) · [美团外卖两版对比](#美团外卖整体技术架构) · [7 套复杂架构图](#复杂架构图) · [51 套专题图](#专题图库) · [14 套基础图](references/gallery.md) · [选图指南](references/patterns.md) · [命令行工具](#命令行工具)

## 安装

安装好 Node.js 和 Git 后，在项目目录中使用 [Skills CLI](https://github.com/vercel-labs/skills) 从 GitHub 安装：

```bash
npx skills add linyshdhhcb/drawio-skill
```

按提示选择助手和安装范围。也可以直接指定目标，以下命令任选一条。

```bash
# Codex，当前项目
npx skills add linyshdhhcb/drawio-skill -a codex -y

# Claude Code，当前项目
npx skills add linyshdhhcb/drawio-skill -a claude-code -y
```

希望所有项目共用时，在对应命令末尾加 `-g`。安装后新建会话，点名使用 `drawio-skill`。图库检索和结构检查需要 Python 3，导出 PNG 还需 draw.io 桌面版，详见[环境配置](references/platform-environments.md)。

## 快速开始

也可以直接用 [diagrams.net](https://app.diagrams.net/) 打开图库中的源文件。

例如，要解释同一套 RAG 系统的两个不同问题，可以这样提问。

> 用 drawio-skill 参考图 130，画关键词检索和向量检索的交集。两路分别召回 60 和 45 篇，重复 15 篇。标出各自独有的数量和去重总数，交付 .drawio 和 PNG。

> 再参考图 147，对齐召回、重排、生成三个阶段的预期和实际结果。正确文档已召回，但重排后被移除。突出第一次偏差，沿用上一张图的配色。

## 根据意图选择参考图

同样是锁升级，画流程图优先看判断分支，画状态图看状态转换，画时序图看线程交互。[选图与复核指南](references/routing.md) 说明如何查看 PNG、核对 XML 和检查观察记录。脚本在本地运行，按关键词推荐候选，视觉判断由执行者完成。

```bash
python -X utf8 scripts/reference_router.py "synchronized 锁升级流程图"
python -X utf8 scripts/reference_router.py --check
```

## synchronized 锁升级机制

以 **OpenJDK 8u402-b06 的 HotSpot x86-64 模板解释器**为例。先从第 1 张沿加锁路径阅读，再按需展开偏向撤销、监视器竞争和退出。第 5 张用一次可能的线程交错解释膨胀与获得锁的区别。该时序由源码推演，未采集运行时日志。

[逐图源码与行号](references/jvm/sources.md) · [参考图匹配规则](references/routing.md#jvm)

### 1. 加锁主流程

[![加锁主流程](references/jvm/sync8-01.png)](references/jvm/sync8-01.png)

[高清 PNG](references/jvm/sync8-01.png) · [可编辑源文件](references/jvm/sync8-01.drawio) · `sync8-01`

### 2. 偏向检查、撤销与批量重偏向

[![偏向检查、撤销与批量重偏向](references/jvm/sync8-02.png)](references/jvm/sync8-02.png)

[高清 PNG](references/jvm/sync8-02.png) · [可编辑源文件](references/jvm/sync8-02.drawio) · `sync8-02`

### 3. 锁膨胀与监视器竞争

[![锁膨胀与监视器竞争](references/jvm/sync8-03.png)](references/jvm/sync8-03.png)

[高清 PNG](references/jvm/sync8-03.png) · [可编辑源文件](references/jvm/sync8-03.drawio) · `sync8-03`

### 4. 解锁、等待通知与监视器回收

[![解锁、等待通知与监视器回收](references/jvm/sync8-04.png)](references/jvm/sync8-04.png)

[高清 PNG](references/jvm/sync8-04.png) · [可编辑源文件](references/jvm/sync8-04.drawio) · `sync8-04`

### 5. T2 发起膨胀时，T1 为什么仍持锁？

[![T2 发起膨胀时，T1 为什么仍持锁？](references/jvm/sync8-05.png)](references/jvm/sync8-05.png)

[高清 PNG](references/jvm/sync8-05.png) · [可编辑源文件](references/jvm/sync8-05.drawio) · `sync8-05`

## 技术制图方法

[从技术问题到图纸](references/technical-drawing.md) 介绍视图选择、两版草排、节点排序与连线标注。可用 [双层排序工具](scripts/order_rank.py) 比较不同节点顺序的交叉数。

[订单重复投递示例](references/outbox.png) · [可编辑源文件](references/outbox.drawio)

## 复杂架构图

下面七张图展示视频生命周期、外卖交易与调度、履约协作、并行任务、业务分层和部署边界。点击图片查看原图，或打开 [布局与图标指南](references/architecture.md) 了解如何选择画布比例、分组和走线。

### YouTube

**从上传到播放，视频文件和播放信息分别走哪条路？** 跟随示例视频 V17，沿上方绿色路径看原片如何转成多种清晰度的分片，再从左下方的搜索或首页推荐出发，看播放器如何取得播放地址。两条路径在右侧播放器汇合。

[![YouTube 技术架构示意图，展示视频转码、边缘缓存、推荐、播放与观看反馈，附直播和版权匹配详图](references/architecture/youtube.png)](references/architecture/youtube.png)

[高清 PNG · 3476 × 3396](references/architecture/youtube.png) · [可编辑源文件](references/architecture/youtube.drawio)

这张教学图综合了 [YouTube 转码基础设施](https://blog.youtube/inside-youtube/new-era-video-infrastructure/)、[Google 边缘缓存](https://peering.google.com/static/js/site/modules/pages/infrastructure.html)、[推荐系统论文](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/)、[直播接入](https://developers.google.com/youtube/data/live/guides/ingestion-protocol-comparison)与 [Content ID](https://support.google.com/youtube/answer/2797370) 的公开资料。图中服务边界、字段和连接关系为示意，未经 YouTube 官方确认。

### 美团外卖整体技术架构

两版保留了相同的 43 条连线。先看缩略图，比较交易核心和即时调度是否容易定位。再点击图片放大，沿订单 A17 追踪骑手 K52 如何在原有订单 B 的路线中插入两个新站点。

| 第三版 · 业务拓扑 | 第四版 · 视觉分层 |
|:---:|:---:|
| [![第三版美团外卖架构图，按业务依赖排列服务](references/architecture/waimai-v3.png)](references/architecture/waimai-v3.png) | [![第四版美团外卖架构图，突出交易和调度边界](references/architecture/waimai-depth.png)](references/architecture/waimai-depth.png) |
| 细框区分模块，黄色标出新增取送点 | 区域底色区分职责，粗框和标题带突出核心系统 |
| [高清 PNG · 4294 × 2938](references/architecture/waimai-v3.png) · [第三版源文件](references/architecture/waimai-v3.drawio) | [高清 PNG · 4334 × 2938](references/architecture/waimai-depth.png) · [第四版源文件](references/architecture/waimai-depth.drawio) |

[查看视觉层次检查方法](references/presentation-polish.md#视觉层次) · [查看取餐交接细节](#外卖履约与派单)

本图参考美团技术团队的[订单中心演进](https://tech.meituan.com/2016/09/09/mt-waimai-order-evolution.html)、[向量检索](https://tech.meituan.com/2024/04/11/GPU-Vector-Retrieval-System-Practice.html)、[配送预估](https://tech.meituan.com/2018/12/13/machine-learning-in-distribution-practice.html)与[订单分配研究](https://tech.meituan.com/2024/07/26/KDD-2024.html)。服务边界、订单编号和插单路线为教学示意，非官方现网拓扑。

### 外卖履约与派单

共用刻度比较备餐和骑手到店时间，单独展开派单候选表。图标标记角色和交接事件。时间与筛选规则为教学假设。

[![外卖订单的备餐、派单与取餐交接](references/architecture/dispatch.png)](references/architecture/dispatch.png)

[高清 PNG](references/architecture/dispatch.png) · [可编辑源文件](references/architecture/dispatch.drawio)

### 视频处理平台

从左向右追踪一次上传。转码、封面和字幕各有独立队列与执行资源，三条路径在发布前汇合。底部列出各分支共用的运行规则。

[![视频处理平台的任务队列、并行执行池和发布条件](references/architecture/media.png)](references/architecture/media.png)

[高清 PNG · 2579 × 1142](references/architecture/media.png) · [可编辑源文件](references/architecture/media.drawio)

### 商品搜索系统

左侧按职责分层，右侧展示离线构建过程。从右下角向上读，可以看到原始数据如何经过清洗、构建和校验，最终更新在线索引。

[![商品搜索系统的在线服务层与离线索引构建流程](references/architecture/search.png)](references/architecture/search.png)

[高清 PNG · 1827 × 2214](references/architecture/search.png) · [可编辑源文件](references/architecture/search.drawio)

### AWS 双可用区订单服务

沿实线追踪请求如何从负载均衡器到达两个可用区的 ECS 任务，再经 Aurora 集群端点写入数据库。橙色虚线标出备用实例提升后的写入路径。

[![AWS 双可用区内的订单服务与 Aurora 故障切换路径](references/architecture/zones.png)](references/architecture/zones.png)

[高清 PNG · 1964 × 1868](references/architecture/zones.png) · [可编辑源文件](references/architecture/zones.drawio)

## 专题图库

[算法与交互](#算法与交互) · [结构与状态](#结构与状态) · [性能与数据](#性能与数据) · [工程系统](#工程系统) · [实验与智能系统](#实验与智能系统)

点击分组总览可放大。下方链接与图中位置一一对应，点击题名查看原图，点击「源文件」获取可编辑版本。示例数据用于说明画法。

### 算法与交互

**98–109 · 12 张**　从一次查询、一次交换或一条消息出发，追踪计算过程。

[![算法与交互专题图 98 至 109](references/overview-98.png)](references/overview-98.png)

| [98 生活类比](references/plates/098.png) · [源文件](references/plates/098.drawio) | [99 二分查找](references/plates/099.png) · [源文件](references/plates/099.drawio) | [100 代码与内存](references/plates/100.png) · [源文件](references/plates/100.drawio) |
|---|---|---|
| [101 C4 渐进放大](references/plates/101.png) · [源文件](references/plates/101.drawio) | [102 TCP 重传](references/plates/102.png) · [源文件](references/plates/102.drawio) | [103 Git 合并](references/plates/103.png) · [源文件](references/plates/103.drawio) |
| [104 排序行为](references/plates/104.png) · [源文件](references/plates/104.drawio) | [105 Attention 计算](references/plates/105.png) · [源文件](references/plates/105.drawio) | [106 技术选型](references/plates/106.png) · [源文件](references/plates/106.drawio) |
| [107 DNS 路径](references/plates/107.png) · [源文件](references/plates/107.drawio) | [108 逻辑时钟](references/plates/108.png) · [源文件](references/plates/108.drawio) | [109 关联强度](references/plates/109.png) · [源文件](references/plates/109.drawio) |

[返回分类](#专题图库)

### 结构与状态

**110–121 · 12 张**　用剖面、状态转换和局部展开解释系统内部发生的变化。

[![结构与状态专题图 110 至 121](references/overview-110.png)](references/overview-110.png)

| [110 生命周期](references/plates/110.png) · [源文件](references/plates/110.drawio) | [111 代入推演](references/plates/111.png) · [源文件](references/plates/111.drawio) | [112 逻辑与物理](references/plates/112.png) · [源文件](references/plates/112.drawio) |
|---|---|---|
| [113 输入与输出](references/plates/113.png) · [源文件](references/plates/113.drawio) | [114 剖面](references/plates/114.png) · [源文件](references/plates/114.drawio) | [115 系统全景](references/plates/115.png) · [源文件](references/plates/115.drawio) |
| [116 封装](references/plates/116.png) · [源文件](references/plates/116.drawio) | [117 有限状态机](references/plates/117.png) · [源文件](references/plates/117.drawio) | [118 对话](references/plates/118.png) · [源文件](references/plates/118.drawio) |
| [119 环形空间](references/plates/119.png) · [源文件](references/plates/119.drawio) | [120 局部影响](references/plates/120.png) · [源文件](references/plates/120.drawio) | [121 感受野](references/plates/121.png) · [源文件](references/plates/121.drawio) |

[返回分类](#专题图库)

### 性能与数据

**122–130 · 9 张**　比较分布、容量、边界和权衡，先看单位、图例与样本口径。

[![性能与数据专题图 122 至 130](references/overview-122.png)](references/overview-122.png)

| [122 性能边界](references/plates/122.png) · [源文件](references/plates/122.drawio) | [123 热力图](references/plates/123.png) · [源文件](references/plates/123.drawio) | [124 差异火焰图](references/plates/124.png) · [源文件](references/plates/124.drawio) |
|---|---|---|
| [125 矩形树图](references/plates/125.png) · [源文件](references/plates/125.drawio) | [126 嵌入投影](references/plates/126.png) · [源文件](references/plates/126.drawio) | [127 权衡](references/plates/127.png) · [源文件](references/plates/127.drawio) |
| [128 条件矩阵](references/plates/128.png) · [源文件](references/plates/128.drawio) | [129 缺失与恢复](references/plates/129.png) · [源文件](references/plates/129.drawio) | [130 集合关系](references/plates/130.png) · [源文件](references/plates/130.drawio) |

[返回分类](#专题图库)

### 工程系统

**131–139 · 9 张**　沿着数据流、控制指令和确认路径读懂组件分工。

[![工程系统专题图 131 至 139](references/overview-131.png)](references/overview-131.png)

| [131 Redis 架构](references/plates/131.png) · [源文件](references/plates/131.drawio) | [132 节点迁移](references/plates/132.png) · [源文件](references/plates/132.drawio) | [133 使用现状](references/plates/133.png) · [源文件](references/plates/133.drawio) |
|---|---|---|
| [134 流批一体](references/plates/134.png) · [源文件](references/plates/134.drawio) | [135 数据状态](references/plates/135.png) · [源文件](references/plates/135.drawio) | [136 定时调度](references/plates/136.png) · [源文件](references/plates/136.drawio) |
| [137 写入链路](references/plates/137.png) · [源文件](references/plates/137.drawio) | [138 AI 评审](references/plates/138.png) · [源文件](references/plates/138.drawio) | [139 方案演进](references/plates/139.png) · [源文件](references/plates/139.drawio) |

[返回分类](#专题图库)

### 实验与智能系统

**140–148 · 9 张**　对照实验结果，追踪模型的输入、反馈和错误来源。

[![实验与智能系统专题图 140 至 148](references/overview-140.png)](references/overview-140.png)

| [140 实验验证](references/plates/140.png) · [源文件](references/plates/140.drawio) | [141 循环到图探索](references/plates/141.png) · [源文件](references/plates/141.drawio) | [142 Agent 记忆](references/plates/142.png) · [源文件](references/plates/142.drawio) |
|---|---|---|
| [143 动态 Mask](references/plates/143.png) · [源文件](references/plates/143.drawio) | [144 混合注意力](references/plates/144.png) · [源文件](references/plates/144.drawio) | [145 自我纠错](references/plates/145.png) · [源文件](references/plates/145.drawio) |
| [146 模拟环境](references/plates/146.png) · [源文件](references/plates/146.drawio) | [147 RAG 错例](references/plates/147.png) · [源文件](references/plates/147.drawio) | [148 RAG 归因](references/plates/148.png) · [源文件](references/plates/148.drawio) |

[返回分类](#专题图库)

## 基础图库

[14 套基础图及源文件](references/gallery.md) 覆盖地址映射、缓存淘汰、并发时序、索引扫描、报文拆解等常用构图。

<details>
<summary>展开基础图库总览</summary>

![14 套基础图](references/atlas.png)

</details>

## 命令行工具

在仓库根目录运行以下命令。文件检查需要 Python 3，PNG 导出另需 Bash 和 draw.io 桌面版。各平台路径与环境变量见[环境配置](references/platform-environments.md)。

```bash
# 查看页结构与指定页的 XML
python scripts/drawio_tools.py summary references/plates/147.drawio
python scripts/drawio_tools.py dump references/plates/147.drawio --page 0

# 将压缩页展开到新文件，保留原文件
python scripts/drawio_tools.py normalize input.drawio --output editable.drawio

# 检查节点重叠、连线交叉和穿过节点的路径
python scripts/drawio_tools.py lint editable.drawio

# 导出 PNG
bash scripts/convert-drawio-to-png.sh editable.drawio

# 搜索 AWS 图标
python scripts/find_aws_icon.py ecs
```

图表中的独立刻度线、引线和实色背景可能触发警告。请结合实际渲染检查文字、箭头和对比度，详见[出图检查清单](references/review-checklist.md)。

<details>
<summary>仓库目录</summary>

```text
drawio-skill/
├── SKILL.md
├── README.md
├── evals/
│   ├── evals.json
│   ├── test_order_rank.py
│   └── test_reference_router.py
├── references/
│   ├── architecture.md
│   ├── architecture/
│   ├── routing.md
│   ├── routes.json
│   ├── jvm/
│   ├── technical-drawing.md
│   ├── outbox.drawio
│   ├── outbox.png
│   ├── atlas.png
│   ├── patterns.md
│   ├── plates/
│   ├── overview-*.png
│   ├── gallery.md
│   ├── gallery/
│   ├── aws-icons.md
│   ├── connector-routing.md
│   ├── file-format.md
│   ├── layout-guidelines.md
│   ├── official-examples.md
│   ├── platform-environments.md
│   ├── presentation-polish.md
│   ├── review-checklist.md
│   └── visual-systems.md
└── scripts/
    ├── convert-drawio-to-png.sh
    ├── drawio_tools.py
    ├── find_aws_icon.py
    ├── order_rank.py
    └── reference_router.py
```

</details>
