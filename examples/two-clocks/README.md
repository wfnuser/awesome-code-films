# 两只钟

[看片笔记和来源](../../studies/longest-second.md) · [双语互动原片](https://the-longest-second.upliftingboar1.chatgpt.site/)

![播放 78.05 秒，故事里走了 800 毫秒。](../../art/two-clocks.svg)

[下载单文件网页](https://raw.githubusercontent.com/wfnuser/awesome-code-films/main/examples/two-clocks/index.html)后用浏览器打开。若浏览器展示代码，可将页面存为 index.html。也可以在克隆本仓库后直接打开本目录的 [index.html](index.html)。图表离线可用，不需要 WebGL。

拖动光标，或用「上个节点」「下个节点」查看两个时刻。点击「从头播放」，它会按作品的实际片长走 126 秒。折线取选定节点之间的线性近似。每个毫秒读数都属于故事时间，右边留出的时间用于后续回答和尾声。

练习时可改 [plot.py](plot.py) 中的节点或 [reader.tmpl](reader.tmpl) 的交互逻辑，在本目录执行 `python3 plot.py`，生成独立 HTML 和仓库里的 SVG。需要 Python 3.9 或更新版本，只用标准库。示例的代码采用 [MIT 许可](LICENSE)。原片和原提示词归各自的作者所有。
