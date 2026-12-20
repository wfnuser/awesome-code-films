# Awesome Code Films

收集值得停下来逐帧看的短片。每个条目给一个具体的学习入口，能找到源码时直接指向镜头文件。<br>
A collection of films made with code, shot studies and small, runnable experiments.

[有源码的作品](#有源码的作品)　·　[原片拆解](#原片拆解)　·　[动手做](#动手做)　·　[提交作品](CONTRIBUTING.md)

## 有源码的作品

### 要把一个念头讲清楚

| 作品 | 打开哪一段 | 看什么 |
| --- | --- | --- |
| [All of Them · Rich Williams](https://github.com/rwfresh/all-of-them-video) | [节拍表](https://github.com/rwfresh/all-of-them-video/blob/main/film/cues.json) · [第一个镜头](https://github.com/rwfresh/all-of-them-video/blob/main/film/js/shots/01-line.js) | 77 秒里换了 15 种风格。找出每次画风切换时，画面上什么没有变。 |
| [傅里叶变换 · 3Blue1Brown](https://www.3blue1brown.com/lessons/fourier-transforms) | [fourier.py](https://github.com/3b1b/videos/blob/master/_2018/fourier.py) | 跟着同一条波形从横轴卷到圆周，观察质心怎样替代抽象的频率。 |
| [Attention · 3Blue1Brown](https://www.3blue1brown.com/lessons/attention) | [attention.py](https://github.com/3b1b/videos/blob/master/_2024/transformers/attention.py) | 从一句话里的词一路追到矩阵中的一格。 |
| [FFT · Reducible](https://github.com/nipunramk/Reducible) | [fft.py](https://github.com/nipunramk/Reducible/blob/master/2020/FFT/fft.py) | 在递归展开时保住颜色和位置，让人认出原问题的两个部分。 |
| [JPEG 图像压缩 · Reducible](https://github.com/nipunramk/Reducible/tree/master/2022/JPEGImageCompression) | [scenes.py](https://github.com/nipunramk/Reducible/blob/master/2022/JPEGImageCompression/scenes.py) | 把一个局部放大到足够看清单个像素，算完再退回整张照片。 |

### 要让画面有生命

| 作品 | 打开哪一段 | 看什么 |
| --- | --- | --- |
| [First Snow · Papermotion](https://github.com/francozanardi/papermotion#first-snow-snow) | [动作](https://github.com/francozanardi/papermotion/blob/main/examples/snow/main.ts) · [声音](https://github.com/francozanardi/papermotion/blob/main/examples/snow/sound.ts) | 雪球越滚越大。先静音看重量，再听落地声。 |
| [Rooftops · Papermotion](https://github.com/francozanardi/papermotion#rooftops-rooftops) | [猫的动作](https://github.com/francozanardi/papermotion/blob/main/examples/rooftops/Cat.ts) · [镜头调度](https://github.com/francozanardi/papermotion/blob/main/examples/rooftops/main.ts) | 找到起跳前压低身体的瞬间，试着只改预备动作的长度。 |
| [Tide · Papermotion](https://github.com/francozanardi/papermotion#tide-sea) | [海中一镜](https://github.com/francozanardi/papermotion/blob/main/examples/sea/main.ts) | 水母、鱼群和光各有速度，观众的目光怎么被带走？ |
| [Seventy-Six Summers · Cinecode](https://github.com/ZakariaF/cinecode/tree/main/films/seventy-six-summers) | [剧本](https://github.com/ZakariaF/cinecode/blob/main/films/seventy-six-summers/screenplay.md) · [天空](https://github.com/ZakariaF/cinecode/blob/main/films/seventy-six-summers/fx/sky.mjs) | 选同一时刻，对比文字描述和环境光的实现。 |
| [Our Solar System · Cinecode](https://zakaria.dev/cinecode/#films) | [场景数据](https://github.com/ZakariaF/cinecode/blob/main/films/solar-system/film.json) | 长片如何安排旁白、镜头和出场时间。 |
| [Remotion Trailer](https://youtu.be/gwlDorikqgY) | [工程](https://github.com/remotion-dev/trailer/tree/main/src) | 观察代码编辑器与演示画面之间如何接力。 |
| [Motion Canvas Anniversary](https://github.com/motion-canvas/examples/tree/master/examples/anniversary) | [开篇](https://github.com/motion-canvas/examples/blob/master/examples/anniversary/src/scenes/intro.tsx) | 逐个读出哪些动作同时开始，哪些必须等前一个完成。 |

## 原片拆解

这里收录的是视听参考。只记录能在成片或公开说明中核对的内容，作者未公开的工程、提示词与制作流程保持未知。

- [《人应该怎样度过一生？》](https://www.bilibili.com/video/BV1VxU8zmEXE/) · 大咖视野　[一段思考怎么画](studies/essay.md)<br>
  回看开场、五个圆及结尾的路径，拆解如何安排字、图、停顿。
- [《一只虾逃出了中国美术史》](https://www.bilibili.com/video/BV19amZzpEN6/) · 第零帧Dilingzhen　[45 秒里的动作接力](studies/shrimp.md)<br>
  一次夹取，几次逃脱。观察刺绣、皮影、剪纸与画卷交界处的动作。
- [The Longest Second](https://claude.ai/artifact/Nt5GbWMBecG8HA28Xw5qTD) · Jay Patel　[作者的提示词](https://x.com/jayypatel18/status/2127042943806841199) · [Dzy 双语版](https://the-longest-second.upliftingboar1.chatgpt.site/) · [两只钟的拆解](studies/longest-second.md)<br>
  第一个词元已经回到手机，影片为什么还留了将近 48 秒？
- [《你问 AI 一句话之后的 3 秒钟》](https://www.douyin.com/video/7690854378357509403) · 科了个喵　[一只走得很慢的钟](prompts/second.md)<br>
  三秒是故事里的时间，两分多钟是观看用的时间。两只钟怎么对齐？
- [《按下发送后的 1 秒，你的问题走了多远》](https://www.douyin.com/video/7715224234272435051)　[把一秒放大](prompts/second.md)<br>
  从作品公开文案提取命题。练习提供另写的分镜与提示词，未核实原始提示词。

## 动手做

| 想练什么 | 入口 | 产出 |
| --- | --- | --- |
| 读懂两种时间 | [两只钟](examples/two-clocks/) | 可离线拖动的时间图，附 SVG 和生成脚本 |
| 把一个瞬间拉长 | [一条消息的旅程](prompts/second.md) | 15 秒原创镜头提示词和验收条件 |

### 继续找作品

- [MotionVideo 样例索引](https://github.com/motionvideohq/awesome-opus-5-5-motion-design/blob/main/data/videos.json) 有作者与原帖地址，适合从画面回到最初的发布者。
- [Code Animation Prompts](https://github.com/XiaoyeCodes/code-animation-prompts) 按视觉风格找实验起点。
- [ArtMotion](https://github.com/CoryXie/ArtMotion) 可从[单镜头实现](https://github.com/CoryXie/ArtMotion/blob/main/scripts/engine/reference_films/spacex/spacex/scenes/s01.js)读起。

外部作品和代码沿用各自的许可。这里不托管他人的成片、音轨或工程。欢迎[推荐一段值得反复看的镜头](https://github.com/wfnuser/awesome-code-films/issues/new/choose)。
