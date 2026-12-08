# Blender 参考图特征还原

按概念图、照片或分镜，在 Blender 还原可编辑的形体、遮挡、装配与接触。全景从机位和灰模开始，特写重新核对露出的薄边、接口与动作轨迹。方法存疑时可从作者教程里提取截面做试片，再扩展到整景。

[阅读完整工作流](SKILL.md) · [按几何特征选择建模方法](references/methods.md) · [同机位对照图脚本](scripts/compare_views.py)

## 盐滩红旗 · 原图与建模对比

左图是概念参考，右图是 Blender 5.2.5 场景的实渲首帧。可以沿着前景脚印看向旗杆，再比较右侧鲸肋的孔带走向、孔间留白，以及肋骨在墙脚被沙盐掩埋的位置。

![盐滩红旗全景。左侧为参考原图，右侧为 Blender 建模实渲](saltwind-comparison.jpg)

[查看参考原图（1672 × 941）](saltwind-reference.webp) · [查看建模实渲（1920 × 1080）](saltwind-render.jpg)

## 使用

点 **Code → Download ZIP**，解压后将含有 SKILL.md 的文件夹重命名为 `rebuild-blender-features`，放入 Agent 的 skills 目录。运行对照图脚本需要 Python 和 Pillow。

给 Agent 一张参考图，说明 Blender 版本、目标机位和优先还原的部位。例如：

> 用 $rebuild-blender-features 拆解图中风化表面的孔洞，找出主孔带和留白。先做一个孔口试片，从正面比孔形，换到斜侧检查翻边下面有没有空隙。

材质、反射与布光可以单独评审。[材质与灯光 Skill](https://github.com/MaxHan7/ground-scene-realism)
