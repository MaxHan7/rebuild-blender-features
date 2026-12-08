# Blender 参考图特征还原

让 Agent 先看清参考图里的轮廓、遮挡、疏密和厚度，再查找人类建模教程，把做法转成 Blender 操作。先验证一小块，从正面比较外观，从斜侧检查真实空间，最后扩展到整面或整场景。

[阅读完整工作流](SKILL.md) · [按几何特征选择建模方法](methods.md) · [同机位对照图脚本](compare_views.py)

## 盐滩红旗 · 原图与建模对比

左图是概念参考，右图是 Blender 5.2.5 场景的实渲首帧。可以沿着前景脚印看向旗杆，再比较右侧鲸肋的孔带走向、孔间留白，以及肋骨在墙脚被沙盐掩埋的位置。

![盐滩红旗全景。左侧为参考原图，右侧为 Blender 建模实渲](saltwind-comparison.jpg)

[查看参考原图（1672 × 941）](saltwind-reference.webp) · [查看建模实渲（1920 × 1080）](saltwind-render.jpg)

## 使用

点 **Code → Download ZIP**，解压后将含有 SKILL.md 的文件夹重命名为 `rebuild-blender-features`，放入 Agent 的 skills 目录。运行对照图脚本需要 Python 和 Pillow。

给 Agent 一张参考图，说明 Blender 版本、目标机位和优先还原的部位。例如：

> 用 $rebuild-blender-features 拆解图中风化表面的孔洞，找出主孔带和留白。先做一个孔口试片，从正面比孔形，换到斜侧检查翻边下面有没有空隙。

