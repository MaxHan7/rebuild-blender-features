# Blender 形体与接触

按镜头意图、概念图或分镜，在 Blender 搭建可编辑资产。明确要求复刻的部分按图核对，其余设计给真实感和叙事留出空间。评审只分析已有证据，制作时主动修正影响目标的缺陷并在镜头中复验。

[阅读 Skill](SKILL.md) · [按几何特征选择建模方法](references/methods.md) · [同机位对照图脚本](scripts/compare_views.py)

[视线与截面](references/geometry.md) · [装配与覆盖](references/contact.md) · [动态接触](references/animation.md)

## 盐滩红旗 · 原图与建模对比

左图是概念参考，右图是 Blender 5.2.5 场景的实渲首帧。可以沿着前景脚印看向旗杆，再比较右侧鲸肋的孔带走向、孔间留白，以及肋骨在墙脚被沙盐掩埋的位置。

![盐滩红旗全景。左侧为参考原图，右侧为 Blender 建模实渲](saltwind-comparison.jpg)

[查看参考原图（1672 × 941）](saltwind-reference.webp) · [查看建模实渲（1920 × 1080）](saltwind-render.jpg)

## 安装与使用

在项目根目录运行以下命令，Codex 就能在该项目中找到这个 Skill。

```sh
git clone https://github.com/MaxHan7/rebuild-blender-features.git .agents/skills/rebuild-blender-features
```

也可以[下载 ZIP](https://github.com/MaxHan7/rebuild-blender-features/archive/refs/heads/main.zip)，解压后将含有 `SKILL.md` 的文件夹改名为 `rebuild-blender-features`，整个放入项目的 `.agents/skills/`。如果希望所有项目都能用，放入个人目录 `~/.agents/skills/` 即可。若列表未更新，重启 Codex。

只做看图评审时，可以直接提供图片。实际建模和渲染需要 Agent 能调用 Blender。运行可选的对照图脚本还需要 Python 和 Pillow（`python -m pip install "Pillow>=9.1"`）。

可以给参考图，也可以直接说明目标镜头和需要保留的特征。

> 用 $rebuild-blender-features 拆解图中风化表面的孔洞，找出主孔带和留白。先做一个孔口试片，从正面比孔形，换到斜侧检查翻边下面有没有空隙。

材质、反射与布光可以单独评审。[材质与灯光 Skill](https://github.com/MaxHan7/ground-scene-realism)

## 商业使用与许可

本仓库的 Skill 指令、配套文档和 Python 脚本采用 [MIT 许可证](LICENSE)。个人和团队均可免费使用、修改和分发，也可用于商业游戏开发与外包项目。

复制或分发本 Skill 的副本或其实质性部分时，请保留版权声明和许可声明。仅使用本 Skill 制作模型、渲染图或游戏，且成品未包含本 Skill 的副本或其实质性部分时，无需为使用本 Skill 署名、付费、分成或公开项目源码。

仓库中的示例图片和图标不在上述 MIT 授权范围内。如需另行发布或商用这些素材，请先取得相应授权。外部链接指向的资料遵循各自的许可。
