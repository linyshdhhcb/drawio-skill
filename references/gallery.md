# 14 套基础构图

[另看 51 套专题图及逐图源文件](patterns.md)。基础编号 01–14 和专题编号 98–148 各自独立。

![14 种构图](atlas.png)

| 读者在看什么 | 预览与可编辑源文件 | 借用方式与复核 |
|---|---|---|
| 地址、页表、对象引用 | [01 三列映射](gallery/01-pages.png) · [XML](gallery/01-pages.drawio) | 同一对象跨列同色，空槽保留。追踪一个地址能否落到正确页框？ |
| 注意力、权重、矩阵运算 | [02 列对齐与明度](gallery/02-attention.png) · [XML](gallery/02-attention.drawio) | 位置固定，权重用单色明度和数字双编码。核算乘积和输出，负值改用零点分色。 |
| 并发、重试、RPC | [03 参与者生命线](gallery/03-race.png) · [XML](gallery/03-race.drawio) | 横轴固定参与者，纵轴只表达先后。关注返回时拆开请求与响应，不用间隔暗示耗时。 |
| 缓存、队列、排序 | [04 连续快照](gallery/04-lru.png) · [XML](gallery/04-lru.drawio) | 行间保持槽宽和元素身份。逐步推演一次操作，只有实际变化的内容移动。 |
| 混合检索、扇出汇合 | [05 并行数据流](gallery/05-rag.png) · [XML](gallery/05-rag.drawio) | 分支同级，入口分开，合流点说明合并语义。若有部署边界另画架构图。 |
| 树索引、路由、路径搜索 | [06 全局骨架叠加路径](gallery/06-index.png) · [XML](gallery/06-index.drawio) | 弱化未访问边，区分向下定位与横向遍历。检查结束条件与边界值。 |
| 报文、页布局、位域 | [07 局部展开](gallery/07-packet.png) · [XML](gallery/07-packet.drawio) | 上层标出范围，下层逐位展开。标清单位与端序，示意长度不能当真实比例。 |
| 延迟、流水线、优化前后 | [08 同轴区间对照](gallery/08-batch.png) · [XML](gallery/08-batch.drawio) | 统一原点和单位，宽度按数值计算，标出假设。没有测量值时用定性图，禁止编造收益。 |
| 对象引用 | [09 代码与内存](gallery/09-alias.png) · [XML](gallery/09-alias.drawio) | 变量和对象分列，同一引用只画一个对象。 |
| 一致性哈希 | [10 环与区间表](gallery/10-ring.png) · [XML](gallery/10-ring.drawio) | 标方向、零点及跨零区间。 |
| 注意力窗口 | [11 可见性矩阵](gallery/11-mask.png) · [XML](gallery/11-mask.drawio) | 两侧同轴，标明行列含义。 |
| 版本演化 | [12 拓扑对照](gallery/12-fork.png) · [XML](gallery/12-fork.drawio) | 保持祖先位置，突出增删的边。 |
| 重试与终态 | [13 状态转换](gallery/13-state.png) · [XML](gallery/13-state.drawio) | 条件写在边旁，检查终止和回路。 |
| 流批架构 | [14 分层数据流](gallery/14-stream.png) · [XML](gallery/14-stream.drawio) | 实线与虚线分开数据和配置。 |

更多题材见 [技术图解索引](patterns.md)。

## 同一个题材可以换表达

“Redis”本身不能决定构图。描述键如何分槽选 01，说明淘汰策略选 04，讨论客户端并发选 03，比较批处理耗时选 08。一个问题涉及多种关系时，先画总览，再用一张细节图解释关键步骤，沿用对象名称和颜色。

## 视觉处理

- 中文原理讲解可参考[小林 Coding 的虚拟内存文章](https://xiaolincoding.com/os/3_memory/vmem.html)。选一组能手算的值，直接在对象旁标出变化。图中已有结果时，正文解释原因。
- 模型机制可参考 [Distill 的注意力文章](https://distill.pub/2016/augmented-rnns/)。把动态过程拆成位置一致的关键帧，固定输入，只改变正在讨论的变量。
- 论文印刷用黑白线型、直接标注和疏密区分层次，缩至单栏复核。运维图保留部署边界和图例，颜色只表达状态。文章连图共享语义色，允许更换构图。
- 14 张本地示例均为原创教学图。外部文章仅作延伸阅读。扩充时成对加入可编辑源文件与同名预览，更新选图表、总览和验证案例。
