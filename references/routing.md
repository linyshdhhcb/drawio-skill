# 选图与复核

在技能目录运行。使用 Python 3 标准库，不联网。把任务概括成图种、对象和读者要理解的关系，不要在命令中拼接未经转义的用户输入，省略私有代码、账号和数据。

```bash
python -X utf8 scripts/reference_router.py "JDK synchronized 锁升级机制流程图"
python -X utf8 scripts/reference_router.py "两线程竞争时序图" --limit 2
python -X utf8 scripts/reference_router.py --ids 106 13 03
python -X utf8 scripts/reference_router.py --check
```

## 判断结果

- 先确定任务是新建、重绘、局部修改、审查或转换。仅新建与重绘走完整流程。preserve 提示保留原风格，manual 表示没有匹配。脚本只做关键词建议，若与真实任务冲突，以用户要求和具体技术关系为准。
- types 和 topics 分别列出视图、领域及命中词。tags 给出样图的直接关键词。默认最多三张，--limit 可选 2 至 4，只有一张匹配时不凑数。优先使用明确给出的参考编号。多页多意图逐页检索，复用已看过的同版本图片。
- partial 表示缺少对应的专用样例。类图、ER 图、BPMN、甘特图等须另查相应记法。没有合适样图时手动查 [专题索引](patterns.md)、[架构图](architecture.md)、[基础图](gallery.md) 或 [官方示例](official-examples.md)。确认后用 --ids 选择，基础编号保留前导零，专题图用 98 至 148，其他图用文件名去掉扩展名。
- 用户给的参考图优先。用户禁止引用图库时跳过图库，不需要把私有图片复制进技能。缺 Python、文件损坏或无图像工具时如实记录缺失步骤，仍可在可用范围内继续。

## 实际查看

脚本读取配对文件的字节、检查 PNG 标识与尺寸、解析 XML 并列出一个节点的相对坐标与字号及首条边的端口。它不会显示图片，也不证明内容一致。逐张用图像工具打开 png 路径，查看 xml 路径中的关键节点、连线和分组。先选一个主构图，其他只提供回路、坐标轴或局部放大等具体技法。不需要的候选可剔除。

### JVM

涉及 synchronized 或 HotSpot 锁时，按意图优先使用 [OpenJDK 8u402 源码示例](jvm/sources.md)。明确指定的参考图优先。状态机仍先看 13，位布局先看 07。不要用 JDK 8 的偏向路径推断其他版本，先确认目标 JVM、版本和执行路径。

| 需要解释的内容 | 首选 ID |
|---|---|
| 加锁、重入、快慢路径 | sync8-01 |
| 偏向撤销、批量重偏向 | sync8-02 |
| inflate、ObjectMonitor、自旋与排队 | sync8-03 |
| 解锁、等待通知、回收、身份哈希 | sync8-04 |
| 两线程交错、竞争时序 | sync8-05 |

整套图按页检索。用 `--ids sync8-03 sync8-05` 对比膨胀路径和竞争时序。通用图的编号 01 至 05 保留原义。

## 开画前检查

将实际观察写到任务临时目录的 UTF-8 JSON 中，键为最终选中的样图 ID。pair 从本次检索结果复制。seen 写出可见的具体关系，adapt 写明本图采用或改动的部分。以下占位符需替换。

```json
{"106":{"pair":"替换为返回的指纹","seen":"两个判定节点都把是与否写在分支旁","adapt":"保留分支标注，主线改成从上到下"}}
```

```bash
python -X utf8 scripts/reference_router.py --ids 106 --review < review.json
```

PowerShell 可用以下跨平台等价命令，避免管道转码。

```bash
python -c "import subprocess,sys; subprocess.run([sys.executable,'scripts/reference_router.py','--ids','106','--review'],stdin=open('review.json','rb'),check=True)"
```

检查覆盖所选 ID、配对指纹与两项非空记录。失败时核对 ID，若指纹变化重新查看该对文件。记录由执行者提供，不能自动证明视觉理解。交付前再把导出图与主参考按目标宽度对照。最终简述实际采用的编号、改动和未验证项。

## 扩充

新增配对文件后更新 [规则表](routes.json) 的 tags，按需加入 types 和 topics，再运行 --check 和 python evals/test_reference_router.py。所有规则都是数据，固定读取本技能 references 目录。
