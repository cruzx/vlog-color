# Lucky & Cruz · Soft Film

给旅行 Vlog 用的 Final Cut Pro 调色 Skill。柔化日景反差，收住偏亮的天空和荧光色，保留自然绿、肤色和暗部层次。

## 调色前后 · 8 组同帧实拍

**左侧为调色前，右侧为柔彩胶片复核版。** 每组取自 Tokyo7 原成片与 Final Cut Pro 调色导出文件的同一帧。两侧使用相同的解码和缩放方式，没有为展示额外增强色差。点击图片可放大。

### 人物 · 自然光与黄色灯光

先看露台上人物的白衣和手臂，再看楼梯间的黄墙。黄色从亮黄转向暖金，黑衣仍能和背景分开。

![白衣人物与暖黄楼梯间的同帧对照](assets/people.png)

### 街景 · 阴天的高光

沿着楼顶看天空，右侧的白色亮度更低，楼面与树影仍有层次。已经拍成纯白的区域无法靠调色还原纹理。

![东京路口、建筑与树影的同帧对照](assets/street.png)

### 夜景 · 街头广告屏

留意第一排屏幕下沿的白字和第二排蓝黄灯箱。亮色更柔和，楼体暗部仍然沉稳。

![东京夜间 LED 广告屏与彩色灯箱的同帧对照](assets/night.png)

### 彩色灯光 · 紫蓝与青绿

这两组最容易看出饱和度的变化。对照紫色岩壁的亮斑和青绿色背景，观察荧光感收敛后留下的色彩层次。

![紫蓝灯光与青绿场景的同帧对照](assets/lights.png)

[查看第一版对比图 · 绿植、黄色招牌、户外人物与暖光室内](assets/before-after.png)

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
