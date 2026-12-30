# Final Cut 工程副本操作

脚本只用 Python 3 标准库。以下命令从技能目录运行，路径换成实际文件。使用普通 .fcpxml，若是 .fcpxmld 包，先确认内部 Info.fcpxml 和相对媒体引用。先读后写，禁止直接写资源库数据库。

1. 读取现有原生 Color Adjustments。脚本识别指定效果 UID 和 14 个静态参数。没有这些参数时先在 Final Cut 副本建立原生调整层或直接手调。遇到关键帧、蒙版、复合片段、混合色域或未知插件，先人工检查适用范围。
2. 执行 `python3 scripts/grade.py input.fcpxml current.csv`。project 为项目顺序，layer 为该项目内兼容效果的遍历序号，均从 1 开始。offset 和 duration 沿用父节点的原始时间，不能当成全片时间码。核对层对应的素材、可见区间和启用状态。
3. 从 current.csv 复制选中行到 edits.csv，保留表头与前四列，填入希望得到的绝对值，空参数保留原值。新项目仅参考 tokyo.csv 中相应场景。禁止把整份东京参数库直接套给其他剪辑。哪怕序号和长度相同，画面也可能已换。
4. 执行 `python3 scripts/grade.py input.fcpxml review.fcpxml --apply edits.csv`。只使用同一份未变化的输入。脚本拒绝覆盖已有文件，修改指定效果并给相关项目和事件名称加后缀。保留副本，留意 FCP 对原始 UID 的冲突提示。
5. 再用脚本读取 review.fcpxml 至新的 CSV，逐行比对预期变化。使用与 XML 版本匹配的本地 DTD 校验，确认媒体路径、音画时码及字幕未变。XML 重新序列化会改变排版，按节点语义比对。只有实际导入后才可报告已在 Final Cut 应用。脚本不控制软件、不渲染成片。
