# Lucky & Cruz · Soft Film

给旅行 Vlog 用的 Final Cut Pro 调色 Skill。柔化日景反差，收住偏亮的天空和荧光色，保留自然绿、肤色和暗部层次。

## 调色前后

![同帧对比，左侧为调色前，右侧为柔彩胶片复核版](assets/before-after.png)

[查看原尺寸截图](assets/before-after.png) · 四组画面分别取自 Tokyo7 两集的调色前 MP4 和 Final Cut Pro 导出的柔彩复核版。每组按相同帧号截取，使用相同的解码和缩放方式。

- **绿植和天空**　观察白色楼面、云层和叶片之间的明暗关系。
- **黄色招牌**　降低亮黄和红字的刺眼感，保留招牌辨识度。
- **户外人物**　收住阴天亮部，同时保留帽檐下的肤色。
- **暖光室内**　减轻橙色偏色，保留灯光和金属反射。

## 安装到 Codex

在 Mac 终端运行以下命令。若目标文件夹已存在，请先检查本地版本。

```sh
git clone https://github.com/cruzx/vlog-color.git
mkdir -p ~/.codex/skills
test ! -e ~/.codex/skills/lucky-cruz-soft-film && cp -R vlog-color/lucky-cruz-soft-film ~/.codex/skills/
```

重启 Codex，在新会话里指定项目或 FCPXML 文件，例如

> 用 $lucky-cruz-soft-film 给这条旅行 Vlog 调色。保留原工程，先对照人物、绿植和街景的同帧效果，再逐镜检查亮部和饱和度。不要导出视频。

## 工具与参考

- [调色与验收流程](lucky-cruz-soft-film/SKILL.md)
- [五张参考帧](lucky-cruz-soft-film/references/look.md)和 [1,652 组原生参数](lucky-cruz-soft-film/references/tokyo.csv)来自另一套《東京散步》双集精修工程。按场景参考，切勿按序号直接套用到新片。
- [FCPXML 操作说明](lucky-cruz-soft-film/references/workflow.md)与 [Python 脚本](lucky-cruz-soft-film/scripts/grade.py)。脚本仅使用标准库，支持读取已有静态 Color Adjustments 参数，并按选定 CSV 行写入工程副本。不会自动控制 Final Cut 或渲染视频。
